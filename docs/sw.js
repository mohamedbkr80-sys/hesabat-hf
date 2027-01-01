const V='hf-149074c9',F=['./','manifest.webmanifest','icon-192.png','icon-512.png','cairo-ar.woff2','cairo-la.woff2'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('hf-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(e.request.mode==='navigate'?fetch(e.request.url,{cache:'no-store'}).catch(()=>caches.match('./')):caches.match(e.request).then(r=>r||fetch(e.request)))});
