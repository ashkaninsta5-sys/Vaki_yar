(() => {
"use strict";
const KEY="vakeelyar.documents.v1", MAX_IMPORT_BYTES=5*1024*1024;
const $=id=>document.getElementById(id);
const form=$("documentForm"),list=$("documentList"),search=$("searchInput"),statusFilter=$("statusFilter"),count=$("documentCount"),template=$("emptyState");
let docs=[];
try{const v=JSON.parse(localStorage.getItem(KEY)||"[]");docs=Array.isArray(v)?v.filter(isDocument):[]}catch{}
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const labels={verified:"بررسی‌شده توسط کاربر",historical:"نسخه تاریخی",unverified:"بررسی‌نشده"};
function isDocument(d){
 return !!d&&typeof d==="object"&&typeof d.title==="string"&&typeof d.text==="string"&&
  ["verified","historical","unverified"].includes(d.status)&&
  (d.source==null||typeof d.source==="string")&&
  (d.article==null||typeof d.article==="string")&&
  (d.officialNumber==null||typeof d.officialNumber==="string")&&
  (d.adoptedAt==null||typeof d.adoptedAt==="string")&&
  (d.effectiveFrom==null||typeof d.effectiveFrom==="string")&&
  Number.isFinite(Number(d.createdAt));
}
function save(){
 try{localStorage.setItem(KEY,JSON.stringify(docs));return true}
 catch{alert("ذخیره‌سازی مرورگر ممکن نیست. فضای خالی مرورگر را بررسی کنید.");return false}
}
function render(){
 const q=search.value.trim().toLocaleLowerCase("fa");
 const selectedStatus=statusFilter?statusFilter.value:"all";
 const rows=docs.filter(d=>(selectedStatus==="all"||d.status===selectedStatus)&&[d.title,d.article,d.officialNumber,d.adoptedAt,d.effectiveFrom,d.source,d.text,labels[d.status]].join(" ").toLocaleLowerCase("fa").includes(q)).sort((a,b)=>Number(b.createdAt)-Number(a.createdAt));
 count.textContent=new Intl.NumberFormat("fa-IR").format(docs.length)+" سند";
 list.replaceChildren();
 if(!rows.length){
  const n=template.content.cloneNode(true);
  if(docs.length){n.querySelector("h3").textContent="نتیجه‌ای پیدا نشد";n.querySelector("p").textContent="عبارت دیگری جست‌وجو کنید یا فیلتر را پاک کنید."}
  list.append(n);return;
 }
 rows.forEach(d=>{
  const card=document.createElement("article");card.className="doc-card";
  const src=d.source&&/^https?:\/\//i.test(d.source)?d.source:"";
  const legalMeta=[d.officialNumber?"شماره رسمی: "+esc(d.officialNumber):"",d.adoptedAt?"تصویب: "+esc(d.adoptedAt):"",d.effectiveFrom?"لازم‌الاجرا از: "+esc(d.effectiveFrom):""].filter(Boolean).join(" · ");
  card.innerHTML='<div class="doc-top"><div><h3>'+esc(d.title)+'</h3><div class="doc-meta">'+(d.article?"بخش: "+esc(d.article)+" · ":"")+"ثبت: "+new Intl.DateTimeFormat("fa-IR").format(new Date(Number(d.createdAt)))+'</div>'+(legalMeta?'<div class="doc-meta legal-meta">'+legalMeta+'</div>':"")+'</div><span class="status '+esc(d.status)+'">'+(labels[d.status]||labels.unverified)+'</span></div><p>'+esc(d.text)+'</p><div class="doc-actions">'+(src?'<a class="text-button" href="'+esc(src)+'" target="_blank" rel="noopener noreferrer">مشاهده منبع ↗</a>':"")+'<button class="text-button" type="button" data-delete="'+esc(d.id)+'">حذف سند</button></div>';
  list.append(card);
 });
}
form.addEventListener("submit",e=>{
 e.preventDefault();
 const title=$("docTitle").value.trim(),text=$("docText").value.trim(),source=$("docSource").value.trim();
 if(!title||!text)return;
 if(source&&!/^https?:\/\//i.test(source)){alert("نشانی منبع باید با http:// یا https:// آغاز شود.");return}
 docs.push({id:crypto.randomUUID?crypto.randomUUID():String(Date.now()),title,article:$("docArticle").value.trim(),officialNumber:$("docOfficialNumber").value.trim(),adoptedAt:$("docAdoptedAt").value,effectiveFrom:$("docEffectiveFrom").value,source,text,status:$("docStatus").value,createdAt:Date.now()});
 if(save()){form.reset();render()}
});
list.addEventListener("click",e=>{
 const b=e.target.closest("[data-delete]");if(!b)return;
 if(!confirm("این سند از حافظه محلی این مرورگر حذف شود؟"))return;
 docs=docs.filter(d=>d.id!==b.dataset.delete);if(save())render();
});
$("exportDocuments").addEventListener("click",()=>{
 const payload={format:"vakeelyar-backup",version:1,exportedAt:new Date().toISOString(),documents:docs};
 const blob=new Blob([JSON.stringify(payload,null,2)],{type:"application/json;charset=utf-8"});
 const url=URL.createObjectURL(blob),a=document.createElement("a");
 a.href=url;a.download="vakeelyar-backup-"+new Date().toISOString().slice(0,10)+".json";
 document.body.append(a);a.click();a.remove();URL.revokeObjectURL(url);
});
$("importDocuments").addEventListener("click",()=>$("importFile").click());
$("importFile").addEventListener("change",async e=>{
 const file=e.target.files&&e.target.files[0];if(!file)return;
 try{
  if(file.size>MAX_IMPORT_BYTES)throw new Error("حجم فایل پشتیبان بیش از ۵ مگابایت است.");
  const parsed=JSON.parse(await file.text());
  const incoming=Array.isArray(parsed)?parsed:parsed&&parsed.format==="vakeelyar-backup"&&parsed.version===1?parsed.documents:null;
  if(!Array.isArray(incoming)||!incoming.every(isDocument))throw new Error("ساختار فایل پشتیبان معتبر نیست یا نسخه آن پشتیبانی نمی‌شود.");
  const valid=incoming.map(d=>({...d,id:String(d.id||((crypto.randomUUID&&crypto.randomUUID())||Date.now())),createdAt:Number(d.createdAt)}));
  const mode=confirm("برای ادغام با اسناد فعلی «تأیید» را بزنید. برای جایگزینی کامل، «لغو» را بزنید و سپس انتخاب را دوباره انجام دهید.");
  if(mode){
   const byId=new Map(docs.map(d=>[d.id,d]));valid.forEach(d=>byId.set(d.id,d));docs=Array.from(byId.values());
  }else{
   if(!confirm("تمام اسناد فعلی این مرورگر با محتوای فایل پشتیبان جایگزین شود؟ این کار برگشت‌پذیر نیست."))return;
   docs=valid;
  }
  if(save()){render();alert("بازیابی پشتیبان انجام شد.");}
 }catch(err){alert(err instanceof Error?err.message:"خواندن فایل پشتیبان ناموفق بود.");}
 finally{e.target.value="";}
});
search.addEventListener("input",render);
if(statusFilter)statusFilter.addEventListener("change",render);
$("clearSearch").addEventListener("click",()=>{search.value="";render();search.focus()});
render();
})();