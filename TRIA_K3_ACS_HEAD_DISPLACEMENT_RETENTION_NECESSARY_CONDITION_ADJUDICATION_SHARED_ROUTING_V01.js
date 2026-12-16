// CP210 exact source algebra. Node-compatible reproducibility runner; no model execution.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}
function analyze(c8raw,c9raw,anchorBytes){
const op="TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",Q=10n**24n,EPS=Q/10n**12n;
const req=(x,m)=>{if(!x)throw Error(m)};
const pins={cp208:"259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe",cp209:"5be24c7e31f2530137d32cb47a6261a48b8803f11e29e25699d808f2ef8f68b6","227":"806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1","349":"6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804"};
req(sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","sha implementation");req(sha256(c8raw)===pins.cp208&&sha256(c9raw)===pins.cp209,"terminal pins");for(const seed of ["227","349"])req(anchorBytes[seed].length===2448&&sha256(anchorBytes[seed])===pins[seed],"anchor pin "+seed);
const C8=JSON.parse(c8raw),C9=JSON.parse(c9raw);req(C9.parent_checkpoint===208&&C9.inherited_ids===102&&C9.operation===op&&C9.self_qa.circuit_unit_rows===448,"CP209 identity");
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a,arrmin=a=>a.reduce(min),arrmax=a=>a.reduce(max),gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a};
const R=(a,b=1n)=>{req(b!==0n,"rational zero");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]},parse=s=>{const [a,b="1"]=String(s).split("/");return R(BigInt(a),BigInt(b))},rp=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rn=a=>[-a[0],a[1]],rs=(a,b)=>rp(a,rn(b)),rm=(a,b)=>R(a[0]*b[0],a[1]*b[1]),rd=(a,b)=>R(a[0]*b[1],a[1]*b[0]),rc=(a,b)=>{const t=a[0]*b[1]-a[1]*b[0];return t<0n?-1:t>0n?1:0},rzero=R(0n),rone=R(1n),rhalf=R(1n,2n),rabs=a=>a[0]<0n?rn(a):a,rmax=(a,b)=>rc(a,b)>=0?a:b,rmin=(a,b)=>rc(a,b)<=0?a:b,rsum=a=>a.reduce(rp,rzero),rstr=a=>`${a[0]}/${a[1]}`,dot=(a,b)=>rsum(a.map((x,i)=>rm(x,b[i])));
const floor=(a,b)=>{req(b>0n,"positive denominator");return a>=0n?a/b:-((-a+b-1n)/b)},ceil=(a,b)=>-floor(-a,b);
const iv=a=>[floor(a[0]*Q,a[1]),ceil(a[0]*Q,a[1])],I=a=>[a,a],Z=I(0n),One=I(Q),Free=[0n,Q],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),sum=a=>a.reduce(add,Z),mul=(a,b)=>{const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(arrmin(v),Q),ceil(arrmax(v),Q)]},div=(a,b)=>{req(b[0]>0n,"positive interval divisor");const v=[floor(a[0]*Q,b[0]),floor(a[0]*Q,b[1]),floor(a[1]*Q,b[0]),floor(a[1]*Q,b[1])],u=[ceil(a[0]*Q,b[0]),ceil(a[0]*Q,b[1]),ceil(a[1]*Q,b[0]),ceil(a[1]*Q,b[1])];return [arrmin(v),arrmax(u)]},join=(a,b)=>{const z=[max(a[0],b[0]),min(a[1],b[1])];req(z[0]<=z[1],"empty sound intersection");return z},ab=a=>max(abs(a[0]),abs(a[1])),relu=a=>[max(0n,a[0]),max(0n,a[1])],around=(a,b)=>[a[0]-b,a[1]+b],enc=a=>a.map(String),digits=a=>Number(a)/Number(Q),S=a=>a.toString();
function expI(x){req(rc(x,rzero)>=0&&rc(x,R(20n))<0,"exp scope");const xx=iv(x);let t=One,s=One;for(let n=1n;n<=95n;n++){const a=mul(t,xx);t=[floor(a[0],n),ceil(a[1],n)];s=add(s,t)}const den=sub(One,div(xx,I(97n*Q)));const tail=div(div(mul(t,xx),I(96n*Q)),den);return [s[0],s[1]+tail[1]]}
function readW(bytes){const d=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);return Array.from({length:306},(_,i)=>{const b=d.getBigUint64(i*8,true),s=b>>63n?-1n:1n,e=Number((b>>52n)&2047n),m=b&((1n<<52n)-1n);req(e!==2047,"finite binary64");const v=s*(e===0?m:m+(1n<<52n)),k=e===0?-1074:e-1023-52;return k>=0?R(v<<BigInt(k)):R(v,1n<<BigInt(-k))})}
function recover(W,role){const basis=[];for(const p of Object.values(W)){for(let h=0;h<2;h++){if(p.roles[h]!==role)continue;let x=p.x.map(parse).concat([parse(p.nominal_uv[h])]);for(const z of basis){const t=x[z.p];x=x.map((v,i)=>rs(v,rm(t,z.x[i])))}const k=x.slice(0,4).findIndex(v=>v[0]!==0n);if(k<0){req(x[4][0]===0n,"nominal consistency");continue}const a=x[k];x=x.map(v=>rd(v,a));basis.push({p:k,x});if(basis.length===4){const sol=Array(4).fill(rzero);for(let n=3;n>=0;n--){const z=basis[n];sol[z.p]=rs(z.x[4],rsum(z.x.slice(0,4).map((v,i)=>i===z.p?rzero:rm(v,sol[i]))))}return sol}}}throw Error("nominal rank")}
const pairs=Array.from({length:4},(_,i)=>Array.from({length:4},(_,l)=>[i,l])).flat().filter(([i,l])=>i<l);
const out={operation:op,parent_checkpoint:209,scientific_base:"9949ab85532826c65d468f14d7e1ba084cfea602",knowledge_ids_inherited:104,source_pins:pins,grid_denominator:S(Q),LP:0,model_calls:0,updates:0,candidates:0,observer_reads:0,prior_pair_replays:0,prior_circuit_replays:0,prior_hidden_replays:0,architecture_changed:false,actual_cap_changed:false,results:{}};
for(const seed of ["227","349"]){
 const w=readW(anchorBytes[seed]),W=C8.results[seed].witnesses,prev=C9.results[seed],pr=Array.from({length:4},(_,r)=>recover(W,r));
 // Validate every stored nominal point against reconstructed binary rational routing rows.
 const P={};let nominalChecks=0;for(const [k,p] of Object.entries(W)){const x=p.x.map(parse),uv=p.nominal_uv.map(parse);for(let h=0;h<2;h++){req(rc(dot(pr[p.roles[h]],x),uv[h])===0,"witness projection "+k);nominalChecks++}P[k]={...p,x,uv,floor:parse(p.floor)}}
 // Exact softmax enclosure using outward fixed-grid Taylor bounds.
 const pe=[];for(let r=0;r<4;r++){const rw=w.slice(4*r,4*r+4),mx=rw.reduce(rmax),ee=rw.map(x=>div(One,expI(rs(mx,x)))),den=sum(ee);const a=ee.map(x=>div(x,den));const err=a.reduce((s,x,i)=>s+ab(sub(x,iv(pr[r][i]))),0n);req(err<EPS,"softmax L1 enclosure");pe.push(a)}
 const M0=Array.from({length:32},(_,j)=>w.slice(16+6*j,22+6*j)),b0=w.slice(208,240),c0=Array.from({length:32},(_,j)=>rs(w[272+j],w[240+j]));
 const circuitNames=Object.keys(prev.circuits),terms=[];
 function rawVectors(items){const X=Array.from({length:4},()=>Array.from({length:2},()=>Array(4).fill(rzero)));for(const [k,a] of items){const p=P[k];for(let h=0;h<2;h++)for(let i=0;i<4;i++)X[p.roles[h]][h][i]=rp(X[p.roles[h]][h][i],rm(a,p.x[i]))}return X}
 function prep(X){return X.map(row=>row.map(a=>({coord:a.map(iv),diff:pairs.map(([i,l])=>iv(rs(a[i],a[l])))})))}
 for(const a of circuitNames){const ww=Object.entries(prev.circuits[a]).map(([k,v])=>[k,parse(v)]);req(ww.every(([k,v])=>rc(v,rzero)>0&&P[k].kind==="protected")&&rc(rsum(ww.map(x=>x[1])),rone)===0&&P[a].kind==="target","inherited circuit");const items=[[a,rone],...ww.map(([k,v])=>[k,rn(v)])],X=rawVectors(items);for(let h=0;h<2;h++)req(rc(rsum(X.map((v,r)=>dot(pr[r],v[h]))),rzero)===0,"barycentric exact cancellation");terms.push({name:a,X:prep(X)})}
 // New same-role q3 K1/K2 reference pairs: one nearest opposite-label pair per ordered role pair.
 const refPairs=[];for(let r=0;r<4;r++)for(let h=0;h<4;h++){if(r===h)continue;const a=Object.keys(P).filter(k=>P[k].kind==="reference"&&P[k].q===3&&P[k].roles[0]===r&&P[k].roles[1]===h),pos=a.filter(k=>P[k].label===1),neg=a.filter(k=>P[k].label===0);req(pos.length&&neg.length,"reference role coverage");let best=null;for(const x of pos)for(const y of neg){const d=rsum(P[x].uv.map((v,i)=>{const z=rs(v,P[y].uv[i]);return rm(z,z)}));if(!best||rc(d,best.d)<0||rc(d,best.d)===0&&`${x}/${y}`<`${best.a}/${best.b}`)best={a:x,b:y,d}}refPairs.push(best)}
 const cases={};
 for(const [name,case0] of Object.entries(prev.cases)){
  const ur=parse(case0.U_R),uh=parse(case0.U_H),H=iv(uh)[1],UR=iv(ur)[1],M=M0.map(row=>row.map(x=>around(iv(x),H))),b=b0.map(x=>around(iv(x),H)),c=c0.map(x=>around(iv(x),2n*H));
  const rates=pr.map(row=>{const ell=rs(rs(row.reduce(rmax),R(1n,10n**12n)),rd(ur,R(2n)));return iv(rc(ell,rhalf)>0?rm(rm(R(2n),ur),rm(ell,rs(rone,ell))):rd(ur,R(2n)))[1]});
  const e=expI(rm(R(2n),ur)),pathP=pe.map(row=>row.map(x=>[max(0n,div(x,e)[0]),min(Q,mul(x,e)[1])]));
  const pp=pathP.map(row=>pairs.map(([i,l])=>{const p=mul(row[i],row[l]);return [p[0],min(p[1],Q/4n)]}));
  const Kterms=terms.map(t=>({...t,slope:case0.units.map(u=>{const cl=u.circuits[t.name].full_class;req(["stable_active","stable_inactive","forced_mixed","possible_mixed"].includes(cl),"class");return cl==="stable_active"?One:cl==="stable_inactive"?Z:Free})}));
  const empty=()=>({coord:Array(4).fill(Z),diff:Array(6).fill(Z)});
  function coeffUnit(T,j,r,type,n){
   // Aggregate signed input coefficients within each mixing slot, and independently aggregate slots before slope.
   // Both enclosures apply to the same common c_j and M_j, intersect before readout.
   const slot=Array.from({length:2},(_,h)=>sum(T.map(t=>mul(t.slope[j],t.X[r][h][type][n]))));
   const v1=sum(slot.map((x,h)=>mul(M[j][h],x)));
   const v2=sum(T.map(t=>mul(t.slope[j],sum([0,1].map(h=>mul(M[j][h],t.X[r][h][type][n]))))));
   return mul(c[j],join(v1,v2));
  }
  function coeffs(T){return Array.from({length:32},(_,j)=>Array.from({length:4},(_,r)=>({coord:Array.from({length:4},(_,i)=>coeffUnit(T,j,r,"coord",i)),diff:Array.from({length:6},(_,i)=>coeffUnit(T,j,r,"diff",i))})))}
  function agg(A){return Array.from({length:4},(_,r)=>({coord:Array.from({length:4},(_,i)=>sum(A.map(j=>j[r].coord[i]))),diff:Array.from({length:6},(_,i)=>sum(A.map(j=>j[r].diff[i])))}))}
  function combine(A,B){return A.map((r,i)=>({coord:r.coord.map((x,j)=>add(x,B[i].coord[j])),diff:r.diff.map((x,j)=>add(x,B[i].diff[j]))}))}
  function support(A){
   const rows=A.map((v,r)=>{
    const dif=v.diff.map((d,n)=>{const [i,l]=pairs[n];return join(d,sub(v.coord[i],v.coord[l]))});
    // Anchor effective probability error is independent of the logit-displacement bound.
    const err=ceil(EPS*arrmax(v.coord.map(ab)),Q);
    const spread=arrmax([0n,...dif.flatMap(x=>[x[1],-x[0]])]);
    const tv=ceil(rates[r]*spread,Q);
    const edge=dif.map((x,n)=>mul(x,pp[r][n]));
    let best=null,bestMask=-1;
    for(let mask=0;mask<16;mask++){
     const z=edge.reduce((s,x,n)=>{const [i,l]=pairs[n],d=(((mask>>i)&1)-((mask>>l)&1))*2;return s+mul(x,I(BigInt(d)*UR))[1]},0n);
     if(best===null||z>best){best=z;bestMask=mask}
    }
    req(best>=0n&&tv>=0n,"nonnegative support");
    return {anchor_error:err,tv_upper:tv,covariance_vertex_upper:best,chosen:min(tv,best)+err,maximizing_vertex:bestMask,coord:v.coord,diff:dif,edge};
   });
   return {upper:rows.reduce((a,r)=>a+r.chosen,0n),rows}
  }
  const K=coeffs(Kterms),KA=agg(K),Kshared=support(KA),Kind=K.map(support),Ksep=Kind.reduce((s,x)=>s+x.upper,0n),oldRoute=iv(parse(case0.groups.all.route_upper))[1],J=iv(parse(case0.groups.all.nonlinear_upper))[1],oldGroup=iv(parse(case0.groups.all.best_upper))[1],Kroute=min(oldRoute,min(Ksep,Kshared.upper)),Knew=min(oldGroup,Kroute+J),reqK=BigInt(circuitNames.length)*Q/1000000n;
  req(Kroute<=oldRoute&&Knew<=oldGroup,"monotone group");
  function refTerm(k,sign){const p=P[k],X=prep(rawVectors([[k,R(BigInt(sign))]])),nom=p.uv.map(iv),err=p.roles.map((r)=>ceil(EPS*iv(p.x.map(rabs).reduce(rmax))[1],Q)+ceil(rates[r]*iv(rs(p.x.reduce(rmax),p.x.reduce(rmin)))[1],Q)),actual=nom.map((z,i)=>around(z,err[i]));
   const pre=(u,j)=>add(add(sum([0,1].map(h=>mul(M[j][h],u[h]))),M[j][5]),b[j]);
   const pn=Array.from({length:32},(_,j)=>pre(nom,j)),pa=Array.from({length:32},(_,j)=>pre(actual,j));
   const slope=pn.map((z,j)=>z[0]>=0n&&pa[j][0]>=0n?One:z[1]<=0n&&pa[j][1]<=0n?Z:Free);
   return {X,slope,pn,nom};
  }
  const tests=[];
  for(const r of refPairs){
   const pa=P[r.a],pb=P[r.b];req(pa.label===1&&pb.label===0&&pa.kind==="reference"&&pb.kind==="reference","source pair labels");
   req(rc(parse(pa.anchor_interval[0]),pa.floor)>=0&&rc(rn(parse(pb.anchor_interval[1])),pb.floor)>=0,"anchor retention floor");
   const A=refTerm(r.a,1),B=refTerm(r.b,-1),df=pa.uv.map((x,h)=>iv(rs(x,pb.uv[h])));let nominal=0n;
   for(let j=0;j<32;j++){const d=sum([0,1].map(h=>mul(M[j][h],df[h]))),a=A.pn[j],b=B.pn[j];let z=join(sub(relu(a),relu(b)),[min(0n,d[0]),max(0n,d[1])]);if(a[0]>=0n&&b[0]>=0n)z=join(z,d);nominal+=mul(c[j],z)[1]}
   const Rcoeff=agg(coeffs([A,B])),Rsup=support(Rcoeff),mixed=support(combine(KA,Rcoeff));
   const pairReq=iv(rp(pa.floor,pb.floor))[0],pairUpper=nominal+Rsup.upper;
   const independent=Knew+pairUpper,shared=min(Kroute+Rsup.upper,mixed.upper),mixedUpper=min(independent,nominal+J+shared),threshold=reqK+pairReq;
   req(mixedUpper<=independent,"mixed monotonicity");
   tests.push({a:r.a,b:r.b,roles:pa.roles,nominal_distance_squared:rstr(r.d),required_pair_floor:rstr(rp(pa.floor,pb.floor)),pair_threshold_lower:pairReq,pair_upper:pairUpper,pair_excluded:pairUpper<pairReq,nominal_pair_upper:nominal,pair_route_upper:Rsup.upper,shared_mixed_route_upper:shared,mixed_route_raw_upper:mixed.upper,independent_route_upper:Kroute+Rsup.upper,independent_upper:independent,mixed_upper:mixedUpper,required_mixed_threshold_lower:threshold,mixed_excluded:mixedUpper<=threshold,mixed_joint_only:mixedUpper<=threshold&&pairUpper>=pairReq&&Knew>reqK,route_tightened:shared<Kroute+Rsup.upper,upper_tightened:mixedUpper<independent,reference_route_rows:Rsup.rows,mixed_route_rows:mixed.rows});
  }
  const summary={old_route_upper:digits(oldRoute),same_method_unit_separate_upper:digits(Ksep),shared_routing_raw_upper:digits(Kshared.upper),best_route_upper:digits(Kroute),route_reduction_vs_CP209:digits(oldRoute-Kroute),route_reduction_vs_same_method:digits(Ksep-min(Ksep,Kshared.upper)),nonlinear_upper:digits(J),old_group_upper:digits(oldGroup),new_group_upper:digits(Knew),required:digits(reqK),excluded:Knew<=reqK,reference_pairs:tests.length,pair_exclusions:tests.filter(x=>x.pair_excluded).length,mixed_route_tightened:tests.filter(x=>x.route_tightened).length,mixed_upper_tightened:tests.filter(x=>x.upper_tightened).length,mixed_exclusions:tests.filter(x=>x.mixed_excluded).length,mixed_joint_only:tests.filter(x=>x.mixed_joint_only).length};
  cases[name]={U_R:case0.U_R,U_H:case0.U_H,hidden_rows_inherited:case0.units.length*circuitNames.length,routing_rates:rates,path_probability_intervals:pathP,K3:{old_route_upper:oldRoute,same_method_unit_separate_upper:Ksep,shared_routing_raw_upper:Kshared.upper,best_route_upper:Kroute,nonlinear_upper:J,old_group_upper:oldGroup,new_group_upper:Knew,required:reqK,excluded:Knew<=reqK,row_support:Kshared.rows,unit_separate_upper:Kind.map(x=>x.upper)},reference_mixed_tests:tests,summary};
 }
 out.results[seed]={nominal_probability_rows:pr.map(a=>a.map(rstr)),nominal_projection_checks:nominalChecks,anchor_probability_intervals:pe,circuit_count:circuitNames.length,cases};
}
out.status="SHARED_ROUTING_HEAD_NECESSARY_SUPPORT_COMPLETE_SCOPED";
out.limits="Inherited CP209 full activation class and favorable Jensen bound, not rerun. Exact rational source projection and outward 1e-24 grid interval algebra; row displacement common across all hidden units and all terms, not a solved parameter candidate. Coefficient intervals relax correlations; probability path and readout/head boxes remain outer enclosures. 12 new q3 same-role reference pairs per rectangle selected by nominal nearest opposite labels; no full-domain K1/K2 retention or all combinations. No actual architecture or cap change.";
return out}
if (typeof module !== 'undefined') module.exports={analyze,sha256,decode64};
