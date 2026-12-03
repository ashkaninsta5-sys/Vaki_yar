(() => {
"use strict";
const KEY="vakeelyar.documents.v1", $=id=>document.getElementById(id);
const form=$("documentForm"),list=$("documentList"),search=$("searchInput"),count=$("documentCount"),template=$("emptyState");
let docs=[];try{const v=JSON.parse(localStorage.getItem(KEY)||"[]");docs=Array.isArray(v)?v:[]}catch{}
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const labels={verified:"بررسی‌شده توسط کاربر",historical:"نسخه تاریخی",unverified:"بررسی‌نشده"};
function save(){try{localStorage.setItem(KEY,JSON.stringify(docs));return true}catch{alert("ذخیره‌سازی مرورگر ممکن نیست.");return false}}
function render(){
 const q=search.value.trim().toLocaleLowerCase("fa");
 const rows=docs.filter(d=>[d.title,d.article,d.source,d.text,labels[d.status]].join(" ").toLocaleLowerCase("fa").includes(q)).sort((a,b)=>b.createdAt-a.createdAt);
 count.textContent=new Intl.NumberFormat("fa-IR").format(rows.length)+" سند";list.replaceChildren();
 if(!rows.length){const n=template.content.cloneNode(true);if(docs.length){n.querySelector("h3").textContent="نتیجه‌ای پیدا نشد";n.querySelector("p").textContent="عبارت دیگری جست‌وجو کنید یا فیلتر را پاک کنید."}list.append(n);return}
 rows.forEach(d=>{const card=document.createElement("article");card.className="doc-card";const src=d.source&&/^https?:\/\//i.test(d.source)?d.source:"";card.innerHTML='<div class="doc-top"><div><h3>'+esc(d.title)+'</h3><div class="doc-meta">'+(d.article?"بخش: "+esc(d.article)+" · ":"")+"ثبت: "+new Intl.DateTimeFormat("fa-IR").format(new Date(d.createdAt))+'</div></div><span class="status '+esc(d.status)+'">'+(labels[d.status]||labels.unverified)+'</span></div><p>'+esc(d.text)+'</p><div class="doc-actions">'+(src?'<a class="text-button" href="'+esc(src)+'" target="_blank" rel="noopener noreferrer">مشاهده منبع ↗</a>':"")+'<button class="text-button" type="button" data-delete="'+esc(d.id)+'">حذف سند</button></div>';list.append(card)})
}
form.addEventListener("submit",e=>{e.preventDefault();const title=$("docTitle").value.trim(),text=$("docText").value.trim(),source=$("docSource").value.trim();if(!title||!text)return;if(source&&!/^https?:\/\//i.test(source)){alert("نشانی منبع باید با http:// یا https:// آغاز شود.");return}docs.push({id:crypto.randomUUID?crypto.randomUUID():String(Date.now()),title,article:$("docArticle").value.trim(),source,text,status:$("docStatus").value,createdAt:Date.now()});if(save()){form.reset();render()}});
list.addEventListener("click",e=>{const b=e.target.closest("[data-delete]");if(!b)return;if(!confirm("این سند از حافظه محلی این مرورگر حذف شود؟"))return;docs=docs.filter(d=>d.id!==b.dataset.delete);if(save())render()});
search.addEventListener("input",render);$("clearSearch").addEventListener("click",()=>{search.value="";render();search.focus()});render();
})();