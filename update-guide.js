(function(){
'use strict';
const root=document.getElementById('actualizar');
if(!root)return;
const methods=[...root.querySelectorAll('[data-update-method]')];
const routes=[...root.querySelectorAll('[data-update-route]')];
const state=new Map(routes.map(route=>[route,0]));
function show(route,index){
 const steps=[...route.querySelectorAll('[data-update-step]')];
 index=Math.max(0,Math.min(index,steps.length-1));
 state.set(route,index);
 steps.forEach((step,i)=>{
   step.hidden=i!==index;
   step.classList.toggle('is-update-current',i===index);
 });
 route.querySelector('[data-update-prev]').disabled=index===0;
 route.querySelector('[data-update-next]').disabled=index===steps.length-1;
 route.querySelector('[data-update-position]').textContent=(index+1)+' / '+steps.length;
}
function select(method){
 routes.forEach(route=>{
   const active=route.dataset.updateRoute===method;
   route.hidden=!active;
   if(active) show(route,state.get(route));
 });
 methods.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.updateMethod===method)));
}
routes.forEach(route=>{
 route.querySelector('.bb-update-controls').hidden=false;
 route.querySelector('[data-update-prev]').addEventListener('click',()=>show(route,state.get(route)-1));
 route.querySelector('[data-update-next]').addEventListener('click',()=>show(route,state.get(route)+1));
});
methods.forEach(button=>button.addEventListener('click',()=>select(button.dataset.updateMethod)));
root.querySelector('.bb-update-methods').hidden=false;
select('siboot');
})();
