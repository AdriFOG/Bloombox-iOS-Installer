(function(){
  'use strict';
  const repo='BloomExplorer-iOS';
  const prefix='https://github.com/AdriFOG/'+repo+'/releases/download/';
  const labels={
    es:{loading:'Consultando versiones de GitHub…',empty:'Aún no hay una IPA pública.',error:'No se pudieron consultar las versiones. Revisa GitHub.',stable:'Versión',pre:'Versión de prueba'},
    en:{loading:'Checking GitHub releases…',empty:'No public IPA yet.',error:'Could not check releases. See GitHub.',stable:'Version',pre:'Pre-release'},
    pt:{loading:'Consultando versões do GitHub…',empty:'Ainda não há um IPA público.',error:'Não foi possível consultar as versões. Veja o GitHub.',stable:'Versão',pre:'Pré-lançamento'}
  };
  function officialIPA(asset){
    if(!asset || asset.state!=='uploaded' || typeof asset.name!=='string' || !/\.ipa$/i.test(asset.name) ||
       typeof asset.browser_download_url!=='string' || !asset.browser_download_url.startsWith(prefix))return false;
    if(asset.size!==undefined && (!Number.isSafeInteger(asset.size)||asset.size<=0))return false;
    const tail=asset.browser_download_url.slice(prefix.length);
    if(!/^[-A-Za-z0-9_.%]+\/[-A-Za-z0-9_.%]+\.ipa$/i.test(tail) || /%(?:2f|5c|00|2e)/i.test(tail))return false;
    try{const [tag,name]=tail.split('/').map(decodeURIComponent);return tag!=='.'&&tag!=='..'&&name===asset.name&& !/[\/\\\x00-\x1f\x7f]/.test(tag);}catch{return false}
  }
  function selectRelease(releases){
    if(!Array.isArray(releases))throw Error('Invalid release response');
    const eligible=releases.filter(r=>r&&r.draft===false&&typeof r.prerelease==='boolean'&&typeof r.tag_name==='string'&&Array.isArray(r.assets));
    for(const kind of [false,true]){
      for(const r of eligible){
        if(r.prerelease!==kind)continue;
        const assets=r.assets.filter(officialIPA).sort((a,b)=>Number(/bloomexplorer/i.test(b.name))-Number(/bloomexplorer/i.test(a.name)));
        if(assets.length)return {tag:r.tag_name,pre:kind,url:assets[0].browser_download_url};
      }
    }
    return null;
  }
  function installURL(url){return 'livecontainer://install?url='+encodeURIComponent(url)}
  if(typeof module!=='undefined' && module.exports){module.exports={officialIPA,selectRelease,installURL};return}
  const app=document.getElementById('bb-app-explorer');
  if(!app)return;
  const status=app.querySelector('[data-release-status]'), download=app.querySelector('[data-release-download]'),
    add=app.querySelector('[data-release-add]'), pending=app.querySelector('[data-release-pending]');
  let release=null,state='loading';
  const lang=()=>document.documentElement.lang.startsWith('pt')?'pt':document.documentElement.lang==='en'?'en':'es';
  function render(){
    const t=labels[lang()];
    status.textContent=release?(release.pre?t.pre:t.stable)+' '+release.tag:t[state];
    if(release){download.href=release.url;add.href=installURL(release.url)}
    else{download.removeAttribute('href');add.removeAttribute('href')}
    download.hidden=add.hidden=!release;pending.hidden=!!release;
  }
  async function refresh(){
    const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),10000);
    try{
      const res=await fetch('https://api.github.com/repos/AdriFOG/'+repo+'/releases?per_page=20',{headers:{Accept:'application/vnd.github+json'},credentials:'omit',signal:controller.signal});
      if(!res.ok)throw Error('HTTP '+res.status);
      release=selectRelease(await res.json());state='empty';
    }catch{release=null;state='error'}finally{clearTimeout(timer);render()}
  }
  new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  render();refresh();
})();
