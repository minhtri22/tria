// CP220 native anchor head direction and retention dependency.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}










function analyze(raw,ar,pins){
const Q=10n**24n,B=BigInt,req=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a,lo=a=>a.reduce(min),hi=a=>a.reduce(max);
const fl=(a,b)=>{req(b>0n,"den");return a>=0n?a/b:-((-a+b-1n)/b)},ce=(a,b)=>-fl(-a,b),I=x=>[x,x],Z=I(0n),enc=x=>x.map(B);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),sum=a=>a.reduce(add,Z);
const mul=(a,b)=>{const v=a.flatMap(x=>b.map(y=>x*y));return[fl(lo(v),Q),ce(hi(v),Q)]};
const div=(a,b)=>{req(b[0]>0n,"div");return[lo(a.flatMap(x=>b.map(y=>fl(x*Q,y)))),hi(a.flatMap(x=>b.map(y=>ce(x*Q,y))))]};
const ab=a=>[a[0]<=0n&&a[1]>=0n?0n:min(abs(a[0]),abs(a[1])),max(abs(a[0]),abs(a[1]))],relu=a=>a.map(x=>max(0n,x)),U=(a,b)=>ce(a*b,Q);
for(const [k,v] of Object.entries(raw))req(sha256(v)===pins[k],"pin "+k);req(sha256(ar)===pins.anchor&&ar.length===2448,"anchor");
const A=JSON.parse(raw.cp216),C=JSON.parse(raw.cp217),E=JSON.parse(raw.cp218),R=JSON.parse(raw.cp219),QA=JSON.parse(raw.cp219qa),r=B(R.radius);
req(R.parent_checkpoint===218&&R.inherited_ids===122&&R.reference_coupling_preserved===79&&R.excluded_certificates_preserved===6&&A.geometry.certified_routing_radius===R.radius&&E.radius===R.radius&&C.radius===R.radius&&QA.common_support.direction.join(",")==="1,-1","inheritance");
const dv=new DataView(ar.buffer,ar.byteOffset,ar.byteLength);
const w=Array.from({length:306},(_,i)=>{const t=dv.getBigUint64(8*i,true),e=Number((t>>52n)&2047n),v=(t>>63n?-1n:1n)*((t&((1n<<52n)-1n))+(e===0?0n:1n<<52n)),k=e===0?-1074:e-1075;req(e!==2047,"finite");return k>=0?I((v<<B(k))*Q):[fl(v*Q,1n<<B(-k)),ce(v*Q,1n<<B(-k))]});
const P=Object.fromEntries(R.keys.map(k=>[k,A.point_records[k]||C.reference_records[k]])),T=P.T0_00,refs=Object.values(C.reference_records),M=Array.from({length:32},(_,j)=>w.slice(16+6*j,22+6*j)),c=Array.from({length:32},(_,j)=>sub(w[272+j],w[240+j]));
const z0=T.z.map(enc),f0=T.f.map(enc),targetX=R.points.T0_00.x.map(enc),Lx=ce(hi(targetX.map(x=>x[1]))-lo(targetX.map(x=>x[0])),2n),D=B(QA.necessary_budget.max_lower);
req(refs.length===192&&refs.every(p=>p.z.length===32),"reference records");
const refbase=refs.map(p=>({key:p.key,label:p.label,slack:sub(p.label?enc(p.margin):neg(enc(p.margin)),enc(p.floor))}));
const units=[];
for(let j=0;j<32;j++){
 const v=M[j].slice(0,2),k=[max(ab(v[0])[0],ab(v[1])[0]),max(ab(v[0])[1],ab(v[1])[1])];
 const sign=c[j][1]<0n?"negative":c[j][0]>0n?"positive":"unresolved";req(k[0]>0n&&sign!=="unresolved","anchor nonzero");
 const u=v.map(x=>div(x,k)),budget=mul(ab(c[j]),k);
 const dev=[ab(sub(u[0],I(Q))),ab(add(u[1],I(Q)))];
 const alignment_distance=[max(dev[0][0],dev[1][0]),max(dev[0][1],dev[1][1])];
 const diff=sub(v[0],v[1]),same=ab(add(v[0],v[1]));
 const rayDist=diff[0]>0n?[fl(same[0],2n),ce(same[1],2n)]:diff[1]<=0n?k:[0n,k[1]];
 const orthant=v[0][0]>0n&&v[1][1]<0n;
 const route=U(U(r,Lx),ab(v[0])[1]+ab(v[1])[1]);
 const head=ab(f0[0])[1]+ab(f0[1])[1]+2n*Q+2n*U(r,Lx);
 const offsetLower=fl(max(0n,ab(z0[j])[0]-route)*Q,head);
 const readoutLower=sign==="positive"?fl(c[j][0],2n):0n,necessary=max(rayDist[0],max(offsetLower,readoutLower));
 const h={};
 for(const [key,p] of Object.entries(R.points)){
   const a=p.nom.map((x,i)=>mul(u[i],I(B(x))));
   h[key]=relu(sum(a));
 }
 const js=R.circuits.map(a=>sum(a.tri.map((key,i)=>mul(enc(a.nominal_weights[i]),h[key]))));
 const robust=js.map((x,i)=>[max(0n,x[0]-B(R.circuits[i].error)),x[1]+B(R.circuits[i].error)]);
 const minusQ=sub(h.R734,h.R617),qrob=[minusQ[0]-B(R.pair_error),minusQ[1]+B(R.pair_error)];
 const contribution={};for(const key of R.keys)contribution[key]=mul(c[j],relu(enc(P[key].z[j])));
 const refcon=refs.map((p,i)=>{
   const a=mul(c[j],relu(enc(p.z[j]))),signed=p.label?a:neg(a),def=sub(signed,refbase[i].slack);
   return {key:p.key,signed,def,necessary:def[0]>0n};
 });
 const necessity_counts=[0,1].map(y=>refcon.filter((p,i)=>refbase[i].label===y&&p.necessary).length);
 units.push({unit:j,readout:c[j],gradient:v,gradient_norm:k,readout_sign:sign,normalized_direction:u,budget,correct_orthant:orthant,alignment_distance,ray_distance:rayDist,anchor_target_z:z0[j],target_routing_offset_upper:route,target_head_offset_coefficient:head,target_offset_head_lower:offsetLower,negative_readout_head_lower:readoutLower,exact_aligned_hinge_head_lower:necessary,abstract_centered:{nominal_J:js,nominal_minus_Q:minusQ,robust_J:robust,robust_minus_Q:qrob,all_three_positive:robust.every(x=>x[0]>0n)&&qrob[0]>0n},anchor_contributions:contribution,reference_contributions:refcon,necessity_counts});
}
const negUnits=units.filter(x=>x.readout_sign==="negative"),posUnits=units.filter(x=>x.readout_sign==="positive"),negBudget=sum(negUnits.map(x=>x.budget)),posBudget=sum(posUnits.map(x=>x.budget));
const compatible=negUnits.filter(x=>x.abstract_centered.all_three_positive),orthant=negUnits.filter(x=>x.correct_orthant),critical=compatible.filter(x=>x.necessity_counts.some(n=>n>0));
const groupRefs=refbase.map((p,i)=>{const signed=sum(compatible.map(u=>u.reference_contributions[i].signed)),def=sub(signed,p.slack);return {...p,group_signed_contribution:signed,removal_deficit:def,necessary:def[0]>0n}});
const frozenC1=units.every(x=>A.geometry.triangle.every(key=>P[key].mask[x.unit]===T.mask[x.unit]));req(frozenC1,"anchor C1 same mask");
return {operation:"TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",parent_checkpoint:219,inherited_ids:124,pins,grid:String(Q),radius:r,excluded_certificates_preserved:6,reference_coupling_preserved:79,units,summary:{negative_budget:negBudget,positive_budget:posBudget,negative_budget_threshold:D,negative_budget_above_threshold:negBudget[0]>D,negative_units:negUnits.map(x=>x.unit),positive_units:posUnits.map(x=>x.unit),negative_correct_orthant:orthant.map(x=>x.unit),negative_robust_centered:compatible.map(x=>x.unit),negative_robust_centered_budget:sum(compatible.map(x=>x.budget)),negative_robust_centered_with_anchor_necessity:critical.map(x=>x.unit),minimum_exact_aligned_hinge_head_lower:lo(negUnits.map(x=>x.exact_aligned_hinge_head_lower)),minimum_exact_aligned_hinge_head_lower_all_units:lo(units.map(x=>x.exact_aligned_hinge_head_lower)),anchor_protected_circuit_J_zero:frozenC1,group_removal_necessity_counts:[0,1].map(y=>groupRefs.filter(p=>p.label===y&&p.necessary).length)},groupRefs,LP:0,model_calls:0,updates:0,candidates:0,prior_scientific_replays:0,architecture_changed:false,actual_cap_changed:false,limits:"S349 inherited domain only. Anchor budgets from binary coefficients. Exact aligned hinge lower is necessary for literal CP219 direction, target-zero offset and negative readout, not general feasibility. Existing-direction target-centered support is abstract geometry, not a changed model. Removal deficits are algebraic counterfactuals with all other anchor contributions fixed, not actual ablations or proof of irreplaceability. Actual simultaneous compensation unresolved."};
}
if(typeof module!=='undefined')module.exports={analyze,sha256,decode64};
