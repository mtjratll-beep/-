from pathlib import Path
p=Path('/mnt/data/prince_work/index.html'); s=p.read_text()
# Always start at page top, not only standalone app
start=s.index('<script>\n/* عند تشغيل تطبيق برنس')
end=s.index('</script>',start)+len('</script>')
new='''<script>
/* افتح الموقع دائماً من أعلى الصفحة عند كل زيارة أو إعادة تحميل */
(function(){
  try { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; } catch(e) {}
  function goToTop(){
    try { if (location.hash) history.replaceState(null, '', location.pathname + location.search); } catch(e) {}
    window.scrollTo({top:0,left:0,behavior:'instant'});
    document.documentElement.scrollTop = 0;
    if (document.body) document.body.scrollTop = 0;
  }
  window.addEventListener('pageshow', goToTop);
  window.addEventListener('load', function(){goToTop();requestAnimationFrame(goToTop);});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',goToTop,{once:true});
  else goToTop();
})();
</script>'''
s=s[:start]+new+s[end:]
# Add social styles before </style> first main style close
idx=s.index('</style>')
s=s[:idx]+'''
.social-section{padding:48px 7%;background:#0b0d11;text-align:center;border-top:1px solid #252b33}
.social-section h2{margin:0 0 8px}.social-section>p{color:#aeb7c3;margin:0 0 22px}
.social-links{display:flex;justify-content:center;align-items:stretch;gap:14px;flex-wrap:wrap}
.social-link{min-width:130px;display:flex;flex-direction:column;align-items:center;gap:7px;padding:13px 18px;border:1px solid #414957;border-radius:16px;background:#171d26;color:#fff;transition:.2s}
.social-link:hover{transform:translateY(-3px);border-color:#d8b45e}.social-mark{width:42px;height:42px;border-radius:13px;display:grid;place-items:center;font-weight:800;font-size:23px;color:white}
.social-instagram{background:linear-gradient(135deg,#7653d6,#e1306c,#f7a34b)}.social-snapchat{background:#ffeb00;color:#111}.social-tiktok{background:#111;border:1px solid #555}
.social-link small{color:#c7ced8;direction:ltr;max-width:190px;overflow-wrap:anywhere}
.social-dock{position:fixed;z-index:50;bottom:16px;left:16px;display:flex;gap:9px;padding:9px;background:#090b0eeF;border:1px solid #59616c;border-radius:18px;box-shadow:0 8px 28px #0009}
.social-dock a{width:43px;height:43px;border-radius:12px;display:grid;place-items:center;color:#fff;font-weight:900;font-size:21px}
@media(max-width:600px){.social-section{padding:35px 15px}.social-link{min-width:95px;padding:10px}.social-dock{bottom:10px;left:10px;gap:6px;padding:7px}.social-dock a{width:38px;height:38px}}
''' +s[idx:]
# Add social section immediately after packages section
needle='<section id="packages"'
pos=s.index(needle)
endsec=s.index('</section>',pos)+len('</section>')
s=s[:endsec]+'''\n<section id="social" class="social-section"><h2>تواصل اجتماعي</h2><p>تابعوا أعمال برنس للتصوير على حساباتنا</p><div id="socialLinks" class="social-links"><span class="muted">جارٍ تحميل الحسابات...</span></div></section>
<nav id="socialDock" class="social-dock" aria-label="روابط التواصل الاجتماعي"><a href="#social" aria-label="Instagram" title="Instagram" class="social-instagram">◎</a><a href="#social" aria-label="Snapchat" title="Snapchat" class="social-snapchat">👻</a><a href="#social" aria-label="TikTok" title="TikTok" class="social-tiktok">♪</a></nav>''' +s[endsec:]
s=s.replace('<footer>© <span id="year"></span> برنس للتصوير فوتوغرافي — نواف</footer>','<footer>© 2015 برنس للتصوير فوتوغرافي — نواف</footer>')
s=s.replace('document.getElementById("year").textContent=new Date().getFullYear();','')
# Insert social loader before WhatsApp contact loader
marker='// رقم واتساب الذي يحدده المدير من لوحة التحكم'
insert='''// روابط التواصل الاجتماعي التي يضيفها المدير
function safeSocialUrl(value){try{const u=new URL(String(value||''));return ['https:','http:'].includes(u.protocol)?u.href:''}catch(e){return ''}}
function renderSocial(data={}){
 const defs=[['instagram','انستقرام','◎','social-instagram'],['snapchat','سناب شات','👻','social-snapchat'],['tiktok','تيك توك','♪','social-tiktok']];
 const box=document.getElementById('socialLinks'),dock=document.getElementById('socialDock');if(!box||!dock)return;box.innerHTML='';
 defs.forEach(([key,label,mark,cls])=>{const url=safeSocialUrl(data[key+'Url']),name=String(data[key+'Name']||'').trim();
 const a=document.createElement('a');a.className='social-link';a.href=url||'#social';a.target=url?'_blank':'_self';a.rel='noopener';
 const icon=document.createElement('span');icon.className='social-mark '+cls;icon.textContent=mark;
 const title=document.createElement('strong');title.textContent=label;
 const user=document.createElement('small');user.textContent=name||'الحساب غير مضاف';a.append(icon,title,user);if(!url)a.style.opacity='.65';box.append(a);
 const d=dock.querySelector('[data-social="'+key+'"]');if(d){d.href=url||'#social';d.target=url?'_blank':'_self';d.rel='noopener';d.title=name?label+' — '+name:label;}
 });
}
(async()=>{try{const snap=await getDoc(doc(getFirestore(),'settings','social'));renderSocial(snap.exists()?snap.data():{});}catch(e){console.warn('تعذر تحميل روابط التواصل',e);renderSocial({});}})();
'''
s=s.replace(marker,insert+marker)
s=s.replace('<a href="#social" aria-label="Instagram" title="Instagram" class="social-instagram">','<a data-social="instagram" href="#social" aria-label="Instagram" title="Instagram" class="social-instagram">')
s=s.replace('<a href="#social" aria-label="Snapchat" title="Snapchat" class="social-snapchat">','<a data-social="snapchat" href="#social" aria-label="Snapchat" title="Snapchat" class="social-snapchat">')
s=s.replace('<a href="#social" aria-label="TikTok" title="TikTok" class="social-tiktok">','<a data-social="tiktok" href="#social" aria-label="TikTok" title="TikTok" class="social-tiktok">')
p.write_text(s)

