(function(root){
"use strict";
const products=["DESCO","ATVSP","APIFY","RAPIDAPI","X402","SERVICES"];
const presets={"csv-exact-dedup":{"product":"SERVICES","requirement":"Remove exact duplicate rows from an authorized CSV file.","input":"One UTF-8 CSV, up to 500 data rows and 8000 bytes. I will provide the sample after scope agreement.","output":"Cleaned UTF-8 CSV, row counts, duplicates removed and result verification evidence.","criteria":"Preserve header and first-seen row order; one occurrence of every exact row; confirm agreed unique-row count."},"api-integration-review":{"product":"RAPIDAPI","requirement":"Evaluate one catalog comparison or CSV cleaning API before integration.","input":"One authorized redacted sample, intended endpoint and expected result. No API keys in this brief.","output":"Endpoint and plan review, request/response contract, sample acceptance checks and integration recommendation.","criteria":"Match the provider schema and expected business output; document errors and limits; agree scope before any charged call."},"agent-workflow-assessment":{"product":"ATVSP","requirement":"Assess 3 to 5 representative action-taking AI workflows.","input":"Workflow intent, tools, permitted actions, possible consequences, redacted examples and existing review rules.","output":"ALLOW / REVIEW / BLOCK map, acceptance checks, evidence gaps and reliability/metering recommendations.","criteria":"Each workflow has an explicit authority boundary, required evidence, acceptance check and unresolved gap; no live execution."},"x402-reconciliation-review":{"product":"X402","requirement":"Assess one x402 payment-to-accounting reconciliation workflow.","input":"Redacted request correlation IDs, payment evidence examples, network/currency and desired accounting output. No wallet credentials.","output":"Evidence-matching design, duplicate/mismatch checks, exception report and proposed accounting draft mapping.","criteria":"Separate unpaid requests from verified receipts; no duplicate credit; unmatched evidence held for review; no transfer or final ledger posting."}};
function preset(product,pilot){
 const value=Object.prototype.hasOwnProperty.call(presets,pilot)?presets[pilot]:null;
 return value&&value.product===product?{...value}:null;
}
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
if(typeof module!=="undefined"&&module.exports)module.exports={build,products,preset};
if(!root.document)return;
const doc=root.document, $=id=>doc.getElementById(id);
const query=new URLSearchParams(root.location.search);
const chosen=query.get("product"), campaign=query.get("utm_campaign");
if(products.includes(chosen))$("product").value=chosen;
const initial=preset(chosen,query.get("pilot"));
if(initial)for(const k of ["requirement","input","output","criteria"])$(k).value=initial[k];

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
