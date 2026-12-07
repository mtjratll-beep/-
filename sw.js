const CACHE_NAME='prince-photography-v5';
const CORE=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE_NAME).then(c=>c.addAll(CORE)).catch(()=>{}));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{const ks=await caches.keys();await Promise.all(ks.filter(k=>k!==CACHE_NAME).map(k=>caches.delete(k)));await self.clients.claim()})())});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==self.location.origin)return;e.respondWith((async()=>{try{const r=await fetch(e.request);if(r&&r.ok){const c=await caches.open(CACHE_NAME);c.put(e.request,r.clone())}return r}catch(err){const c=await caches.match(e.request);if(c)return c;if(e.request.mode==='navigate')return (await caches.match('./index.html'))||Response.error();return Response.error()}})())});
