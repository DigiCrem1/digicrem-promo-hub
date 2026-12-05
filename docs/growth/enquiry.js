(function(root){
"use strict";
const products=["DESCO","ATVSP","APIFY","RAPIDAPI","X402","SERVICES"];
function oneLine(value,max,required){
 const text=String(value||"").replace(/\s+/g," ").trim();
 if((required&&!text)||text.length>max)throw new Error("Please complete each required field within its length limit.");
 return text;
}
function build(v){
 if(!products.includes(v.product))throw new Error("Choose a valid solution stream.");
 const subject="DigiCrem Growth Enquiry | "+v.product;
 const body=["Hello DigiCrem,","", "I would like to discuss "+v.product+".",
 "Business requirement: "+oneLine(v.requirement,240,true),
 "Available input: "+oneLine(v.input,240,true),
 "Expected output: "+oneLine(v.output,240,true),
 "Acceptance criteria: "+oneLine(v.criteria,240,true),
 "Preferred timeline: "+(oneLine(v.timeline,120,false)||"Flexible"),
 ...(/^[a-f0-9]{24}$/.test(String(v.campaign||""))?["Campaign reference: "+v.campaign]:[]),""].join("\n");
 return {subject,body,mailto:"mailto:info@digicrem.com?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body)};
}
if(typeof module!=="undefined"&&module.exports)module.exports={build,products};
if(!root.document)return;
const doc=root.document, $=id=>doc.getElementById(id);
const query=new URLSearchParams(root.location.search);
const chosen=query.get("product"), campaign=query.get("utm_campaign");
if(products.includes(chosen))$("product").value=chosen;
if(chosen==="SERVICES"&&query.get("pilot")==="csv-exact-dedup"){
 $("requirement").value="Remove exact duplicate rows from an authorized CSV file.";
 $("input").value="One UTF-8 CSV, up to 500 data rows and 8000 bytes. I will provide the sample after scope agreement.";
 $("output").value="Cleaned UTF-8 CSV, row counts, duplicates removed and result verification evidence.";
 $("criteria").value="Preserve header and first-seen row order; one occurrence of every exact row; confirm agreed unique-row count.";
}

let current=null;
$("brief").addEventListener("submit",event=>{
 event.preventDefault();
 try {
  const v={};for(const k of ["product","requirement","input","output","criteria","timeline"])v[k]=$(k).value;
  v.campaign=campaign;current=build(v);$("subject").textContent=current.subject;$("body").textContent=current.body;
  $("mail").href=current.mailto;$("preview").hidden=false;$("status").textContent="Draft prepared. Nothing has been sent.";
  $("preview").scrollIntoView({block:"nearest"});
 }catch(error){current=null;$("preview").hidden=true;root.alert(error.message);}
});
$("brief").addEventListener("input",()=>{current=null;$("preview").hidden=true;$("mail").removeAttribute("href");});
$("copy").addEventListener("click",async()=>{
 if(!current)return;
 try{await root.navigator.clipboard.writeText("To: info@digicrem.com\nSubject: "+current.subject+"\n\n"+current.body);$("status").textContent="Brief copied. Nothing has been sent.";}
 catch(error){$("status").textContent="Copy unavailable. Select the prepared subject and brief above.";}
});
})(typeof globalThis!=="undefined"?globalThis:this);
