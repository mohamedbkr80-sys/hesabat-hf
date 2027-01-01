# Builds the installable phone app in docs/ (served by GitHub Pages) from src/index.html.
import re,os,json,hashlib
R=os.path.dirname(os.path.abspath(__file__));O=R+'/docs'
s=open(R+'/src/index.html',encoding='utf8').read()
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>','''<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-192.png"><link rel="icon" href="icon-192.png"><meta name="theme-color" content="#f7f1ec"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="الحاجة فاطمة"><meta name="robots" content="noindex">
<style>@font-face{font-family:Cairo;src:url(cairo-ar.woff2) format("woff2");font-weight:200 1000;font-display:swap;unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF}@font-face{font-family:Cairo;src:url(cairo-la.woff2) format("woff2");font-weight:200 1000;font-display:swap;unicode-range:U+0000-00FF,U+2000-206F,U+2212}</style>''',s)
s=s.replace('<claude-share></claude-share>','').replace('</body>',"<script>if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js')</script></body>")
open(O+'/index.html','w',encoding='utf8').write(s)
json.dump({"name":"حسابات الحاجة فاطمة","short_name":"الحاجة فاطمة","lang":"ar","dir":"rtl","start_url":"./","scope":"./","id":"./","display":"standalone","background_color":"#f7f1ec","theme_color":"#f7f1ec","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p} for n in(192,512) for p in("any","maskable")]},open(O+'/manifest.webmanifest','w',encoding='utf8'),ensure_ascii=False)
v=hashlib.sha1(s.encode()).hexdigest()[:8]
open(O+'/sw.js','w').write(f"""const V='hf-{v}',F=['./','manifest.webmanifest','icon-192.png','icon-512.png','cairo-ar.woff2','cairo-la.woff2'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{{cache:'reload'}})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('hf-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(e.request.mode==='navigate'?fetch(e.request.url,{{cache:'no-store'}}).catch(()=>caches.match('./')):caches.match(e.request).then(r=>r||fetch(e.request)))}});
""")
