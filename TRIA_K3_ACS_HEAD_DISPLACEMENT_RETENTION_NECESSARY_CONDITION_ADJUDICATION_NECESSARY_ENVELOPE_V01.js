// CP216 analytic necessary displacement and activation-region escape.
function decode64(s){const chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",o=[];let n=0,b=0;for(const ch of s){if(ch==="=")break;const x=chars.indexOf(ch);if(x<0)continue;n=(n<<6)|x;b+=6;if(b>=8){b-=8;o.push((n>>>b)&255)}}return Uint8Array.from(o)}
function sha256(input){const bytes=typeof input==="string"?Uint8Array.from(input,c=>c.charCodeAt(0)):input;const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2],h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const n=Math.ceil((bytes.length+9)/64)*64,p=new Uint8Array(n);p.set(bytes);p[bytes.length]=128;const dv=new DataView(p.buffer);dv.setUint32(n-8,Math.floor(bytes.length/0x20000000));dv.setUint32(n-4,bytes.length*8);const rr=(x,s)=>(x>>>s)|(x<<(32-s));const w=new Uint32Array(64);for(let i=0;i<n;i+=64){for(let j=0;j<16;j++)w[j]=dv.getUint32(i+4*j);for(let j=16;j<64;j++){let x=w[j-15],y=w[j-2];w[j]=(w[j-16]+(rr(x,7)^rr(x,18)^(x>>>3))+w[j-7]+(rr(y,17)^rr(y,19)^(y>>>10)))>>>0}let [a,b,c,d,e,f,g,z]=h;for(let j=0;j<64;j++){const t1=(z+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[j]+w[j])>>>0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))>>>0;z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0}for(const [j,v] of [a,b,c,d,e,f,g,z].entries())h[j]=(h[j]+v)>>>0}return h.map(x=>x.toString(16).padStart(8,"0")).join("")}






