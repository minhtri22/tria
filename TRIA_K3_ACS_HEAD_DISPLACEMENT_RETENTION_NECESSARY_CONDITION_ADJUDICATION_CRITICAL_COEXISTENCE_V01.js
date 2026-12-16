// CP212 critical functional coexistence; exact evidence algebra, no model execution.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}


function analyze(raw8,raw9,raw10,raw11,anchor){
const op="TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",Q=10n**24n,EPS=Q/10n**12n,delta=Q/1000000n;
const req=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a,amin=a=>a.reduce(min),amax=a=>a.reduce(max),gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a},S=a=>String(a);
const pins={cp208:"259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe",cp209:"5be24c7e31f2530137d32cb47a6261a48b8803f11e29e25699d808f2ef8f68b6",cp210:"648b10e98cc1281b02b1ad48985b8e930f96718ef706198903ce1aa71fbcb2c3",cp211:"6df5b72c7f0ad1636a5159e9822064ceaa00af2e7d37a92bd2f7b6722fd817d0","227":"806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1"};
for(const [k,raw] of [["cp208",raw8],["cp209",raw9],["cp210",raw10],["cp211",raw11],["227",anchor]])req(sha256(raw)===pins[k],"pin "+k);
req(anchor.length===2448,"anchor schema");
const C8=JSON.parse(raw8),C9=JSON.parse(raw9),C10=JSON.parse(raw10),C11=JSON.parse(raw11);req(C11.parent_checkpoint===210&&C11.inherited_ids===106&&C11.operation===op,"CP211 identity");
const R=(a,b=1n)=>{req(b!==0n,"rational zero");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]},parse=s=>{let [a,b="1"]=String(s).split("/");return R(BigInt(a),BigInt(b))},rp=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rn=a=>[-a[0],a[1]],rs=(a,b)=>rp(a,rn(b)),rm=(a,b)=>R(a[0]*b[0],a[1]*b[1]),rc=(a,b)=>{const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0},rz=R(0n),ro=R(1n),rabs=a=>a[0]<0n?rn(a):a,rmin=(a,b)=>rc(a,b)<=0?a:b,rmax=(a,b)=>rc(a,b)>=0?a:b,rsum=a=>a.reduce(rp,rz),rstr=a=>`${a[0]}/${a[1]}`;
const fl=(a,b)=>{req(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b)},ce=(a,b)=>-fl(-a,b),iv=a=>[fl(a[0]*Q,a[1]),ce(a[0]*Q,a[1])],I=a=>[a,a],Z=I(0n),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),sum=a=>a.reduce(add,Z),mul=(a,b)=>{let v=a.flatMap(x=>b.map(y=>x*y));return [fl(amin(v),Q),ce(amax(v),Q)]},around=(a,e)=>[a[0]-e,a[1]+e],relu=a=>[max(0n,a[0]),max(0n,a[1])],ab=a=>max(abs(a[0]),abs(a[1])),enc=x=>x.map(BigInt),num=x=>Number(x)/Number(Q);
function readW(bytes){const d=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);return Array.from({length:306},(_,i)=>{const b=d.getBigUint64(i*8,true),s=b>>63n?-1n:1n,e=Number((b>>52n)&2047n),m=b&((1n<<52n)-1n);req(e!==2047,"finite binary64");let v=s*(e===0?m:m+(1n<<52n)),k=e===0?-1074:e-1023-52;return k>=0?R(v<<BigInt(k)):R(v,1n<<BigInt(-k))})}
const w=readW(anchor),W=C8.results["227"].witnesses,h=C9.results["227"],r=C10.results["227"],t=C11.results["227"],crit=[11,13,16,29],names=Object.keys(h.circuits);
req(names.length===5&&Object.keys(C11.results["349"].cases).length===1,"scope");
const union=[...new Set(Object.values(t.cases).flatMap(c=>c.reference_obligations.filter(x=>x.rectangle_critical_needed).map(x=>x.key)))].sort();req(union.length===12,"cert reference identities");
const out={operation:op,parent_checkpoint:211,scientific_base:"0c14e55b8e44e655b2737bf409d274bca9f9fdf6",inherited_ids:108,source_pins:pins,grid_denominator:S(Q),seed:"227",critical_units:crit,reference_union:union,circuit_names:names,LP:0,model_calls:0,updates:0,observer_reads:0,candidates:0,prior_pair_replays:0,prior_circuit_replays:0,prior_hidden_replays:0,prior_routing_replays:0,prior_head_replays:0,architecture_changed:false,actual_cap_changed:false,results:{}};
const M0=Array.from({length:32},(_,j)=>w.slice(16+6*j,22+6*j)),b0=w.slice(208,240),c0=Array.from({length:32},(_,j)=>rs(w[272+j],w[240+j]));
const anchorCircuits=[];
for(const k of names){
 const ww=Object.entries(h.circuits[k]).map(([b,v])=>[b,parse(v)]);req(ww.every(([b,v])=>W[b].kind==="protected"&&W[b].strict&&rc(v,rz)>0)&&rc(rsum(ww.map(x=>x[1])),ro)===0,"weights");
 const anchorInterval=p=>[iv(parse(p.anchor_interval[0]))[0],iv(parse(p.anchor_interval[1]))[1]],target=anchorInterval(W[k]),mix=sum(ww.map(([b,v])=>mul(iv(v),anchorInterval(W[b])))),gap=sub(target,mix);
 req(W[k].kind==="target"&&rc(parse(W[k].floor),R(1n,1000000n))===0&&ww.every(([b])=>anchorInterval(W[b])[1]<0n),"target and strict protected");
 anchorCircuits.push({center:k,protected_weights:h.circuits[k],anchor_target:target,anchor_protected_mixture:mix,anchor_circuit_contrast:gap,required:delta,contrast_certified:gap[0]>delta,target_margin_certified:target[0]>=delta,target_failure_certified:target[1]<delta});
}
out.anchor_circuits=anchorCircuits;
for(const [name,old] of Object.entries(h.cases)){
 const route=r.cases[name],cp=t.cases[name],rates=route.routing_rates.map(BigInt),uh=iv(parse(old.U_H))[1],c=crit.map(j=>around(iv(c0[j]),2n*uh));
 req(old.U_R===route.U_R&&old.U_H===route.U_H&&cp.U_R===old.U_R&&cp.U_H===old.U_H&&JSON.stringify(cp.critical_units)===JSON.stringify(crit),"inherited scope");
 req(c.every(x=>x[1]<0n),"all critical readouts negative");
 const refRecords=[],cert=[],unresolved=[],newSignRows=[];
 for(const a of cp.reference_obligations){
  const p=W[a.key];req(p.kind==="reference"&&p.q===3&&p.label===a.label,"reference source");
  const floor=iv(parse(p.floor)),C=enc(a.rectangle_critical),O=enc(a.rectangle_complement),full=add(C,O),need=floor[0]-O[1],lowerSlack=full[0]-floor[1],allocSlack=C[0]-need;
  req(BigInt(a.floor)===floor[0]&&BigInt(a.rectangle_required_critical_lower)===need&&a.rectangle_critical_needed===(need>0n),"CP211 certificate");
  // A sufficient uniform condition uses upper-rounded exact retention floor.
  const robust=lowerSlack>=0n,necessaryAllocationAutomatic=C[0]>=need;
  const x={key:a.key,label:a.label,roles:a.roles,floor,critical:C,complement:O,full_margin:full,required_critical_lower:need,allocated_lower_slack:allocSlack,full_lower_slack:lowerSlack,rectangle_critical_needed:a.rectangle_critical_needed,allocated_necessity_automatic:necessaryAllocationAutomatic,full_retention_robust:robust,union_member:union.includes(a.key)};
  refRecords.push(x);if(need>0n)cert.push(x);if(!robust)unresolved.push(x.key);
  if(!x.union_member)continue;
  req(p.label===0,"selected negative references");
  const xx=p.x.map(parse),uv=p.nominal_uv.map(parse),maxx=iv(xx.map(rabs).reduce(rmax))[1],span=iv(rs(xx.reduce(rmax),xx.reduce(rmin)))[1];
  const err=p.roles.map(i=>ce(EPS*maxx,Q)+ce(rates[i]*span,Q)),feat=uv.map((v,i)=>around(iv(v),err[i]));
  const units=crit.map((j,k)=>{
   const m=M0[j].map(a=>around(iv(a),uh)),b=around(iv(b0[j]),uh),z=add(add(sum([0,1].map(i=>mul(m[i],feat[i]))),m[5]),b),cls=z[0]>0n?"strict_active":z[1]<0n?"strict_inactive":"not_fixed",a=mul(neg(c[k]),relu(z));
   return {unit:j,readout:c[k],preactivation:z,activation_class:cls,signed_contribution:a};
  });
  const local=sum(units.map(u=>u.signed_contribution));req(local[0]<=C[1]&&local[1]>=C[0],"reference interval overlap");
  newSignRows.push({key:a.key,feature_intervals:feat,routing_errors:err,units,critical_local:local,inherited_critical:C});
 }
 req(refRecords.length===192&&newSignRows.length===12&&cert.length===(name==="CP204"?12:11),"reference counts");
 const circuits=[];
 for(const k of names){
  const units=old.units.map(u=>{
   const x=u.circuits[k],J=[iv(parse(x.J[0]))[0],iv(parse(x.J[1]))[1]],read=[iv(parse(u.readout[0]))[0],iv(parse(u.readout[1]))[1]],D=[iv(parse(x.D[0]))[0],iv(parse(x.D[1]))[1]],favorable=mul(neg(read),J);
   req(J[0]>=0n&&J[1]>=J[0],"J interval");return {unit:u.unit,critical:crit.includes(u.unit),J,readout:read,D,anchor_mixture_class:x.anchor_mixture_class,full_class:x.full_class,mixture_class:x.mixture_class,jensen_contribution:favorable,prior_contribution_upper:iv(parse(x.contribution_upper))[1]};
  });
  const C=units.filter(u=>u.critical),O=units.filter(u=>!u.critical),J=sum(C.map(u=>u.jensen_contribution)),noncriticalJ=sum(O.map(u=>u.jensen_contribution)),anchorForced=C.filter(u=>u.anchor_mixture_class==="forced_mixed"&&u.readout[1]<0n).map(u=>u.unit);
  // A lower bound on critical full circuit contribution from the noncritical upper;
  // not a strictly positive Jensen quota because routing can supply contrast.
  const otherUpper=O.reduce((s,u)=>s+u.prior_contribution_upper,0n),criticalNeed=delta-otherUpper;
  const routeUpper=units.reduce((s,u)=>s+ce(ab(u.readout)*ab(u.D),Q),0n),jensenNecessary=delta-routeUpper;
  req(noncriticalJ[0]===0n&&noncriticalJ[1]===0n&&anchorForced.length>0,"S227 nonlinear localization");
  circuits.push({center:k,critical_jensen:J,noncritical_jensen:noncriticalJ,positive_jensen_uniform:J[0]>0n,anchor_forced_mixed_units:anchorForced,anchor_positive_jensen:anchorForced.length>0,noncritical_full_upper:otherUpper,critical_full_required_strict_lower:criticalNeed,positive_critical_full_required:criticalNeed>0n,route_only_upper:routeUpper,jensen_required_strict_lower:jensenNecessary,positive_jensen_quota_proven:jensenNecessary>0n,units:C});
 }
 const allUnion=refRecords.filter(x=>x.union_member),summary={certificates_inherited:cert.length,certificates_automatic:cert.filter(x=>x.allocated_necessity_automatic).length,certificates_full_retention_robust:cert.filter(x=>x.full_retention_robust).length,union_reference_full_robust:allUnion.filter(x=>x.full_retention_robust).length,all_q3_full_robust:refRecords.filter(x=>x.full_retention_robust).length,all_q3_unresolved:unresolved,certificate_min_allocated_slack:num(amin(cert.map(x=>x.allocated_lower_slack))),certificate_min_full_retention_slack:num(amin(cert.map(x=>x.full_lower_slack))),union_min_full_retention_slack:num(amin(allUnion.map(x=>x.full_lower_slack))),strict_active_reference_unit_rows:newSignRows.flatMap(x=>x.units).filter(x=>x.activation_class==="strict_active").length,strict_inactive_reference_unit_rows:newSignRows.flatMap(x=>x.units).filter(x=>x.activation_class==="strict_inactive").length,not_fixed_reference_unit_rows:newSignRows.flatMap(x=>x.units).filter(x=>x.activation_class==="not_fixed").length,anchor_positive_jensen_circuits:circuits.filter(x=>x.anchor_positive_jensen).length,uniform_positive_jensen_circuits:circuits.filter(x=>x.positive_jensen_uniform).length,uniform_positive_jensen_centers:circuits.filter(x=>x.positive_jensen_uniform).map(x=>x.center),positive_critical_full_quota_circuits:circuits.filter(x=>x.positive_critical_full_required).length,positive_jensen_quota_circuits:circuits.filter(x=>x.positive_jensen_quota_proven).length};
 req(summary.certificates_full_retention_robust===cert.length,"cert references robust");
 out.results[name]={U_R:old.U_R,U_H:old.U_H,reference_obligations:refRecords,critical_reference_activation:newSignRows,circuit_coexistence:circuits,summary};
}
out.status="CERTIFIED_REFERENCE_RETENTION_NONBINDING_AND_JENSEN_COEXISTENCE_SCOPED_ACQUISITION_UNRESOLVED";
out.limits="S227 two existing rectangles only; CP211 inherited sufficient interval lower bound does not certify entire K1/K2 domain. Anchor coexistence of positive Jensen and reference retention does not satisfy all absolute K3 target margins. Positive Jensen is not a proven quantitative necessary quota with movable routing. No actual parameter candidate, model call, prior head analysis replay, LP, update, architecture or cap change. S349 not reopened.";
return out;
}
if (typeof module !== 'undefined') module.exports={analyze,sha256,decode64};
