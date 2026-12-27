(function(){
'use strict';
const locale=()=>{const lang=document.documentElement.lang.toLowerCase();return lang.startsWith('pt')?'pt':lang.startsWith('en')?'en':'es'};
const root=document.getElementById('bb-update-page');
if(!root){
 const entry=document.getElementById('actualizar');
 if(!entry)return;
 function syncLinks(){for(const a of entry.querySelectorAll('[data-bb-update-link]')){const url=new URL(a.href,location.href);url.searchParams.set('lang',locale());a.href=url.href}}
 function anchorOffset(){const nav=document.querySelector('.nav-wrap');if(nav)entry.style.setProperty('--bb-update-anchor-offset',(Math.ceil(nav.getBoundingClientRect().height)+8)+'px')}
 syncLinks();anchorOffset();
 new MutationObserver(syncLinks).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
 window.addEventListener('resize',anchorOffset);
 if('ResizeObserver' in window){const nav=document.querySelector('.nav-wrap');if(nav)new ResizeObserver(anchorOffset).observe(nav)}
 return;
}
const params=new URLSearchParams(location.search);
let lang=params.get('lang');
if(!['es','en','pt'].includes(lang)){try{lang=localStorage.getItem('bb-home-locale')}catch{}}
if(!['es','en','pt'].includes(lang))lang='es';
document.documentElement.lang=lang==='pt'?'pt-BR':lang;
document.title={es:'Actualizar BloomBox',en:'Update BloomBox',pt:'Atualizar o BloomBox'}[lang];
for(const a of root.querySelectorAll('[data-bb-home-link]')){const url=new URL(a.href,location.href);url.searchParams.set('lang',lang);a.href=url.href}
const method=params.get('method')==='pc'?'pc':'siboot';
const routes=[...root.querySelectorAll('[data-update-route]')];
const route=routes.find(r=>r.dataset.updateRoute===method);
const steps=[...route.querySelectorAll('[data-update-step]')];
const previous=root.querySelector('[data-update-prev]'), next=root.querySelector('[data-update-next]'),done=root.querySelector('[data-update-done]');
const content=root.querySelector('.bb-update-content');
let index=0,observed=null;
function fitArt(){const art=steps[index].querySelector('.bb-update-art'),device=art.querySelector('.bb-update-device');if(!art.clientHeight||!device.offsetHeight)return;const scale=Math.min(1,(art.clientHeight-18)/device.offsetHeight,(art.clientWidth-28)/device.offsetWidth);device.style.setProperty('--bb-art-scale',String(Math.max(.12,scale)))}
const sizeObserver='ResizeObserver' in window?new ResizeObserver(fitArt):null;
function show(i){
 index=Math.max(0,Math.min(i,steps.length-1));
 steps.forEach((step,k)=>{step.hidden=k!==index;step.classList.toggle('is-update-current',k===index)});
 previous.disabled=index===0;
 next.hidden=index===steps.length-1;done.hidden=index!==steps.length-1;
 root.querySelector('[data-update-position]').textContent=(index+1)+' / '+steps.length;
 root.querySelector('.bb-update-meter i').style.width=((index+1)/steps.length*100)+'%';
 content.scrollTop=0;
 if(sizeObserver){if(observed)sizeObserver.unobserve(observed);observed=steps[index].querySelector('.bb-update-art');sizeObserver.observe(observed)}
 requestAnimationFrame(fitArt);
}
function viewport(){const vv=window.visualViewport;const height=vv&&vv.scale===1?vv.height:window.innerHeight;root.style.setProperty('--bb-screen-height',Math.round(height)+'px');requestAnimationFrame(fitArt)}
routes.forEach(r=>r.hidden=r!==route);
root.querySelectorAll('[data-update-label]').forEach(l=>l.hidden=l.dataset.updateLabel!==method);
root.querySelector('.bb-update-footer').hidden=false;
document.body.classList.add('is-interactive');
previous.addEventListener('click',()=>show(index-1));next.addEventListener('click',()=>show(index+1));
window.addEventListener('resize',viewport);window.visualViewport?.addEventListener('resize',viewport);
show(0);viewport();
})();
