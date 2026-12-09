(function(root){
"use strict";
const products=["DESCO","ATVSP","APIFY","RAPIDAPI","X402","SERVICES"];
const presets={"csv-exact-dedup":{"product":"SERVICES","requirement":"Remove exact duplicate rows from an authorized CSV file.","input":"One UTF-8 CSV, up to 500 data rows and 8000 bytes. I will provide the sample after scope agreement.","output":"Cleaned UTF-8 CSV, row counts, duplicates removed and result verification evidence.","criteria":"Preserve header and first-seen row order; one occurrence of every exact row; confirm agreed unique-row count."},"api-integration-review":{"product":"RAPIDAPI","requirement":"Evaluate one catalog comparison or CSV cleaning API before integration.","input":"One authorized redacted sample, intended endpoint and expected result. No API keys in this brief.","output":"Endpoint and plan review, request/response contract, sample acceptance checks and integration recommendation.","criteria":"Match the provider schema and expected business output; document errors and limits; agree scope before any charged call."},"agent-workflow-assessment":{"product":"ATVSP","requirement":"Assess 3 to 5 representative action-taking AI workflows.","input":"Workflow intent, tools, permitted actions, possible consequences, redacted examples and existing review rules.","output":"ALLOW / REVIEW / BLOCK map, acceptance checks, evidence gaps and reliability/metering recommendations.","criteria":"Each workflow has an explicit authority boundary, required evidence, acceptance check and unresolved gap; no live execution."},"x402-reconciliation-review":{"product":"X402","requirement":"Assess one x402 payment-to-accounting reconciliation workflow.","input":"Redacted request correlation IDs, payment evidence examples, network/currency and desired accounting output. No wallet credentials.","output":"Evidence-matching design, duplicate/mismatch checks, exception report and proposed accounting draft mapping.","criteria":"Separate unpaid requests from verified receipts; no duplicate credit; unmatched evidence held for review; no transfer or final ledger posting."},"workflow-automation-sprint":{"product":"SERVICES","requirement":"Scope a Python & API Workflow Automation Sprint.","input":"One authorized Python/API workflow with redacted input, expected output and failure conditions.","output":"Automated Python workflow with idempotent state handling; Unit & regression test suite; Operational runbook & handoff documentation.","criteria":"One agreed workflow produces the expected result; repeat execution and failure handling pass agreed tests."},"apify-catalog-pipeline":{"product":"SERVICES","requirement":"Scope a Custom Apify Actor & Catalog Intelligence Pipeline.","input":"One authorized catalog source, redacted sample, stable identifiers and target delivery format.","output":"Production Apify Actor with structured JSON schema; Webhook/CSV/API delivery integration; Automated quality & regression test suite.","criteria":"Agreed schema, representative change detection and output delivery checks pass; provider costs agreed before deployment."},"mcp-accounting-integration":{"product":"SERVICES","requirement":"Scope a DESCO / MCP & Accounting Bridge Integration Pack.","input":"One authorized MCP workflow or accounting reconciliation scope, redacted sample, permitted actions and expected output.","output":"Scoped MCP tool/connector integration or Zoho Books reconciliation adapter; Cryptographic audit trail & failure-recovery tests; Deployment & verification checklist.","criteria":"Expected output and failure recovery pass agreed fixtures; no financial posting or production actions without separately agreed scope."}};
function preset(product,pilot){
 const value=Object.prototype.hasOwnProperty.call(presets,pilot)?presets[pilot]:null;
 return value&&value.product===product?{...value}:null;
}
const campaignPresets={"bc532ad801222ca11861e4c0":{"product":"RAPIDAPI","requirement":"Assess one PIM catalog API integration.","input":"Two authorized redacted snapshots, stable identifiers and the documented endpoint.","output":"Integration scope, field mapping and a small expected-result fixture.","criteria":"Match selected changed identifiers and values; confirm limits before paid calls."},"e9950ac8d1d6df4f61dbfa3b":{"product":"RAPIDAPI","requirement":"Assess one documented REST endpoint.","input":"Endpoint documentation and one redacted request/response; no keys.","output":"Request/response contract, error handling and acceptance checks.","criteria":"Validate transport, schema and one agreed business output."},"e61b9a62cdaea44ec9cef883":{"product":"SERVICES","requirement":"Remove exact duplicate rows from a customer-owned CSV.","input":"One UTF-8 CSV, up to 500 data rows and 8000 bytes; share sample after agreement.","output":"Cleaned CSV, row counts and output hash.","criteria":"Preserve headers and first-seen order; match expected unique row count."},"f17b9329d035940a90ae11f8":{"product":"SERVICES","requirement":"Review acceptance of one existing automation workflow.","input":"Redacted workflow input, expected output, allowed actions and known failures.","output":"Acceptance matrix and implementation options.","criteria":"Agree representative fixtures, expected state changes and recovery behavior."},"668467499ad4cf896b66cf2b":{"product":"SERVICES","requirement":"Assess a failing CSV or API workflow and scope its recovery.","input":"Redacted input/output example, failing step, expected result and a non-sensitive error description.","output":"Written diagnosis and bounded remediation proposal, subject to feasibility and agreed quote.","criteria":"Reproduce the agreed failure where feasible, define expected output and measurable acceptance checks."},"95ca0bda3ecfaf627eccb497":{"product":"SERVICES","requirement":"Scope an enquiry-to-CRM data preparation pilot for a small business.","input":"Fictional or redacted enquiry spreadsheet sample, required CRM import columns and duplicate rule.","output":"Reviewed import-ready CSV, field mapping and row-count checks, subject to agreed feasibility and quote.","criteria":"Match agreed columns, duplicate rule and row counts; flag incomplete records for review. No live CRM write."},"c70b47337eeec41c6889ef2f":{"product":"DESCO","requirement":"Assess one repeatable authorized Windows desktop task.","input":"Target app, paired-device availability, non-sensitive test input and allowed actions.","output":"Bounded pilot scope and independently verifiable expected output.","criteria":"Confirm expected end state, preserve source data and document failure cases."},"f6857bf4a2b2c571a85c6dbf":{"product":"DESCO","requirement":"Assess one cloud-to-Windows workflow handoff.","input":"Orchestrator, authorized input, correlation ID, Windows runner and permitted action.","output":"Handoff scope, result verification and timeout/retry behavior.","criteria":"Traceable handoff and independent expected end-state check on a fixture."}};
function campaignPreset(product,campaign){
 const v=Object.prototype.hasOwnProperty.call(campaignPresets,campaign)?campaignPresets[campaign]:null;
 return v&&v.product===product?{...v}:null;
}
function campaignReference(product, campaign, originatingProduct) {
 const ref=String(campaign||"");
 if(!/^[a-f0-9]{24}$/.test(ref)||!products.includes(product))return "";
 if(originatingProduct!==undefined && originatingProduct!==product)return "";
 const known=Object.prototype.hasOwnProperty.call(campaignPresets,ref)?campaignPresets[ref]:null;
 return known&&known.product!==product?"":ref;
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
 ...(campaignReference(v.product,v.campaign,v.originatingProduct)?["Campaign reference: "+campaignReference(v.product,v.campaign,v.originatingProduct)]:[]),""].join("\n");
 return {subject,body,mailto:"mailto:info@digicrem.com?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body)};
}
if(typeof module!=="undefined"&&module.exports)module.exports={build,products,preset,campaignPreset,campaignReference};
if(!root.document)return;
const doc=root.document, $=id=>doc.getElementById(id);
const query=new URLSearchParams(root.location.search);
const chosen=query.get("product"), campaign=query.get("utm_campaign");
if(products.includes(chosen))$("product").value=chosen;
const initial=preset(chosen,query.get("pilot"))||campaignPreset(chosen,campaign);
if(initial)for(const k of ["requirement","input","output","criteria"])$(k).value=initial[k];

let current=null;
$("brief").addEventListener("submit",event=>{
 event.preventDefault();
 try {
  const v={};for(const k of ["product","requirement","input","output","criteria","timeline"])v[k]=$(k).value;
  v.campaign=campaign;v.originatingProduct=chosen;current=build(v);$("subject").textContent=current.subject;$("body").textContent=current.body;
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
