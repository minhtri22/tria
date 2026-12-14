"""Independent exact rational coupled-gradient certificate for strongest same-role pairs."""
from pathlib import Path
import json,hashlib
from fractions import Fraction as F
src=Path('TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='80eb2919c3590c56516de4a7d1985b0a920f26c7cff41e246e69866d6e69bfc2'
exec(compile(raw.decode().split("t=json.loads(pin(P/'preflight_terminal.json'",1)[0],str(src),'exec'))
O=Path('diagnostics/TRIA_K3_ACS_SHARED_HEAD_COUPLED_MARGIN_NECESSARY_CONDITION_ADJUDICATION_V01')
audit=json.loads(pin(O/'terminal.json','d6b1573f657f1f19e3c3e0974bbbd16bb7464b8707d7182cacc512e6a14b5604'))
t=json.loads(pin(Q/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
r=json.loads(pin(P/'preflight_terminal.json','2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'))
def mem(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
def I(x):return (x,x)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[1],-a[0])
def diff(a,b):return add(a,neg(b))
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v),max(v)
def sm(xs):
 s=I(F(0))
 for x in xs:s=add(s,x)
 return s
def ab(a):return max(abs(a[0]),abs(a[1]))
def relu(a):return max(0,a[0]),max(0,a[1])
def masks(a):return [x for x in (0,1) if (x==0 and a[0]<=0) or (x==1 and a[1]>=0)]
def mixmask(a,b,va,vb,d):
 vals=[I(F(0)) if (i,j)==(0,0) else va if (i,j)==(1,0) else neg(vb) if (i,j)==(0,1) else d for i in masks(a) for j in masks(b)]
 return min(x[0] for x in vals),max(x[1] for x in vals)
def around(x,u):return x-u,x+u
def decup(x):return str(F(-((-x*10**12)//1),10**12))
R=dict(operation=audit['operation'],parent=201,LP=0,updates=0,model_calls=0,observer_reads=0,results={})
for seed,target in [('227',[3,2,0,3,2]),('349',[3,3,0,2,3])]:
 top=audit['results'][seed]['top'][0];req(top['key'][1:3]==target[1:3],'same role')
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')))
 k=next(v for v in roster if v['main_row']==top['row']);req(k['boundary'] and k['key']==top['key'] and label(k['key'])==0 and label(target)==1,'obligation')
 x=tuple(map(F,top['x']));y=tuple(map(F,top['y']));lo,hi=box(target,top['target_component']);req(all(v in (a,b) for v,a,b in zip(x,lo,hi)),'target corner')
 lo,hi=box(k['key'],k['component']);req(all(a<=v<=b for a,v,b in zip(lo,y,hi)),'protected box')
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);eps=F(1,10**12)
 req(all(sum(max(abs(f(x)-a),abs(f(x)-b)) for x,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'anchor enclosure')
 p0=[[around(x,eps) for x in row] for row in pr]
 U,L=map(lambda v:F(*map(int,v)),t['qualification'][seed]['exact_caps']);p1=[[ (max(0,x-eps-U/2),min(1,x+eps+U/2)) for x in row] for row in pr]
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 M=[[around(v,U) for v in row] for row in M0];b=[around(v,U) for v in b0];c=[around(v,2*U) for v in c0]
 roles=target[1:3];P0=[pr[j] for j in roles];poly=[tuple(map(F,v)) for v in k['polygon']]
 def anchor_eff(u):
  feat=(*u,F(0),F(0),F(0),F(1));a=[dot(m,feat)+b for m,b in zip(M0,b0)]
  req(all(v>=0 if bit=='1' else v<=0 for v,bit in zip(a,k['activation'])),'activation')
  return d0+dot(c0,[max(0,v) for v in a])
 uy=proj(P0,y);req(anchor_eff(uy)==0 and all(cross(sub(poly[(j+1)%len(poly)],v),sub(uy,v))>=0 for j,v in enumerate(poly)),'zero face witness')
 positive=min(poly,key=anchor_eff);req(anchor_eff(positive)<0,'positive margin vertex')
 yplus=fiber(P0,lo,hi,positive);yi=tuple((1023*a+b)/1024 for a,b in zip(y,yplus));req(anchor_eff(proj(P0,yi))<0,'interior positive')
 def cert(y):
  def route(x,p):return [sm(mul(I(v),a) for v,a in zip(x,p[j])) for j in roles]
  def feat(u):return u+[I(F(0))]*3+[I(F(1))]
  def pre(ff,M,b):return [add(sm(mul(v,a) for v,a in zip(ff,row)),bb) for row,bb in zip(M,b)]
  ua,ub=route(x,p1),route(y,p1);dx=[a-b for a,b in zip(x,y)];du=route(dx,p1)
  fa,fb=feat(ua),feat(ub);df=du+[I(F(0))]*4
  aa,bb=pre(fa,M,b),pre(fb,M,b)
  da=[sm(mul(v,a) for v,a in zip(df,row)) for row in M]
  dh=[]
  for a,bj,d in zip(aa,bb,da):
   h=diff(relu(a),relu(bj));h=(max(h[0],min(0,d[0])),min(h[1],max(0,d[1])))
   if masks(a)==masks(bj)==[1]:h=d
   req(h[0]<=h[1],'hidden difference');dh.append(h)
  g=[F(0)]*306
  for j in range(32):
   for h in range(6):g[16+6*j+h]=ab(mul(c[j],mixmask(aa[j],bb[j],fa[h],fb[h],df[h])))
   g[208+j]=ab(mul(c[j],mixmask(aa[j],bb[j],I(F(1)),I(F(1)),I(F(0)))))
   g[240+j]=g[272+j]=ab(dh[j])
  for slot,role in enumerate(roles):
   for h in range(4):
    ja=mul(p1[role][h],diff(I(x[h]),ua[slot]));jb=mul(p1[role][h],diff(I(y[h]),ub[slot]));jd=mul(p1[role][h],diff(I(dx[h]),du[slot]))
    g[4*role+h]=ab(sm(mul(mul(c[j],M[j][slot]),mixmask(aa[j],bb[j],ja,jb,jd)) for j in range(32)))
  order=sorted(g,reverse=True);count=min(len(order),L//U)
  budget=U*sum(order[:count])+(L-count*U)*order[count] if count<len(order) else U*sum(order)
  af,bf=feat(route(x,p0)),feat(route(y,p0));A=pre(af,[[I(v) for v in m] for m in M0],[I(v) for v in b0]);B=pre(bf,[[I(v) for v in m] for m in M0],[I(v) for v in b0])
  ag=add(I(d0),sm(mul(I(v),relu(a)) for v,a in zip(c0,A)));bg=add(I(d0),sm(mul(I(v),relu(a)) for v,a in zip(c0,B)))
  anch=diff(ag,bg);upper=anch[1]+budget;direct=sm(mul(v,h) for v,h in zip(c,dh))[1]
  req(upper<0,'negative necessary upper')
  return dict(anchor_target_logit_interval=list(map(str,ag)),anchor_protected_logit_interval=list(map(str,bg)),anchor_protected_margin_lower=float(-bg[1]),anchor_difference_upper=float(anch[1]),gradient_change_upper=float(budget),direct_upper=float(direct),coupled_upper_exact=str(upper),coupled_upper_outward_1e12=decup(upper),necessary_shortfall_lower=float(F(1,10**6)-upper),gradient_abs_upper_exact=list(map(str,g)),cap_U=str(U),cap_L=str(L),output_bias_gradient_zero=g[304]==g[305]==0)
 a=cert(y);b=cert(yi);req(b['anchor_protected_margin_lower']>0,'strictly correct real anchor')
 req(abs(float(F(a['coupled_upper_exact']))-top['coupled_difference_upper'])<1e-8,'independent interval parity')
 R['results'][seed]=dict(target=target,row=k['main_row'],target_x=list(map(str,x)),boundary_y=list(map(str,y)),positive_y=list(map(str,yi)),positive_vertex_y=list(map(str,yplus)),boundary=a,strictly_correct=b)
 print(seed,json.dumps({q:{k:v for k,v in z.items() if k in ('anchor_protected_margin_lower','anchor_difference_upper','gradient_change_upper','direct_upper','coupled_upper_outward_1e12','necessary_shortfall_lower')} for q,z in [('boundary',a),('strictly_correct',b)]},sort_keys=True),flush=True)
R['status']='EXACT_RATIONAL_NECESSARY_CONTRADICTION_BOTH_SEEDS'
raw=(json.dumps(R,indent=2,sort_keys=True)+'\n').encode()
with (O/'exact_certificate.json').open('xb') as f:f.write(raw)
print('CERTIFICATE_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
