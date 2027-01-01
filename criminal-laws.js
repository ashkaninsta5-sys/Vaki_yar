(() => {
"use strict";
const DATA=[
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
 {key:"cheque-issuance-law-1355",url:"docs/legal-content/cheque-issuance-law-1355-articles.json"},
 {key:"historical:taazirat-book-five-1375",url:"docs/legal-content/taazirat-book-five-1375-historical-articles.json",historical:true},
 {key:"historical:computer-crimes-law-1388",url:"docs/legal-content/computer-crimes-law-1388-historical-articles.json",historical:true},
 {key:"historical:anti-narcotics-law-1367",url:"docs/legal-content/anti-narcotics-law-1367-historical-articles.json",historical:true}
];
const $=id=>document.getElementById(id);
const select=$("criminalLawSelect"),search=$("criminalLawSearch"),article=$("criminalLawArticle"),results=$("criminalLawResults"),status=$("criminalLawStatus");
const initialParams=new URLSearchParams(location.search);
let laws=[],all=[];
const fa=s=>String(s??"").replace(/[۰-۹]/g,d=>"۰۱۲۳۴۵۶۷۸۹".indexOf(d));
const norm=s=>String(s??"").toLocaleLowerCase("fa").replace(/[يى]/g,"ی").replace(/ك/g,"ک").trim();
function show(rows){
 results.replaceChildren();
 if(!rows.length){results.textContent="ماده‌ای با این جست‌وجو پیدا نشد.";return}
 const frag=document.createDocumentFragment();
 rows.slice(0,40).forEach(({law,item})=>{
  const card=document.createElement("article");card.className="criminal-law-article";
  const h=document.createElement("h3");h.textContent=law.title+" · ماده "+item.article;
  if(law.historical){
   const warning=document.createElement("strong");warning.className="criminal-law-status";warning.textContent="آرشیو تاریخی، نه قانون جاری";
   const note=document.createElement("p");note.className="criminal-law-consolidation-note";note.textContent="این متن برای سابقه و پژوهش نگهداری شده است. وجود آن در آرشیو به معنی اعتبار یا لازم‌الاجرا بودن نیست.";
   card.append(warning,note);
  }
  const body=document.createElement("p");body.textContent=item.text;
  const meta=document.createElement("small");meta.textContent=law.verification;
  card.append(h,body);
  if(item.consolidation){
   const state=document.createElement("strong");state.className="criminal-law-status";state.textContent="وضعیت: "+item.consolidation.status_label;
   const note=document.createElement("p");note.className="criminal-law-consolidation-note";note.textContent=item.consolidation.note;
   card.append(state,note);
  }
  card.append(meta);frag.append(card);
 });
 results.append(frag);
 if(rows.length>40){const more=document.createElement("p");more.className="doc-meta";more.textContent="۴۰ نتیجه نخست از "+rows.length+" نتیجه نمایش داده شد. عبارت جست‌وجو را دقیق‌تر کن.";results.append(more)}
}
function filter(){
 const q=norm(search.value),key=select.value;
 const rows=all.filter(x=>(key==="all"?!x.law.historical:x.law.key===key)&&(!q||norm(x.item.article+" "+x.item.heading+" "+x.item.text).includes(q)));
 show(rows);status.textContent=rows.length+" ماده/نتیجه از متن داخلی قوانین";
}
async function load(){
 try{
  laws=await Promise.all(DATA.map(async d=>{
   const r=await fetch(d.url,{cache:"no-store"});if(!r.ok)throw new Error("بارگذاری "+d.key+" ناموفق بود");
   const v=await r.json();if(!Array.isArray(v.articles)||!v.articles.length)throw new Error("مجموعه مواد خالی است: "+d.key);
   return {...v,key:d.key};
  }));
  all=laws.flatMap(law=>law.articles.map(item=>({law,item})));
  status.textContent="متن جاری و آرشیو تاریخی جداگانه قابل انتخاب‌اند. آرشیو تاریخی برای استناد به حکم لازم‌الاجرا نیست.";
  const initialLaw=initialParams.get("law"),initialArticle=initialParams.get("article");
  if(initialLaw&&DATA.some(d=>d.key===initialLaw))select.value=initialLaw;
  if(initialArticle){article.value=initialArticle;search.value="";const target=all.filter(x=>(!initialLaw||x.law.key===initialLaw)&&String(x.item.article).replace(/\s+/g,"")===String(initialArticle).replace(/\s+/g,""));if(target.length){show(target);status.textContent="ماده "+initialArticle+" از پیوند جست‌وجوی یکپارچه نمایش داده شد."}else filter()}else filter();
 }catch(e){status.textContent="بارگذاری متن کامل ناموفق بود: "+e.message+"؛ اتصال اینترنت را بررسی و صفحه را تازه‌سازی کن."}
}
search.addEventListener("input",filter);select.addEventListener("change",filter);
$("criminalLawGo").addEventListener("click",()=>{
 const n=fa(article.value).replace(/[٠-٩]/g,d=>"٠١٢٣٤٥٦٧٨٩".indexOf(d)).replace(/\s+/g,"").trim();
 if(!n){status.textContent="شماره ماده را وارد کن.";return}
 const key=select.value;
 const rows=all.filter(x=>(key==="all"?!x.law.historical:x.law.key===key)&&String(x.item.article).replace(/\s+/g,"")===n);
 show(rows);status.textContent=rows.length?"ماده "+n+" نمایش داده شد.": "ماده "+n+" در مجموعه انتخاب‌شده پیدا نشد.";
});
load();
})();