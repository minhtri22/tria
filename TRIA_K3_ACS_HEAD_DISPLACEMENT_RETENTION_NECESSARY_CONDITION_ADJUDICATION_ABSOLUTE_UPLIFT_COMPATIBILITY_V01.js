// CP222 absolute uplift after granting contribution-preserving curvature.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}












function analyze(raw,pins){
const Q=10n**24n,delta=Q/1000000n,B=BigInt,req=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,lo=a=>a.reduce(min),fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b),enc=a=>a.map(B),relu=x=>max(0n,x);
for(const [k,v] of Object.entries(raw))req(sha256(v)===pins[k],"source "+k);
const A=JSON.parse(raw.cp216),C=JSON.parse(raw.cp217),U=JSON.parse(raw.cp221rows),S=JSON.parse(raw.cp221),QA=JSON.parse(raw.cp221qa);
req(S.parent_checkpoint===220&&S.inherited_ids===126&&S.excluded_certificates_preserved===6&&S.reference_coupling_preserved===79&&S.radius_preserved===A.geometry.certified_routing_radius&&C.radius===S.radius_preserved&&QA.rows_sha256===pins.cp221rows&&QA.verified.alternative.join(",")==="7,24","inheritance");
const T=A.point_records.T0_00,tm=enc(T.margin),def=delta-tm[1],all=S.summary.inactive_units,groups=[{name:"alternatives_7_24",units:[7,24]},{name:"all_nondecreasing_7_24_31",units:[7,24,31]},{name:"all_eight_target_inactive",units:all}];
const P=[...Object.entries(A.point_records).filter(([k,p])=>p.kind==="protected").map(([key,p])=>({key,kind:"protected",...p,floor:["0","0"]})),...Object.values(C.reference_records).filter(p=>p.label===0).map(p=>({...p,kind:"reference"}))];req(P.length===456&&P.filter(p=>p.kind==="protected").length===312,"roster");
const results={};
for(const group of groups){
 const bound=group.units.map(j=>{const u=U.find(x=>x.unit===j),z=enc(T.z[j]),c=enc(u.c);req(u.class==="INACTIVE"&&z[1]<0n&&c[0]>0n&&enc(u.t).every((v,i)=>v===z[i]),"unit binding");return {unit:j,readout_abs:c,target_z:z,offset_upper:-z[0],inherited_interval:enc(u.retention_interval)}});
 // Grant every nonnegative offset keeping T inactive; this outer relaxation includes all CP221 intervals, regardless of caps or reference feasibility.
 const rows=P.map(p=>{
  const m=enc(p.margin),g=enc(p.floor),slackUpper=-m[0]-g[0];req(-m[1]-g[1]>=0n,"source margin");
  const relief=bound.map(u=>{const z=enc(p.z[u.unit]),a=relu(z[1]+u.offset_upper)-relu(z[1]);return {unit:u.unit,z,activation_gain_upper:a,relief_upper:ce(a*u.readout_abs[1],Q)}});
  const total=relief.reduce((s,x)=>s+x.relief_upper,0n),upper=slackUpper+total,gap=def-upper;
  return {key:p.key,kind:p.kind,anchor_margin:m,floor:g,slack_upper:slackUpper,unit_relief:relief,total_relief_upper:total,bias_upper:upper,additional_relative_uplift_lower:gap,positive_gap:gap>0n,strict:p.kind==="protected"};
 });
 const best=rows.reduce((a,b)=>a.bias_upper<b.bias_upper?a:b),positive=rows.filter(x=>x.positive_gap);
 results[group.name]={units:group.units,bounds:bound,rows,limiting_witness:best.key,common_bias_upper:best.bias_upper,remaining_relative_uplift_lower:best.additional_relative_uplift_lower,strict_if_limiting_protected:best.strict,positive_gap_counts:{reference:positive.filter(x=>x.kind==="reference").length,protected:positive.filter(x=>x.kind==="protected").length},R734:rows.find(x=>x.key==="R734"),B44525:rows.find(x=>x.key==="B44525"),B43558:rows.find(x=>x.key==="B43558"),bias_only_excluded:best.bias_upper<def};
}
return {operation:"TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",parent_checkpoint:221,inherited_ids:128,pins,grid:String(Q),radius_preserved:S.radius_preserved,excluded_certificates_preserved:6,reference_coupling_preserved:79,target:"T0_00",target_anchor:tm,target_deficit_lower:def,negative_witnesses:P.length,results,LP:0,model_calls:0,updates:0,candidates:0,prior_scientific_replays:0,actual_cap_changed:false,architecture_changed:false,limits:"Fixed S349 anchor routing. Outer relaxation grants all nonnegative offsets of specified CP221 inactive units keeping target activation zero, even beyond certified reference intervals or caps. All other changes are collected in a residual nonbias output term, not assumed independent or realizable. Bound on offset relief uses anchor gradient/readout and only these offsets; for arbitrary combined native changes define residual by exact subtraction. No offsets selected, no new curvature interval, no new update rule. Bias-only completion excluded in these families; general simultaneous realization unresolved. S227, other targets and full domains not adjudicated."};
}
if(typeof module!=='undefined')module.exports={analyze,sha256};