p=Path('/mnt/data/prince_work/admin.html'); a=p.read_text()
needle='<div class="panel" style="margin-bottom:20px;background:#0b0e13"><h2>إعداد زر واتساب العائم</h2>'
pos=a.index(needle)
# insert social panel before WhatsApp settings
panel='''<div class="panel" style="margin-bottom:20px;background:#0b0e13"><h2>إدارة حسابات التواصل الاجتماعي</h2><p class="muted">أدخل رابط كل حساب والاسم الذي تريد عرضه أسفل الأيقونة. الأيقونات الثلاث ثابتة في الموقع وتظهر أيضاً أسفل الباقات.</p>
<div class="package-form">
<label>رابط انستقرام<input id="instagramUrl" type="url" placeholder="https://instagram.com/username"></label><label>اسم حساب انستقرام<input id="instagramName" placeholder="@username"></label>
<label>رابط سناب شات<input id="snapchatUrl" type="url" placeholder="https://www.snapchat.com/add/username"></label><label>اسم حساب سناب شات<input id="snapchatName" placeholder="username"></label>
<label>رابط تيك توك<input id="tiktokUrl" type="url" placeholder="https://www.tiktok.com/@username"></label><label>اسم حساب تيك توك<input id="tiktokName" placeholder="@username"></label>
</div><button id="saveSocialBtn" class="btn">حفظ حسابات التواصل</button><p id="socialMsg" class="msg"></p></div>\n'''
a=a[:pos]+panel+a[pos:]
# add functions after loadWhatsapp/save handler line (after exact end line)
line='async function loadWhatsapp(){try{const snap=await getDoc(doc(db,"settings","contact"));if(snap.exists())$("whatsappNumber").value=snap.data().whatsapp||""}catch(e){$("whatsappMsg").textContent="تعذر تحميل الرقم المحفوظ."}}'
insert='''
async function loadSocial(){try{const snap=await getDoc(doc(db,"settings","social"));if(!snap.exists())return;const d=snap.data();for(const k of ["instagram","snapchat","tiktok"]){$(k+"Url").value=d[k+"Url"]||"";$(k+"Name").value=d[k+"Name"]||""}}catch(e){$("socialMsg").textContent="تعذر تحميل الحسابات المحفوظة."}}
$("saveSocialBtn").onclick=async()=>{const data={};for(const k of ["instagram","snapchat","tiktok"]){const raw=$(k+"Url").value.trim(),name=$(k+"Name").value.trim();if(raw){try{const u=new URL(raw);if(!["https:","http:"].includes(u.protocol))throw 0;data[k+"Url"]=u.href}catch(e){$("socialMsg").textContent="تحقق من رابط "+({instagram:"انستقرام",snapchat:"سناب شات",tiktok:"تيك توك"}[k])+"؛ يجب أن يبدأ بـ https://";return}}else data[k+"Url"]="";data[k+"Name"]=name}$("saveSocialBtn").disabled=true;$("socialMsg").textContent="جارٍ حفظ الحسابات...";try{await setDoc(doc(db,"settings","social"),{...data,updatedAt:serverTimestamp()},{merge:true});$("socialMsg").textContent="تم حفظ الحسابات بنجاح، وستظهر في الموقع بعد تحديثه."}catch(e){console.error(e);$("socialMsg").textContent="تعذر الحفظ؛ تحقق من اتصال Firebase والصلاحيات."}finally{$("saveSocialBtn").disabled=false}};
'''
if line not in a: raise Exception('whatsapp function line missing')
a=a.replace(line,line+insert)
a=a.replace('load(); loadPackages(); loadWhatsapp(); loadPromosAdmin();','load(); loadPackages(); loadWhatsapp(); loadSocial(); loadPromosAdmin();')
p.write_text(a)
