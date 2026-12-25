/* Small interaction details. Everything here is optional polish:
   the page works the same with this file missing, and all motion is
   skipped for visitors who ask their system for reduced motion. */
(function(){
  var doc=document.documentElement;
  var mq=function(q){return window.matchMedia&&window.matchMedia(q).matches;};
  var reduced=mq('(prefers-reduced-motion: reduce)');
  var finePointer=mq('(hover: hover) and (pointer: fine)');
  doc.classList.add('motion-js');

  /* 1. Toggle squash: the theme button gives a quick squash when pressed. */
  var tt=document.getElementById('themeToggle');
  if(tt&&!reduced){
    tt.addEventListener('click',function(){
      tt.classList.remove('squash'); void tt.offsetWidth; tt.classList.add('squash');
    });
    tt.addEventListener('animationend',function(){tt.classList.remove('squash');});
  }

  /* 2. Magnetic button: primary buttons lean a few pixels toward the pointer. */
  if(finePointer&&!reduced){
    var PULL=0.18, MAX=5;
    document.querySelectorAll('.btn.primary').forEach(function(b){
      var raf=0;
      b.addEventListener('pointermove',function(e){
        cancelAnimationFrame(raf);
        raf=requestAnimationFrame(function(){
          var r=b.getBoundingClientRect();
          var x=(e.clientX-(r.left+r.width/2))*PULL, y=(e.clientY-(r.top+r.height/2))*PULL;
          x=Math.max(-MAX,Math.min(MAX,x)); y=Math.max(-MAX,Math.min(MAX,y));
          b.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px)';
        });
      });
      b.addEventListener('pointerleave',function(){cancelAnimationFrame(raf); b.style.transform='';});
    });
  }

  /* 3. Tap pill glide: a highlight glides under the nav link for the section
        you are reading, and to the link you tap. */
  var nav=document.querySelector('.navlinks');
  var links=nav?Array.prototype.filter.call(nav.querySelectorAll('a'),function(a){
    var h=a.getAttribute('href')||''; return h.charAt(0)==='#'&&document.getElementById(h.slice(1));
  }):[];
  if(links.length&&'IntersectionObserver' in window){
    var pill=document.createElement('span');
    pill.className='nav-pill'; pill.setAttribute('aria-hidden','true');
    nav.insertBefore(pill,nav.firstChild);
    var current=null, locked=0;
    function place(a){
      current=a;
      links.forEach(function(l){
        var on=(l===a); l.classList.toggle('is-current',on);
        if(on) l.setAttribute('aria-current','location'); else l.removeAttribute('aria-current');
      });
      if(!a){pill.classList.remove('on'); return;}
      pill.style.width=a.offsetWidth+'px';
      pill.style.height=a.offsetHeight+'px';
      pill.style.transform='translate('+a.offsetLeft+'px,'+a.offsetTop+'px)';
      pill.classList.add('on');
    }
    var byId={}; links.forEach(function(a){byId[a.getAttribute('href').slice(1)]=a;});
    var visible={};
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){visible[en.target.id]=en.isIntersecting;});
      if(Date.now()<locked) return;
      var pick=null;
      links.forEach(function(a){var id=a.getAttribute('href').slice(1); if(visible[id]&&!pick) pick=a;});
      place(pick);
    },{rootMargin:'-45% 0px -50% 0px'});
    Object.keys(byId).forEach(function(id){io.observe(document.getElementById(id));});
    links.forEach(function(a){
      a.addEventListener('click',function(){locked=Date.now()+900; place(a);});
    });
    window.addEventListener('resize',function(){if(current) place(current);});
  }

  /* 4. Skeleton handoff: screenshots show a soft placeholder until the image
        arrives, then the image fades in over it. */
  document.querySelectorAll('.shot img').forEach(function(img){
    if(img.complete&&img.naturalWidth) return;
    var fig=img.closest('.shot'); if(!fig) return;
    fig.classList.add('is-loading');
    function done(){fig.classList.remove('is-loading'); fig.classList.add('is-loaded');}
    img.addEventListener('load',done,{once:true});
    img.addEventListener('error',function(){fig.classList.remove('is-loading');},{once:true});
  });

  /* 5. Tilt: case study cards lean slightly toward the pointer. */
  if(finePointer&&!reduced){
    var MAXT=3;
    document.querySelectorAll('.case-card').forEach(function(c){
      var raf=0;
      c.addEventListener('pointermove',function(e){
        cancelAnimationFrame(raf);
        raf=requestAnimationFrame(function(){
          var r=c.getBoundingClientRect();
          var px=(e.clientX-r.left)/r.width-0.5, py=(e.clientY-r.top)/r.height-0.5;
          c.style.transform='perspective(900px) rotateX('+(-py*MAXT*2).toFixed(2)+'deg) rotateY('+(px*MAXT*2).toFixed(2)+'deg) translateY(-2px)';
        });
      });
      c.addEventListener('pointerleave',function(){cancelAnimationFrame(raf); c.style.transform='';});
    });
  }
})();
