window.dataLayer=window.dataLayer||[];
document.addEventListener('click',e=>{const a=e.target.closest('[data-track]');if(!a)return;
window.dataLayer.push({event:a.dataset.track,product_code:a.dataset.code||'',link_url:a.href||''});});
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
/* hero slider + swipe */
const slides=$$('.slide');let cur=0,timer;
function go(i){if(!slides.length)return;cur=(i+slides.length)%slides.length;
slides.forEach((e,j)=>e.classList.toggle('on',j===cur));
$$('.dot').forEach((e,j)=>e.classList.toggle('on',j===cur));
const h=$('#hidx');if(h)h.textContent='0'+(cur+1)+' / 0'+slides.length;}
function auto(){clearInterval(timer);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)timer=setInterval(()=>go(cur+1),5200);}
if(slides.length){$('#next').onclick=()=>{go(cur+1);auto()};$('#prev').onclick=()=>{go(cur-1);auto()};
$$('.dot').forEach(d=>d.onclick=()=>{go(+d.dataset.i);auto()});auto();
let x0=null;const hero=$('.hero');
hero.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});
hero.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;
if(Math.abs(dx)>45){go(cur+(dx<0?1:-1));auto()}x0=null},{passive:true});}
/* filters */
function setFilter(f){$$('.fbtn[data-f]').forEach(b=>{const on=b.dataset.f===String(f);b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
$$('#grid .card').forEach(c=>{c.style.display=(f==='-1'||c.dataset.cats.split('|').includes(f))?'':'none'});}
$$('.fbtn[data-f]').forEach(b=>b.onclick=()=>setFilter(b.dataset.f));
$$('.type[data-cat]').forEach(t=>t.onclick=()=>{setFilter(t.dataset.cat);
document.getElementById('bosuutap').scrollIntoView({behavior:'smooth'});});
/* compare */
const cmpBtns=$$('#cbtns .fbtn');
cmpBtns.forEach(b=>b.onclick=()=>{cmpBtns.forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});
$$('.cmp-pair').forEach(p=>p.style.display=p.dataset.pair===b.dataset.p?'':'none');});
/* quick-view modal with focus trap */
const modal=$('#modal');let lastFocus=null;
function openModal(code){const p=(window.PRODUCTS||[]).find(x=>x.code===code);if(!p||!modal)return;
lastFocus=document.activeElement;
$('#mbody').innerHTML=`<div class="mgrid"><div><div class="mimg"><img id="mimg" src="/assets/img/${p.images[0]}" alt="${p.code} ${p.name}"></div>
${p.images.length>1?`<div class="thumbs">${p.images.map((g,i)=>`<button class="${i?'':'on'}" data-g="${g}" aria-label="Ảnh ${i+1}"><img src="/assets/img/${g}" alt=""></button>`).join('')}</div>`:''}</div>
<div><p class="mcat">${p.categories.join(' · ')}</p><h3>${p.name}</h3><p class="mcode">${p.code}</p>
<p class="price" style="color:var(--red);font-weight:700;margin:10px 0">${p.price}</p>
${p.spec.length?`<div class="spec">${p.spec.map(s=>`<div><b>${s[0]}</b><span>${s[1]}</span></div>`).join('')}</div>`:''}
<div class="modal-zalo-row"><a class="btn btn-zalo" data-track="click_zalo" data-code="${p.code}" href="https://zalo.me/0989474285" target="_blank" rel="noopener">Chat Zalo</a>
<a class="btn" data-track="click_call" data-code="${p.code}" href="tel:0989474285">Gọi 0989474285</a></div>
<p style="margin-top:14px"><a href="/san-pham/${p.code.toLowerCase()}/" style="color:var(--red);font-weight:700">Xem trang chi tiết ${p.code} →</a></p></div></div>`;
$$('.thumbs button').forEach(t=>t.onclick=()=>{$$('.thumbs button').forEach(x=>x.classList.remove('on'));
t.classList.add('on');$('#mimg').src='/assets/img/'+t.dataset.g;});
modal.classList.add('open');document.body.style.overflow='hidden';$('#mclose').focus();}
function closeModal(){if(!modal)return;modal.classList.remove('open');document.body.style.overflow='';
if(lastFocus)lastFocus.focus();}
if(modal){$('#mclose').onclick=closeModal;$('#mback').onclick=closeModal;
$$('.quick').forEach(b=>b.onclick=()=>openModal(b.dataset.code));
addEventListener('keydown',e=>{if(!modal.classList.contains('open'))return;
if(e.key==='Escape')closeModal();
if(e.key==='Tab'){const f=$$('#modal a[href],#modal button').filter(el=>el.offsetParent!==null);
if(!f.length)return;const first=f[0],last=f[f.length-1];
if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}}});}
/* product gallery */
$$('.thumbs button[data-src]').forEach(t=>t.onclick=()=>{$$('.thumbs button').forEach(x=>x.classList.remove('on'));
t.classList.add('on');$('#pimg').src=t.dataset.src;});
/* zalo float + reveal */
const z=$('.zalo-float');if(z){const t=()=>z.classList.toggle('show',scrollY>420);
addEventListener('scroll',t,{passive:true});t();}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in')}),{rootMargin:'0px 0px -6% 0px'});
$$('.reveal').forEach(e=>io.observe(e));
