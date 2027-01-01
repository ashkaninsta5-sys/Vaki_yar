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
search.addEventListener("input",()=>{render();if(repositorySearch){repositorySearch.value=search.value;renderRepositoryCatalog();}});
if(statusFilter)statusFilter.addEventListener("change",render);
$("clearSearch").addEventListener("click",()=>{search.value="";render();search.focus()});

const repositorySearch=$("repositorySearch"),repositoryCategory=$("repositoryCategory"),repositoryResults=$("repositoryResults"),repositoryCount=$("repositoryCount"),repositoryHint=$("repositoryHint");
let repositoryDocs=[];
function normalizeSearch(value){
 return String(value||"").toLocaleLowerCase("fa").replace(/[يى]/g,"ی").replace(/ك/g,"ک").replace(/[۰-۹]/g,d=>String("۰۱۲۳۴۵۶۷۸۹".indexOf(d))).replace(/[٠-٩]/g,d=>String("٠١٢٣٤٥٦٧٨٩".indexOf(d))).trim();
}
function renderRepositoryCatalog(){
 if(!repositoryResults)return;
 const q=normalizeSearch(repositorySearch.value);
 const category=repositoryCategory.value;
 const rows=repositoryDocs.filter(d=>(category==="all"||d.category===category)&&(!q||normalizeSearch(d.title+" "+d.searchText+" "+d.path).includes(q)));
 repositoryCount.textContent=new Intl.NumberFormat("fa-IR").format(repositoryDocs.length)+" پرونده";
 repositoryResults.replaceChildren();
 if(!rows.length){const p=document.createElement("p");p.className="search-hint";p.textContent="پرونده‌ای با این عبارت پیدا نشد.";repositoryResults.append(p);return}
 const shown=rows.slice(0,60);
 shown.forEach(d=>{
  const item=document.createElement("article");item.className="repository-result";
  const title=document.createElement("b");title.textContent=d.title;
  const meta=document.createElement("small");meta.textContent=d.category+" · "+d.path.split("/").pop();
  const link=document.createElement("a");link.href=(d.path.startsWith("http://")||d.path.startsWith("https://"))?d.path:"https://github.com/ashkaninsta5-sys/Vaki_yar/blob/main/"+d.path;link.target="_blank";link.rel="noopener noreferrer";link.textContent="بازکردن سند در GitHub ↗";
  item.append(title,meta,link);
  if(Array.isArray(d.relatedPrecedents)&&d.relatedPrecedents.length){
   d.relatedPrecedents.forEach(precedent=>{
    const relation=document.createElement("div");relation.className="doc-meta related-precedent";
    const label=document.createElement("b");label.textContent="رأی وحدت رویه مرتبط ("+({direct:"استناد مستقیم",interpretive:"تطبیق تفسیری",historical_or_analogous:"ارجاع تاریخی"}[precedent.relationType]||"ارتباط موضوعی")+"): ";
    const a=document.createElement("a");a.href="https://github.com/ashkaninsta5-sys/Vaki_yar/blob/main/"+precedent.precedent.path;a.target="_blank";a.rel="noopener noreferrer";a.textContent=precedent.precedent.title+"، مورخ "+precedent.precedent.date;
    const basis=document.createElement("p");basis.textContent=precedent.basis;
    const note=document.createElement("p");note.textContent=precedent.note;
    relation.append(label,a,basis,note);item.append(relation);
   });
  }
  repositoryResults.append(item);
 });
 if(rows.length>shown.length){const p=document.createElement("p");p.className="search-hint";p.textContent="۶۰ نتیجه نخست از "+new Intl.NumberFormat("fa-IR").format(rows.length)+" نتیجه نمایش داده شده است. برای محدودکردن نتایج، عبارت دقیق‌تری وارد کنید.";repositoryResults.append(p)}
}
async function loadRepositoryCatalog(){
 if(!repositoryResults)return;
 try{
  const response=await fetch("legal-library-index.json",{cache:"no-cache"});
  if(!response.ok)throw new Error("HTTP "+response.status);
  const data=await response.json();
  if(data.version!==1||!Array.isArray(data.documents))throw new Error("ساختار فهرست معتبر نیست");
  repositoryDocs=data.documents.filter(d=>d&&typeof d.title==="string"&&typeof d.path==="string"&&typeof d.category==="string");
  const criminalSources=[
   {key:"islamic-penal-code-1392",url:"docs/legal-content/islamic-penal-code-1392-articles.json"},
   {key:"taazirat-book-five-1375",url:"docs/legal-content/taazirat-book-five-1375-articles.json"},
   {key:"computer-crimes-law-1388",url:"docs/legal-content/computer-crimes-law-1388-articles.json"},
   {key:"electronic-evidence-regulation-1393",url:"docs/legal-content/electronic-evidence-regulation-1393-articles.json"},
   {key:"criminal-procedure-code-1392",url:"docs/legal-content/criminal-procedure-code-1392-articles.json"},
   {key:"anti-corruption-fraud-law-1367",url:"docs/legal-content/anti-corruption-fraud-law-1367-articles.json"},
   {key:"transfer-of-nonowned-property-law-1308",url:"docs/legal-content/transfer-of-nonowned-property-law-1308-articles.json"},
   {key:"introducing-nonowned-property-law-1308",url:"docs/legal-content/introducing-nonowned-property-law-1308-articles.json"},
   {key:"collusion-to-commit-fraud-law-1307",url:"docs/legal-content/collusion-to-commit-fraud-law-1307-articles.json"},
   {key:"anti-narcotics-law-1367",url:"docs/legal-content/anti-narcotics-law-1367-articles.json"},
   {key:"arms-and-ammunition-law-1390",url:"docs/legal-content/arms-and-ammunition-law-1390-articles.json"},
   {key:"cheque-issuance-law-1355",url:"docs/legal-content/cheque-issuance-law-1355-articles.json"}
  ];
  const criminalSets=await Promise.all(criminalSources.map(async source=>{
   const response=await fetch(source.url,{cache:"no-cache"});
   if(!response.ok)throw new Error("بارگذاری متن قوانین کیفری ناموفق بود: "+source.key);
   const law=await response.json();
   if(!Array.isArray(law.articles))throw new Error("ساختار مجموعه مواد معتبر نیست: "+source.key);
   return law.articles.map(item=>({
    title:law.title+" · ماده "+item.article,
    path:"criminal-laws.html?law="+encodeURIComponent(source.key)+"&article="+encodeURIComponent(item.article),
    category:"متون مواد قانونی کیفری",
    searchText:[item.article,item.heading,item.text,item.consolidation&&item.consolidation.status_label,item.consolidation&&item.consolidation.note].filter(Boolean).join(" "),
   }));
  }));
  const precedentResponse=await fetch("docs/legal-content/article-precedent-links-fa.json",{cache:"no-cache"});
  if(!precedentResponse.ok)throw new Error("بارگذاری پیوند آرای وحدت رویه ناموفق بود");
  const precedentData=await precedentResponse.json();
  if(precedentData.version!==1||!Array.isArray(precedentData.links))throw new Error("ساختار پیوند آرای وحدت رویه معتبر نیست");
  const precedentMap=new Map();
  precedentData.links.forEach(link=>{
   if(!link||typeof link.lawKey!=="string"||typeof link.article!=="string"||!link.precedent||typeof link.precedent.number!=="string")return;
   const key=link.lawKey+"|"+normalizeSearch(link.article).replace(/\s/g,"");
   if(!precedentMap.has(key))precedentMap.set(key,[]);
   precedentMap.get(key).push(link);
  });
  criminalSets.forEach((set,index)=>{
   const lawKey=criminalSources[index].key;
   set.forEach(article=>{
    const match=article.path.match(/[?&]article=([^&]+)/);
    if(!match)return;
    const number=decodeURIComponent(match[1]);
    article.relatedPrecedents=precedentMap.get(lawKey+"|"+normalizeSearch(number).replace(/\s/g,""))||[];
   });
  });
  repositoryDocs.push(...criminalSets.flat());
  const categories=[...new Set(repositoryDocs.map(d=>d.category))].sort((a,b)=>a.localeCompare(b,"fa"));
  categories.forEach(c=>{const option=document.createElement("option");option.value=c;option.textContent=c;repositoryCategory.append(option)});
  repositoryHint.textContent="جست‌وجو در عنوان، حوزه، متن اسناد و متن مواد قوانین کیفری "+new Intl.NumberFormat("fa-IR").format(repositoryDocs.length)+" پرونده ثبت‌شده در مخزن انجام می‌شود؛ برای مشاهده متن ماده یا سند کامل، پیوند بازکردن را انتخاب کنید.";
  renderRepositoryCatalog();
 }catch(error){repositoryCount.textContent="فهرست در دسترس نیست";repositoryResults.replaceChildren();const p=document.createElement("p");p.className="search-hint";p.textContent="بارگذاری فهرست اسناد ناموفق بود. اتصال اینترنت یا انتشار فایل فهرست را بررسی کنید.";repositoryResults.append(p);console.error(error)}
}
if(repositorySearch)repositorySearch.addEventListener("input",renderRepositoryCatalog);
if(repositoryCategory)repositoryCategory.addEventListener("change",renderRepositoryCatalog);
loadRepositoryCatalog();
render();
})();