function analyze(raw,anchors){
const Q=10n**24n,D=Q/1000000n,req=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b,abs=a=>a<0n?-a:a,lo=a=>a.reduce(min),hi=a=>a.reduce(max),fl=(a,b)=>{req(b>0n,"den");return a>=0n?a/b:-((-a+b-1n)/b)},ce=(a,b)=>-fl(-a,b),iv=x=>{let[a,b="1"]=String(x).split("/");a=BigInt(a);b=BigInt(b);return[fl(a*Q,b),ce(a*Q,b)]},I=x=>[x,x],Z=I(0n),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]],sum=a=>a.reduce(add,Z),mul=(a,b)=>{const v=a.flatMap(x=>b.map(y=>x*y));return[fl(lo(v),Q),ce(hi(v),Q)]},ab=a=>hi(a.map(abs)),enc=a=>a.map(BigInt),mid=x=>fl(x[0]+x[1],2n),num=x=>Number(x)/Number(Q),U=(a,b)=>ce(a*b,Q),cross=(a,b)=>sub(mul(a[0],b[1]),mul(a[1],b[0]));
const pins={cp206:"ed71aecdabc9b1e09584c5d4e4145c17206714f116dbf933be1f48f4ddac0763",cp207:"29abc659073e84797db44dee909b4fa3034750551968cd974a291942d4305cdc",cp208:"259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe",cp210:"648b10e98cc1281b02b1ad48985b8e930f96718ef706198903ce1aa71fbcb2c3",cp214:"3a67777aa323452d942eaa9e50b6fefd8070a4214d039e7b2e6c386165c3cc61",cp215:"8c9da602b4d641c0a010abddb4142a55675c6c57c14828affc3f5b5bf53a57b2","227":"806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1","349":"6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804"};
for(const [k,v] of [...Object.entries(raw),...Object.entries(anchors)])req(sha256(v)===pins[k],"pin "+k);
const C=Object.fromEntries(Object.entries(raw).map(([k,v])=>[k,JSON.parse(v)])),envelope=[];
function addCert(seed,caseName,cp,ur,uh,upper,required,kind){req(upper<=required,"certificate "+seed+caseName);envelope.push({seed,case:caseName,cp,U_R:ur,U_H:uh,upper,required,kind})}
for(const [seed,k] of [["227","fixed"],["349","original"]]){const c=C.cp206.results[seed].cases[k];req(c.K3.excluded,"206");addCert(seed,k,206,c.U_R,c.U_H,iv(c.K3.combined_upper)[1],D,"strict absolute pair")}
{const c=C.cp207.results["349"].cases.fixed,p=c.pairs.K8;req(c.summary.pair_excluded.includes("K8")&&p.strict,"207");addCert("349","fixed",207,c.U_R,c.U_H,iv(p.upper)[1],iv(p.required)[0],"strict absolute pair")}
{const c=C.cp214,p=c.pairs[0];req(p.excluded,"214");addCert("227","CP204",214,c.U_R,c.U_H,BigInt(p.best),BigInt(p.threshold),"strict anchor-relative pair")}
for(const seed of ["227","349"]){const c=C.cp215.results[seed],p=c.pairs[0];req(c.excluded&&p.excluded,"215");addCert(seed,c.name,215,c.U_R,c.U_H,BigInt(p.best_absolute_upper),D,"strict absolute pair")}
envelope.sort((a,b)=>a.seed.localeCompare(b.seed)||num(iv(a.U_R)[0])-num(iv(b.U_R)[0]));req(envelope.length===6,"six certificates");
function weights(bytes){const d=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);req(bytes.length===2448,"anchor");return Array.from({length:306},(_,i)=>{const b=d.getBigUint64(8*i,true),s=b>>63n?-1n:1n,e=Number((b>>52n)&2047n),m=b&((1n<<52n)-1n),v=s*(e===0?m:m+(1n<<52n)),k=e===0?-1074:e-1075;req(e!==2047,"finite");return k>=0?I((v<<BigInt(k))*Q):[fl(v*Q,1n<<BigInt(-k)),ce(v*Q,1n<<BigInt(-k))]})}
const results={};
for(const seed of ["227","349"]){
const w=weights(anchors[seed]),W=C.cp208.results[seed].witnesses,P0=C.cp210.results[seed].anchor_probability_intervals.map(r=>r.map(enc)),M=Array.from({length:32},(_,j)=>w.slice(16+6*j,22+6*j)),b=w.slice(208,240),c=Array.from({length:32},(_,j)=>sub(w[272+j],w[240+j])),P={};
const span=x=>hi(x.map(v=>v[1]))-lo(x.map(v=>v[0])),rate=x=>ce(span(x),2n);
for(const [k,p] of Object.entries(W)){if(p.kind!=="protected"&&k!=="T0_00")continue;const x=p.x.map(iv),f=p.roles.map(r=>sum(x.map((v,i)=>mul(v,P0[r][i])))),z=Array.from({length:32},(_,j)=>add(add(sum(f.map((v,i)=>mul(M[j][i],v))),M[j][5]),b[j])),mask=z.map(x=>x[0]>0n?"1":x[1]<0n?"0":"?").join("");req(p.kind!=="protected"||p.strict&&iv(p.anchor_interval[1])[1]<0n,"protected");P[k]={key:k,kind:p.kind,roles:p.roles,x,f,z,mask,margin:[iv(p.anchor_interval[0])[0],iv(p.anchor_interval[1])[1]]}}
const A=P.T0_00,roster=Object.values(P).filter(p=>p.kind==="protected"),same=roster.filter(p=>p.mask===A.mask);req(!A.mask.includes("?")&&roster.every(p=>!p.mask.includes("?")),"sign certification");
const lip=(a,b,i)=>a.roles[i]===b.roles[i]?rate(a.x.map((x,k)=>sub(x,b.x[k]))):rate(a.x)+rate(b.x);
const df=(a,b)=>a.f.map((x,i)=>sub(x,b.f[i]));
const active=A.mask.split("").map((x,j)=>x==="1"?j:-1).filter(j=>j>=0);
const v0=[0,1].map(i=>sum(active.map(j=>mul(c[j],M[j][i])))),alpha=[0,1].map(i=>active.reduce((s,j)=>s+ab(c[j])+2n*ab(M[j][i]),0n)),beta=2n*BigInt(active.length)*Q;
const pairData=C.cp215.results[seed].pairs.map(p=>{const B=P[p.b];req(B.mask===A.mask,"common anchor mask");const d0=df(A,B),L=[0,1].map(i=>lip(A,B,i)),deficit=D-sub(A.margin,B.margin)[1];
const hinge=(p,j)=>({j,sign:p.mask[j],distance:p.mask[j]==="1"?p.z[j][0]:-p.z[j][1],head:ab(p.f[0])+ab(p.f[1])+2n*Q,route:U(rate(p.x),ab(M[j][0])+ab(M[j][1])),interaction:2n*rate(p.x),readout:c[j]});
return {a:A.key,b:B.key,d0,L,v0,alpha,beta,deficit,hingesA:Array.from({length:32},(_,j)=>hinge(A,j)),hingesB:Array.from({length:32},(_,j)=>hinge(B,j))}});
// Exact fixed-grid upper evaluation of the analytic functions, not a new rectangle solver.
function aff(p,r,h){return [0,1].reduce((s,i)=>{const t=U(r,p.L[i]),dv=U(h,p.alpha[i])+U(U(h,h),p.beta);return s+U(ab(p.v0[i]),t)+U(dv,ab(p.d0[i])+t)},0n)}
function esc(t,r,h){return max(0n,U(h,t.head)+U(r,t.route)+U(U(r,h),t.interaction)-t.distance)}
function sw(p,r,h){return p.hingesA.reduce((s,a,j)=>{const b=p.hingesB[j],ea=esc(a,r,h),eb=esc(b,r,h);return s+max(U(max(0n,a.readout[1]+2n*h),ea),U(max(0n,-a.readout[0]+2n*h),eb))},0n)}
// A continuous necessary boundary F_aff(r,h)>deficit in the no-switch branch;
// at fixed routing compute the unique positive root by integer monotone bisection of the scalar polynomial (not radius-box testing).
for(const p of pairData){let l=0n,u=Q;req(aff(p,0n,l)<=p.deficit&&aff(p,0n,u)>p.deficit,"root bracket");while(u-l>1n){const m=(l+u)/2n;if(aff(p,0n,m)<=p.deficit)l=m;else u=m}p.affine_fixed_routing_root_bracket=[l,u];p.affine_coefficients_fixed=[sum([0,1].map(i=>I(U(p.alpha[i],ab(p.d0[i])))))[1],sum([0,1].map(i=>I(U(p.beta,ab(p.d0[i])))))[1]];
// Illustrative analytic hinge threshold at r=0, no evaluation of excluded rectangles.
p.first_possible_escape_head_lower=lo([...p.hingesA,...p.hingesB].map(t=>fl(t.distance*Q,t.head)));
p.affine_root_switch_upper=sw(p,0n,l);
}
// Convex geometry: float used only to select a small candidate witness, exact intervals certify final result.
const xy=p=>p.f.map(x=>num(mid(x))),crossF=(a,b,c)=>{a=xy(a);b=xy(b);c=xy(c);return(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])};
function hull(p){p=[...p].sort((a,b)=>xy(a)[0]-xy(b)[0]||xy(a)[1]-xy(b)[1]||a.key.localeCompare(b.key));let l=[],u=[];for(const x of p){while(l.length>1&&crossF(l.at(-2),l.at(-1),x)<=0)l.pop();l.push(x)}for(const x of [...p].reverse()){while(u.length>1&&crossF(u.at(-2),u.at(-1),x)<=0)u.pop();u.push(x)}return [...l.slice(0,-1),...u.slice(0,-1)]}
const h=hull(same);let geometry;
if(seed==="227"){
let best=null;for(let i=0;i<h.length;i++){const x=h[i],y=h[(i+1)%h.length],d=df(y,x),n=[mid(d[1]),-mid(d[0])],proj=p=>sum(p.f.map((v,k)=>mul(I(n[k]),v))),t=proj(A),support=same.map(p=>({key:p.key,value:proj(p)})),mx=hi(support.map(p=>p.value[1])),gap=t[0]-mx;if(gap>0n&&(!best||gap>best.gap))best={edge:[x.key,y.key],normal:n,target:t,support,max:mx,gap}}
req(best,"separator");geometry={type:"SAME_ANCHOR_MASK_AFFINE_SEPARATION_NOT_OBSTRUCTED_AT_FIXED_ROUTING",...best,meaning:"A separating linear functional exists in 2D for this finite same-mask protected subset. Does not construct a B306 head preserving masks or other obligations."}
}else{
function edge(a,b,t){const u=df(b,a),v=df(t,a),d=cross(u,v),Lu=[0,1].map(i=>lip(b,a,i)),Lv=[0,1].map(i=>lip(t,a,i)),lin=U(ab(u[0]),Lv[1])+U(ab(v[1]),Lu[0])+U(ab(u[1]),Lv[0])+U(ab(v[0]),Lu[1]),quad=U(Lu[0],Lv[1])+U(Lu[1],Lv[0]);return {a:a.key,b:b.key,t:t.key,u,v,Lu,Lv,orientation:d,lin,quad}}
function root(e){if(e.orientation[0]<=0n)return 0n;let l=0n,u=Q;const ok=x=>U(e.lin,x)+U(e.quad,U(x,x))<e.orientation[0];if(ok(u))return u;while(u-l>1n){let m=(l+u)/2n;if(ok(m))l=m;else u=m}return l}
let best=null;for(let i=0;i<h.length;i++)for(let j=i+1;j<h.length;j++)for(let k=j+1;k<h.length;k++){const tri=[h[i],h[j],h[k]],e=tri.map((p,i)=>edge(p,tri[(i+1)%3],A));if(e.every(x=>x.orientation[0]>0n)){const r=lo(e.map(root));if(!best||r>best.r)best={triangle:tri.map(p=>p.key),edges:e,r}}}
req(best&&best.r>0n,"triangle containment");geometry={type:"SAME_ANCHOR_MASK_CONVEX_HULL_OBSTRUCTION",...best,certified_routing_radius:best.r,edge_lower_at_radius:best.edges.map(e=>e.orientation[0]-U(e.lin,best.r)-U(e.quad,U(best.r,best.r))),meaning:"For all actual routing states in the certified radius, target is strictly inside the protected triangle. If all four endpoints preserve their common anchor mask, their logits are affine in shared features, impossible to acquire target and preserve negative vertices, irrespective of head radius. At least one endpoint must change activation membership; no sufficiency claim."}
}
results[seed]={target:A.key,mask:A.mask,active,protected_count:roster.length,same_mask_count:same.length,point_records:Object.fromEntries(Object.entries(P).map(([k,p])=>[k,{kind:p.kind,roles:p.roles,f:p.f,z:p.z,mask:p.mask,margin:p.margin}])),pairData,geometry,hull_selection:h.map(p=>p.key)};
}
return {operation:"TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION",parent_checkpoint:215,inherited_ids:116,scientific_base:"33037ef5350dc36c71fc6cd5ab167105ebe6b7df",pins,grid:String(Q),envelope,results,LP:0,model_calls:0,updates:0,candidates:0,prior_scientific_replays:0,actual_cap_changed:false,architecture_changed:false,limits:"No rectangle rerun. Continuous inequalities are necessary outer bounds, not exact feasibility frontier. Fixed routing scalar polynomial roots are arithmetic only. Anchor affine sign analysis of finite protected roster, no logits evaluated. Float hull only selects certificate, exact outward intervals verify final separation/triangle. Switching necessity conditional on S349 routing bound, not sufficient or global; S227 separation only finite same-mask geometry."}
}
if(typeof module!=='undefined')module.exports={analyze,sha256,decode64};
