const {build,products}=require("../docs/growth/enquiry.js");
const assert=require("node:assert/strict");
for(const product of products){
 const v={product,requirement:"Test & inspect",input:"CSV\ninput",output:"Clean report",criteria:"100 rows, no errors",timeline:""};
 const r=build(v);
 assert.equal(r.subject,"DigiCrem Growth Enquiry | "+product);
 const u=new URL(r.mailto);
 assert.equal(u.pathname,"info@digicrem.com");
 assert.equal(u.searchParams.get("subject"),r.subject);
 assert.equal(u.searchParams.get("body"),r.body);
 assert.match(r.body,/Available input: CSV input/);
 assert.match(r.body,/Acceptance criteria: 100 rows, no errors/);
 assert.equal(r.body.split("\n").filter(x=>x.startsWith("Available input:")).length,1);
 assert.throws(()=>build({...v,input:""}));
 assert.throws(()=>build({...v,output:"x".repeat(241)}));
 assert.throws(()=>build({...v,product:"SERVICES&bcc=other@example.org"}));
}
console.log("SIX_STREAM_ENQUIRY_CONTRACT_PASS");

const sample={product:"DESCO",requirement:"pilot",input:"file",output:"result",criteria:"exact result"};
const cid="a".repeat(24);
assert.match(build({...sample,campaign:cid}).body,new RegExp("Campaign reference: "+cid));
assert.ok(!build({...sample,campaign:"bad\nCampaign reference: "+cid}).body.includes("Campaign reference:"));
console.log("CAMPAIGN_REFERENCE_CONTRACT_PASS");

const {preset}=require("../docs/growth/enquiry.js");
const pairs=[["SERVICES","csv-exact-dedup"],["RAPIDAPI","api-integration-review"],["ATVSP","agent-workflow-assessment"],["X402","x402-reconciliation-review"]];
for(const [product,pilot] of pairs){
 const v=preset(product,pilot);
 assert.ok(v);assert.equal(v.product,product);
 const draft=build({...v,campaign:cid});
 assert.equal(draft.subject,"DigiCrem Growth Enquiry | "+product);
 assert.match(draft.body,/Campaign reference:/);
 for(const key of ["requirement","input","output","criteria"])assert.ok(v[key].length>0&&v[key].length<=240);
 assert.equal(preset("DESCO",pilot),null);
 v.requirement="Changed";assert.notEqual(preset(product,pilot).requirement,"Changed");
}
assert.equal(preset("SERVICES","__proto__"),null);
assert.equal(preset("SERVICES","constructor"),null);
assert.equal(preset("SERVICES","unknown"),null);
console.log("FOUR_SCOPED_PILOT_PRESETS_PASS");

// All known campaign/product combinations and stream switching.
const {campaignReference,campaignPreset}=require("../docs/growth/enquiry.js");
const knownCampaigns=["bc532ad801222ca11861e4c0","e9950ac8d1d6df4f61dbfa3b","e61b9a62cdaea44ec9cef883","f17b9329d035940a90ae11f8","668467499ad4cf896b66cf2b","95ca0bda3ecfaf627eccb497","c70b47337eeec41c6889ef2f","f6857bf4a2b2c571a85c6dbf"];
let count=0;
for(const campaign of knownCampaigns)for(const product of products){
 const r=build({...sample,product,campaign,originatingProduct:product});
 assert.equal(r.body.includes("Campaign reference: "+campaign),!!campaignPreset(product,campaign));count++;
}
for(const product of products){
 assert.equal(campaignReference(product,cid,product),cid);count++;
 for(const other of products.filter(x=>x!==product)){
  assert.equal(campaignReference(product,cid,other),"");count++;
 }
}
for(const invalid of ["","xyz","x".repeat(24),null]){
 assert.equal(campaignReference("DESCO",invalid,"DESCO"),"");count++;
}
assert.equal(campaignReference("DESCO",cid,null),"");count++;
const valid=build({...sample,campaign:cid,originatingProduct:"DESCO"});
const parsed=new URL(valid.mailto);
assert.equal(parsed.pathname,"info@digicrem.com");count++;
assert.equal(parsed.searchParams.get("body"),valid.body);count++;
assert.equal(valid.subject,"DigiCrem Growth Enquiry | DESCO");count++;
console.log("CAMPAIGN_ATTRIBUTION_CHECKS_PASS="+count);

// Current live campaign CTA and quotation draft must agree on the advertised scope.
for(const [cid,term] of [["668467499ad4cf896b66cf2b","failing CSV or API"],["95ca0bda3ecfaf627eccb497","enquiry-to-CRM"]]){
 const p=campaignPreset("SERVICES",cid);assert.ok(p.requirement.includes(term));
 const d=build({...p,campaign:cid,originatingProduct:"SERVICES"});
 assert.ok(d.body.includes(term));assert.ok(d.body.includes("Campaign reference: "+cid));
 assert.equal(new URL(d.mailto).searchParams.get("body"),d.body);
 assert.equal(campaignPreset("DESCO",cid),null);
}
console.log("LIVE_CAMPAIGN_SCOPE_MATCH_PASS");
