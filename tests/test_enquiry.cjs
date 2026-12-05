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
