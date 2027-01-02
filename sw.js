const CACHE='focus-explorer-v20.2-privacy1';
const files=['index.html','pilot.html','pilot.js','pilot-data.json','dashboard.html','dashboard-csv.js','dashboard.webmanifest','dial-180.png','dial-192.png','dial-512.png'];
const base=new URL('./',self.location.href);
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(files.map(file=>new Request(new URL(file,base),{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('focus-explorer-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const url=new URL(e.request.url);
 if(e.request.method!=='GET'||!url.href.startsWith(base.href))return;
 const file=url.pathname.slice(base.pathname.length)||'index.html';
 if(!files.includes(file))return;
 e.respondWith((async()=>{
  const cache=await caches.open(CACHE),key=new URL(file,base).href;
  if(e.request.mode!=='navigate')return (await cache.match(key))||fetch(e.request);
  try{
   const response=await fetch(e.request);
   if(response.ok){await cache.put(key,response.clone()).catch(()=>{});return response}
   return (await cache.match(key))||response;
  }catch{return (await cache.match(key))||Response.error()}
 })());
});
