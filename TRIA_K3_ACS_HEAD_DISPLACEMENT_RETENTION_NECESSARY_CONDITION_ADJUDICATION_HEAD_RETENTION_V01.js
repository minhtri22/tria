// CP211 exact source algebra; no model execution.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}

function analyze(c8raw,c9raw,c10raw,anchorBytes){
const op="TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",Q=10n**24n,EPS=Q/10n**12n;
const req=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a,amin=a=>a.reduce(min),amax=a=>a.reduce(max),gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a};
const pins={cp208:"259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe",cp209:"5be24c7e31f2530137d32cb47a6261a48b8803f11e29e25699d808f2ef8f68b6",cp210:"648b10e98cc1281b02b1ad48985b8e930f96718ef706198903ce1aa71fbcb2c3","227":"806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1","349":"6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804"};
req(sha256(c8raw)===pins.cp208&&sha256(c9raw)===pins.cp209&&sha256(c10raw)===pins.cp210,"terminal pins");for(const seed of ["227","349"])req(anchorBytes[seed].length===2448&&sha256(anchorBytes[seed])===pins[seed],"anchor pin "+seed);
const C8=JSON.parse(c8raw),C9=JSON.parse(c9raw),C10=JSON.parse(c10raw);req(C10.parent_checkpoint===209&&C10.knowledge_ids_inherited===104&&C10.operation===op,"CP210 identity");
const R=(a,b=1n)=>{req(b!==0n,"rational zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]},parse=s=>{const [a,b="1"]=String(s).split("/");return R(BigInt(a),BigInt(b))},rp=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rn=a=>[-a[0],a[1]],rs=(a,b)=>rp(a,rn(b)),rm=(a,b)=>R(a[0]*b[0],a[1]*b[1]),rc=(a,b)=>{let t=a[0]*b[1]-a[1]*b[0];return t<0n?-1:t>0n?1:0},rz=R(0n),ro=R(1n),rabs=a=>a[0]<0n?rn(a):a,rmin=(a,b)=>rc(a,b)<=0?a:b,rmax=(a,b)=>rc(a,b)>=0?a:b,rsum=a=>a.reduce(rp,rz),dot=(a,b)=>rsum(a.map((x,i)=>rm(x,b[i]))),rstr=a=>`${a[0]}/${a[1]}`;
const fl=(a,b)=>{req(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b)},ce=(a,b)=>-fl(-a,b),iv=a=>[fl(a[0]*Q,a[1]),ce(a[0]*Q,a[1])],I=a=>[a,a],Z=I(0n),One=I(Q),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),sum=a=>a.reduce(add,Z),mul=(a,b)=>{const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(amin(v),Q),ce(amax(v),Q)]},join=(a,b)=>{let z=[max(a[0],b[0]),min(a[1],b[1])];req(z[0]<=z[1],"empty sound intersection");return z},ab=a=>max(abs(a[0]),abs(a[1])),relu=a=>[max(0n,a[0]),max(0n,a[1])],around=(a,e)=>[a[0]-e,a[1]+e],digits=a=>Number(a)/Number(Q),S=a=>a.toString();
function readW(bytes){const d=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);return Array.from({length:306},(_,i)=>{const b=d.getBigUint64(i*8,true),s=b>>63n?-1n:1n,e=Number((b>>52n)&2047n),m=b&((1n<<52n)-1n);req(e!==2047,"finite binary64");let v=s*(e===0?m:m+(1n<<52n)),k=e===0?-1074:e-1023-52;return k>=0?R(v<<BigInt(k)):R(v,1n<<BigInt(-k))})}
const out={operation:op,parent_checkpoint:210,scientific_base:"314c657c6b77d037350db7c0dcee4852512a777d",inherited_ids:106,source_pins:pins,grid_denominator:S(Q),LP:0,model_calls:0,updates:0,observer_reads:0,candidates:0,prior_pair_replays:0,prior_circuit_replays:0,prior_hidden_replays:0,prior_routing_replays:0,architecture_changed:false,actual_cap_changed:false,results:{}};
for(const seed of ["227","349"]){
 const w=readW(anchorBytes[seed]),src=C8.results[seed],h=C9.results[seed],r=C10.results[seed],pr=r.nominal_probability_rows.map(a=>a.map(parse)),P={};
 for(const [k,p] of Object.entries(src.witnesses))P[k]={...p,x:p.x.map(parse),uv:p.nominal_uv.map(parse),floor:parse(p.floor)};
 const M0=Array.from({length:32},(_,j)=>w.slice(16+6*j,22+6*j)),b0=w.slice(208,240),c0=Array.from({length:32},(_,j)=>rs(w[272+j],w[240+j])),d0=rs(w[305],w[304]);
 const cases={};
 for(const [name,old] of Object.entries(h.cases)){
  const inherited=r.cases[name],uh=iv(parse(old.U_H))[1],rates=inherited.routing_rates.map(BigInt),M=M0.map(row=>row.map(x=>around(iv(x),uh))),b=b0.map(x=>around(iv(x),uh)),c=c0.map(x=>around(iv(x),2n*uh));
  req(old.U_R===inherited.U_R&&old.U_H===inherited.U_H&&old.units.length===32&&old.summary.circuit_unit_rows===inherited.hidden_rows_inherited,"case scope");
  const names=Object.keys(h.circuits),crit=old.units.filter(u=>Object.values(u.circuits).some(v=>v.usable_nonlinear)).map(u=>u.unit),critset=new Set(crit),other=Array.from({length:32},(_,j)=>j).filter(j=>!critset.has(j));
  // Each preactivation form is a nominal affine feature plus a common routing residual, not a model call.
  function form(items,actual){
   const uv=[rz,rz],X=Array.from({length:4},()=>Array.from({length:2},()=>Array(4).fill(rz)));let weight=rz;
   for(const [k,a] of items){let p=P[k];weight=rp(weight,a);for(let l=0;l<2;l++){uv[l]=rp(uv[l],rm(a,p.uv[l]));if(actual)for(let i=0;i<4;i++)X[p.roles[l]][l][i]=rp(X[p.roles[l]][l][i],rm(a,p.x[i]))}}
   req(rc(weight,ro)===0,"preactivation convex form");
   return {uv,X,actual,items};
  }
  function routeErr(X,l){let z=0n;for(let r=0;r<4;r++){const x=X[r][l],a=iv(x.map(rabs).reduce(rmax))[1],s=iv(rs(x.reduce(rmax),x.reduce(rmin)))[1];z+=ce(EPS*a,Q)+ce(rates[r]*s,Q)}return z}
  function pre(f,j,anchor=false){
   const u=f.uv.map((x,l)=>around(iv(x),anchor?(f.actual?ce(EPS*iv(rsum(f.items.map(([k,a])=>rm(rabs(a),P[k].x.map(rabs).reduce(rmax)))))[1],Q):0n):routeErr(f.X,l)));
   const mm=anchor?M0[j].map(iv):M[j],bb=anchor?iv(b0[j]):b[j];return add(add(sum([0,1].map(l=>mul(mm[l],u[l]))),mm[5]),bb)
  }
  const forms={},jterms=[];
  for(const a of names){const ww=Object.entries(h.circuits[a]).map(([k,v])=>[k,parse(v)]);req(rc(rsum(ww.map(x=>x[1])),ro)===0&&ww.every(([k,v])=>P[k].kind==="protected"&&rc(v,rz)>0),"circuit source");for(const [k,v] of ww){if(!forms[k])forms[k]=form([[k,ro]],true);jterms.push([k,rn(v)])}const id="mean_"+a;forms[id]=form(ww,true);req(forms[id].uv.every((v,i)=>rc(v,P[a].uv[i])===0),"inherited barycentric mean");jterms.push([id,ro])}
  // Aggregate repeated witnesses exactly; -sum Jensen = sum ReLU(means) - weighted ReLU(points).
  function merge(terms){const a={};for(const [k,v] of terms)a[k]=rp(a[k]||rz,v);return Object.entries(a).filter(([k,v])=>v[0]!==0n)}
  const JT=merge(jterms);req(rc(rsum(JT.map(x=>x[1])),rz)===0,"Jensen coefficient cancellation");
  const pIntervals={};for(const [k,f] of Object.entries(forms))pIntervals[k]=Array.from({length:32},(_,j)=>pre(f,j));
  // Sound shared affine envelope. ReLU(z) = alpha*z + residual; bound signed residual at endpoints and zero.
  // For each chosen alpha, combine nominal features AND signed raw routing inputs before taking common M,b support.
  function envelope(terms,j,direction){
   let best=null,bestPolicy=-1;
   for(let policy=0;policy<4;policy++){
    let a=[rz,rz],bias=rz,constant=0n,X=Array.from({length:4},()=>Array.from({length:2},()=>Array(4).fill(rz)));
    for(const [k,w0] of terms){
     const w=direction===1?w0:rn(w0),z=pIntervals[k][j];let alpha;
     if(z[0]>=0n)alpha=Q;else if(z[1]<=0n)alpha=0n;
     else if(policy===0)alpha=fl(z[1]*Q,z[1]-z[0]);
     else if(policy===1)alpha=z[0]+z[1]>=0n?Q:0n;
     else if(policy===2)alpha=0n;else alpha=Q;
     const ar=R(alpha,Q),kcoef=rm(w,ar),f=forms[k];
     // Evaluate residual exactly with outward grid; signed maximum includes zero iff interval straddles.
     const test=[z[0],z[1],...(z[0]<0n&&z[1]>0n?[0n]:[])];
     const e=amax(test.map(t=>mul(iv(w),sub(I(max(0n,t)),mul(I(alpha),I(t))))[1]));
     constant+=e;bias=rp(bias,kcoef);for(let l=0;l<2;l++){a[l]=rp(a[l],rm(kcoef,f.uv[l]));for(let r=0;r<4;r++)for(let i=0;i<4;i++)X[r][l][i]=rp(X[r][l][i],rm(kcoef,f.X[r][l][i]))}
    }
    const u=a.map((x,l)=>around(iv(x),routeErr(X,l))),v=constant+add(add(sum([0,1].map(l=>mul(M[j][l],u[l]))),mul(M[j][5],iv(bias))),mul(b[j],iv(bias)))[1];
    if(best===null||v<best){best=v;bestPolicy=policy}
   }
   return {upper:best,policy:bestPolicy};
  }
  const J=old.units.map((u,j)=>{const z=names.map(a=>u.circuits[a].J.map(BigIntSafe));return [z.reduce((s,x)=>s+iv(x[0])[0],0n),z.reduce((s,x)=>s+iv(x[1])[1],0n)]});
  function BigIntSafe(x){return parse(x)}
  const refRecords=[],refKeys=Object.keys(P).filter(k=>P[k].kind==="reference"&&P[k].q===3);
  req(refKeys.length===192,"q3 references");
  for(const k of refKeys){
   const p=P[k],f=form([[k,ro]],true),signed=p.label?1n:-1n,sign=I(signed*Q);
   const A=crit.map(j=>mul(sign,mul(iv(c0[j]),relu(pre(f,j,true))))),C=crit.map(j=>mul(sign,mul(c[j],relu(pre(f,j)))));
   const ac=sum(A),cap=sum(C),anchorSigned=mul(sign,[iv(parse(p.anchor_interval[0]))[0],iv(parse(p.anchor_interval[1]))[1]]);
   const anchorComplement=sub(anchorSigned,ac),rectComplement=add(mul(sign,around(iv(d0),2n*uh)),sum(other.map(j=>mul(sign,mul(c[j],relu(pre(f,j)))))));
   const floor=iv(p.floor)[0],need=floor-rectComplement[1],anchorNeed=floor-anchorComplement[1];
   req(anchorSigned[0]>=floor,"inherited reference floor");
   refRecords.push({key:k,label:p.label,roles:p.roles,floor,anchor_signed:anchorSigned,anchor_critical:ac,anchor_complement:anchorComplement,rectangle_critical:cap,rectangle_complement:rectComplement,anchor_critical_needed:anchorNeed>0n,rectangle_critical_needed:need>0n,anchor_required_critical_lower:anchorNeed,rectangle_required_critical_lower:need,reference_excluded:cap[1]<need});
  }
  const tests=[];
  for(const t of inherited.reference_mixed_tests){
   const A="N_"+t.a,B="N_"+t.b;for(const [id,k] of [[A,t.a],[B,t.b]])if(!forms[id]){forms[id]=form([[k,ro]],false);pIntervals[id]=Array.from({length:32},(_,j)=>pre(forms[id],j))}
   req(P[t.a].label===1&&P[t.b].label===0&&P[t.a].kind==="reference"&&P[t.b].kind==="reference","pair identity");
   const RT=[[A,ro],[B,R(-1n)]],mix=merge([...RT,...JT]),units=[];
   for(let j=0;j<32;j++){
    // New shared nominal head enclosure; no re-evaluation of CP210's routing support.
    const d= sum([0,1].map(l=>mul(M[j][l],iv(rs(P[t.a].uv[l],P[t.b].uv[l]))))),za=pIntervals[A][j],zb=pIntervals[B][j];
    let ref=join(sub(relu(za),relu(zb)),[min(0n,d[0]),max(0n,d[1])]);
    if(za[0]>=0n&&zb[0]>=0n)ref=join(ref,d);
    const ru=envelope(RT,j,1),rl=envelope(RT,j,-1);ref=join(ref,[-rl.upper,ru.upper]);
    const jo=J[j],base=sub(ref,jo),mu=envelope(mix,j,1),ml=envelope(mix,j,-1),combined=join(base,[-ml.upper,mu.upper]);
    // Inherited CP209 per-unit favorable nonlinear upper is sharper than sum of per-circuit J bounds in some cases.
    const jcap=iv(parse(old.units[j].groups.all.nonlinear_upper))[1],ind=mul(c[j],ref)[1]+jcap,shared=mul(c[j],base)[1],aff=mul(c[j],combined)[1];
    const common=min(ind,shared),joint=min(common,aff);
    req(joint<=common&&common<=ind&&combined[0]>=base[0]&&combined[1]<=base[1],"monotone support");
    units.push({unit:j,critical:critset.has(j),readout:c[j],reference_nominal:ref,J:jo,reference_upper:mul(c[j],ref)[1],J_favorable_upper:jcap,independent_upper:ind,common_readout_raw_upper:shared,common_readout_upper:common,affine_hidden:combined,affine_raw_upper:aff,joint_upper:joint,policy_ref_upper:ru.policy,policy_ref_lower:rl.policy,policy_joint_upper:mu.policy,policy_joint_lower:ml.policy});
   }
   const addU=k=>units.reduce((s,x)=>s+x[k],0n),nom=addU("reference_upper"),ind=addU("independent_upper"),readout=addU("common_readout_upper"),aff=addU("joint_upper"),oldUpper=BigInt(t.mixed_upper),route=BigInt(t.shared_mixed_route_upper),threshold=BigInt(t.required_mixed_threshold_lower);
   const bound=min(oldUpper,aff+route),nomPair=min(BigInt(t.pair_upper),nom+BigInt(t.pair_route_upper));
   req(bound<=oldUpper&&aff<=readout&&readout<=ind,"group monotone");
   tests.push({a:t.a,b:t.b,roles:t.roles,required:threshold,inherited_mixed_upper:oldUpper,inherited_route_upper:route,inherited_pair_upper:BigInt(t.pair_upper),inherited_nominal_pair_upper:BigInt(t.nominal_pair_upper),new_nominal_pair_upper:nom,new_pair_upper:nomPair,independent_head_upper:ind,common_readout_upper:readout,shared_affine_head_upper:aff,shared_head_plus_route_upper:aff+route,best_mixed_upper:bound,excluded:bound<=threshold,readout_tightened_units:units.filter(x=>x.common_readout_upper<x.independent_upper).map(x=>x.unit),affine_tightened_units:units.filter(x=>x.joint_upper<x.common_readout_upper).map(x=>x.unit),critical_affine_tightened_units:units.filter(x=>x.critical&&x.joint_upper<x.common_readout_upper).map(x=>x.unit),units});
  }
  const count=(a,k)=>a.filter(x=>x[k]).length,anchorNeeded=refRecords.filter(x=>x.anchor_critical_needed),rectNeeded=refRecords.filter(x=>x.rectangle_critical_needed);
  const summary={critical_units:crit,reference_rows:refRecords.length,anchor_critical_needed:anchorNeeded.length,rectangle_critical_needed:rectNeeded.length,rectangle_reference_exclusions:count(refRecords,"reference_excluded"),anchor_need_max:digits(amax(refRecords.map(x=>x.anchor_required_critical_lower))),rectangle_need_max:digits(amax(refRecords.map(x=>x.rectangle_required_critical_lower))),mixed_tests:tests.length,unit_head_rows:32*tests.length,readout_tightened_unit_rows:tests.reduce((s,x)=>s+x.readout_tightened_units.length,0),affine_tightened_unit_rows:tests.reduce((s,x)=>s+x.affine_tightened_units.length,0),critical_affine_tightened_unit_rows:tests.reduce((s,x)=>s+x.critical_affine_tightened_units.length,0),mixed_upper_improved:tests.filter(x=>x.best_mixed_upper<x.inherited_mixed_upper).length,new_nominal_pair_improved:tests.filter(x=>x.new_nominal_pair_upper<x.inherited_nominal_pair_upper).length,mixed_excluded:count(tests,"excluded"),min_mixed_upper:digits(amin(tests.map(x=>x.best_mixed_upper))),max_reduction:digits(amax(tests.map(x=>x.inherited_mixed_upper-x.best_mixed_upper)))};
  cases[name]={U_R:old.U_R,U_H:old.U_H,inherited_hidden_rows:old.summary.circuit_unit_rows,inherited_circuits:names,critical_units:crit,reference_obligations:refRecords,mixed_tests:tests,summary};
 }
 out.results[seed]={cases};
}
out.status="SHARED_HEAD_FUNCTIONAL_RETENTION_COUPLING_COMPLETE_SCOPED";
out.limits="q3 reference obligations only, critical group is inherited CP209 favorable Jensen union, not necessary architectural units. Anchor complement subtracts certified critical contribution from inherited signed logit enclosure; rectangle complement uses broad interval bounds. New mixed head envelope retains common mixing, bias, and readout within each unit and aggregates shared-row routing residual in Jensen affine terms; CP210 mixed routing upper is inherited unchanged. No independent joint optimization across head units, no full-domain K1/K2, no candidate or model forward. Nonexclusion not feasibility. Four deterministic affine slopes, no LP, no prior experiment replay.";
return out}
if (typeof module !== 'undefined') module.exports={analyze,sha256,decode64};
