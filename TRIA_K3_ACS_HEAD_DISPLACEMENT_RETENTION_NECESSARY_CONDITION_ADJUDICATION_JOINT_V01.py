"""CP207 joint shared-head necessary support, CP206 unresolved rectangles only."""
from pathlib import Path
import hashlib,json,time
from fractions import Fraction as F
p=Path('TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_V02.py')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='0b001105530482933e178bc144770402aece47f91cf0383d1062f6aae6f84907'
exec(compile(raw.decode().split("for seed in ('227','349'):",1)[0],str(p),'exec'))
op='TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION'
C6=json.loads(pin(Path('diagnostics')/(op+'_V01')/'terminal.json','ed71aecdabc9b1e09584c5d4e4145c17206714f116dbf933be1f48f4ddac0763'))
req(C6['parent']==205,'parent evidence')
S=10**12
def outward(a):return F((a[0]*S)//1,S),F(-((-a[1]*S)//1),S)
def join(a,b):
 z=max(a[0],b[0]),min(a[1],b[1]);req(z[0]<=z[1],'intersection of sound bounds');return z
def arsum(xs):return tuple(sum(v[k] for v in xs) for k in range(7)) if xs else (F(0),)*7
def scal(v,w):return tuple(x*w for x in v)
def recint(a):return [str(a[0]),str(a[1])]
out=dict(operation=op,parent=206,knowledge_ids_inherited=98,LP=0,model_calls=0,observer_reads=0,updates=0,candidates=0,architecture_changed=False,actual_cap_changed=False,results={})
for seed in ('227','349'):
 start=time.monotonic();old=C2['results'][seed];target=old['target'];roles=target[1:3]
 A=tuple(map(F,old['target_x']));B=tuple(map(F,old['positive_y']))
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')));by={k['main_row']:k for k in roster}
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'softmax L1 pin')
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 def nominal(x,q,rr):return [dot(pr[role],x) for role in rr]+[F(int(q==h)) for h in range(4)]
 def anch(x,q,rr):
  u=[sm(mul(I(v),around(z,eps)) for v,z in zip(x,pr[role])) for role in rr]+[I(F(int(q==h))) for h in range(4)]
  return add(I(d0),sm(mul(I(c),relu(add(sm(mul(I(m),v) for m,v in zip(row,u)),I(b)))) for row,b,c in zip(M0,b0,c0)))
 req(anch(A,3,roles)==tuple(map(F,old['strictly_correct']['anchor_target_logit_interval'])) and anch(B,3,roles)==tuple(map(F,old['strictly_correct']['anchor_protected_logit_interval'])) and anch(B,3,roles)[1]<0,'CP202 parity')
 lock=json.loads(mem(Q,t,seed+'_target_lock.json'));req(lock['target_key']==target and label(target)==1,'target lock')
 lo,hi=box(target,0);req(all(x in (a,b) for x,a,b in zip(A,lo,hi)),'target corner')
 points={'A':(A,3,roles),'B':(B,3,roles)};source={'A':dict(kind='locked_target',key=target,x=list(map(str,A))), 'B':dict(kind='strict_CP202',row=old['row'],x=list(map(str,B)),anchor_upper=str(anch(B,3,roles)[1]))}
 pairs={'K0':('A','B',delta,True)}
 # Reuse the frozen CP202 top witness order; one extra within initial region and first per distinct region.
 selected=[];seen={old['row']};extra_same=False
 for n,row in enumerate(audit['results'][seed]['top'][1:],1):
  if row['row']==old['row']:
   if extra_same:continue
   extra_same=True
  elif row['row'] in seen:continue
  seen.add(row['row']);selected.append((n,row))
 for n,row in selected:
  k=by[row['row']];key=k['key'];rr=key[1:3];req(k['boundary'] and key==row['key'] and label(key)==0 and key[0]==3,'source roster')
  yy=tuple(map(F,row['y']));lo,hi=box(key,k['component']);req(all(a<=z<=b for a,z,b in zip(lo,yy,hi)),'boundary source box')
  pp2=[pr[role] for role in rr];poly=[tuple(map(F,z)) for z in k['polygon']]
  def effective(u):
   ff=list(u)+[F(0)]*3+[F(1)];aa=[dot(m,ff)+b for m,b in zip(M0,b0)]
   req(all(v>=0 if bit=='1' else v<=0 for v,bit in zip(aa,k['activation'])),'region activation')
   return d0+dot(c0,[max(0,v) for v in aa])
  uy=proj(pp2,yy);req(effective(uy)==0 and all(cross(sub(poly[(j+1)%len(poly)],v),sub(uy,v))>=0 for j,v in enumerate(poly)),'boundary face')
  pv=min(poly,key=effective);req(effective(pv)<0,'strict region vertex')
  z=fiber(pp2,lo,hi,pv);x=tuple((1023*a+b)/1024 for a,b in zip(yy,z))
  ai=anch(x,3,rr);req(ai[1]<0 and all(a<=v<=b for a,v,b in zip(lo,x,hi)),'strict actual source membership')
  name='B'+str(n);points[name]=(x,3,rr);source[name]=dict(kind='strict_CP202_top',top_index=n,row=k['main_row'],key=key,x=list(map(str,x)),anchor_upper=str(ai[1]))
  pairs['K'+str(n)]=('A',name,delta,True)
 kkeys=list(pairs)
 cases={}
 for case in ('original','CP204') if seed=='227' else ('fixed','CP204'):
  oldcase=C6['results'][seed]['cases'][case];req(not oldcase['K3']['excluded'],'unresolved only')
  ur,uh=map(F,(oldcase['U_R'],oldcase['U_H']));req(ur<=F(C4['results'][seed]['radius']),'routing subset')
  rates=[]
  for row in pr:
   ell=max(row)-eps-ur/2;rates.append(2*ur*ell*(1-ell) if ell>F(1,2) else ur/2)
  def uerr(x,role):return eps*max(map(abs,x))+rates[role]*(max(x)-min(x))
  def feat(x,q,rr):return [clip(around(dot(pr[role],x),uerr(x,role)),min(x),max(x)) for role in rr]+[I(F(int(q==h))) for h in range(4)]
  M=[[around(v,uh) for v in row] for row in M0];c=[around(v,2*uh) for v in c0]
  # Choose one source reference per q and label using only already sealed CP206 pair slack.
  chosen=[]
  for q in range(4):
   for yy in (0,1):
    v=min((v for v in oldcase['K12_pairs'] if v['q']==q and v['label']==yy),key=lambda v:(F(v['upper'])-F(v['required']),v['row']))
    chosen.append(v)
  localpts=dict(points);localpairs=dict(pairs);localmeta={}
  for v in chosen:
   n,x,q,i,j,bits,yy=refs[v['row']];req([i,j]==roles and q==v['q'] and yy==v['label'],'CP206 row identity')
   ai=anch(x,q,roles);req((ai[0] if yy else -ai[1])>=guard,'reference floor')
   name='R'+str(n);localpts[name]=(x,q,roles);localmeta[name]=dict(row=n,q=q,label=yy,anchor_interval=recint(ai),inherited_upper=v['upper'])
   localpairs[name]=(name,'B',guard,True) if yy else ('A',name,guard+delta,False)
  # z_j = center + sum_j generator*d_j + residual, |d_j|<=U_H.
  # Routing feature error includes the interaction with perturbed M, but does not break common nominal affine coefficients.
  forms={}
  for name,(x,q,rr) in localpts.items():
   ff=nominal(x,q,rr);fi=feat(x,q,rr);arr=[]
   for j,(m,bb) in enumerate(zip(M0,b0)):
    center=dot(m,ff)+bb;g=tuple(ff+[F(1)])
    e=sum((abs(m[h])+uh)*uerr(x,role) for h,role in enumerate(rr))
    z=add(sm(mul(v,a) for v,a in zip(fi,M[j])),around(bb,uh))
    z=join(z,around(center,uh*sum(map(abs,g))+e))
    arr.append((center,g,e,z))
   forms[name]=arr
  def direct_pair(a,b,j):
   x,q,rr=localpts[a];y,qq,ss=localpts[b]
   f1=feat(x,q,rr);f2=feat(y,qq,ss);dx=tuple(v-z for v,z in zip(x,y))
   df=[around(dot(pr[role],dx),uerr(dx,role)) if role==ss[h] else diff(f1[h],f2[h]) for h,role in enumerate(rr)]+[I(F(int(q==h)-int(qq==h))) for h in range(4)]
   u,v=forms[a][j][3],forms[b][j][3];d=sm(mul(z,h) for z,h in zip(df,M[j]))
   h=join(diff(relu(u),relu(v)),(min(0,d[0]),max(0,d[1])))
   if masks(u)==masks(v)==[1]:h=join(h,d)
   return h
  def polygon_pair(a,b,j):
   ca,ga,ea,za=forms[a][j];cb,gb,eb,zb=forms[b][j]
   gs=[(uh*u,uh*v) for u,v in zip(ga,gb)]+[(ea,F(0)),(F(0),eb)]
   poly=[(ca,cb)]
   for u,v in gs:
    if u or v:poly=list(hull([(x+sg*u,y+sg*v) for x,y in poly for sg in (-1,1)]))
   vv=vertices_with_axes(poly);hh=[max(0,u)-max(0,v) for u,v in vv]
   return min(hh),max(hh)
  # Pair bounds retain both shared M,b (2D zonotope) and shared routing difference. No old experiment rerun.
  H={};pairupper={}
  for key,(a,b,threshold,strict) in localpairs.items():
   H[key]=[outward(join(direct_pair(a,b,j),polygon_pair(a,b,j))) for j in range(32)]
   u=sum(mul(cc,h)[1] for cc,h in zip(c,H[key]))
   if key=='K0':u=min(u,F(oldcase['K3']['combined_upper']))
   elif key in localmeta:u=min(u,F(localmeta[key]['inherited_upper']))
   pairupper[key]=u
  # Affine ReLU remainder exactly bounded by extrema at l,0,h.
  # Three deterministic slope choices; stable units exact. The common seven coefficients
  # are summed BEFORE taking the parameter box support. No LP, no parameter candidate.
  aff={}
  for name,arr in forms.items():
   aout=[]
   for center,g,e,(lo,hi) in arr:
    choices=[]
    for sign in (1,-1):
     policies=[]
     for policy in range(3):
      if lo>=0:alpha=F(1)
      elif hi<=0:alpha=F(0)
      elif policy==0:alpha=F(1) if center>=0 else F(0)
      elif policy==1:alpha=hi/(hi-lo)
      else:alpha=F(1,2)
      rr=[max(0,z)-alpha*z for z in (lo,hi)]+([F(0)] if lo<0<hi else [])
      # signed ReLU <= signed alpha*z + maximum signed residual.
      k=sign*alpha
      const=k*center+abs(k)*e+max(sign*z for z in rr)
      policies.append((const,scal(g,k)))
     choices.append(policies)
    aout.append(choices)
   aff[name]=aout
  # Only nonnegative combinations of necessary pair inequalities. All tests deterministic.
  combos=[]
  def addcombo(items,kind):
   d={}
   for key,v in items:d[key]=d.get(key,F(0))+v
   req(len(d)>=2 and all(v>0 for v in d.values()),'positive weights')
   z=tuple(sorted(d.items()))
   if not any(x[0]==z for x in combos):combos.append((z,kind))
  for key in kkeys[1:]:
   for v in (F(1,4),F(1),F(4)):addcombo([('K0',F(1)),(key,v)],'K3_joint')
  addcombo([(k,F(1,len(kkeys))) for k in kkeys],'K3_all')
  rkeys=list(localmeta)
  for q in range(4):
   negkey=next(k for k in rkeys if localmeta[k]['q']==q and not localmeta[k]['label'])
   poskey=next(k for k in rkeys if localmeta[k]['q']==q and localmeta[k]['label'])
   for v in (F(1,64),F(1,16),F(1,4),F(1)):
    addcombo([('K0',F(1)),(negkey,v),(poskey,v)],'K3_K12_three')
    addcombo([(k,F(1,len(kkeys))) for k in kkeys]+[(negkey,v),(poskey,v)],'K3_all_K12')
  for v in (F(1,64),F(1,16),F(1,4)):
   addcombo([(k,F(1,len(kkeys))) for k in kkeys]+[(k,v/len(rkeys)) for k in rkeys],'K3_K12_all_q')
  def joint_aff_bound(coeff,j,direction):
   vals=[]
   for policy in range(3):
    const=F(0);gs=[]
    for name,weight in coeff.items():
     z=direction*weight
     if not z:continue
     a,g=aff[name][j][0 if z>0 else 1][policy]
     const+=abs(z)*a;gs.append(scal(g,abs(z)))
    vals.append(const+uh*sum(map(abs,arsum(gs))))
   return min(vals)
  results=[]
  for items,kind in combos:
   coeff={};threshold=F(0);strict=False
   for key,v in items:
    a,b,th,st=localpairs[key];coeff[a]=coeff.get(a,F(0))+v;coeff[b]=coeff.get(b,F(0))-v
    threshold+=v*th;strict|=st
   req(sum(coeff.values())==0,'output bias cancellation')
   independent=sum(v*pairupper[key] for key,v in items)
   shared_readout=F(0);joint=F(0);tight_units=0
   for j in range(32):
    hp=sm(mul(I(v),H[key][j]) for key,v in items)
    # Both intervals contain the same hidden linear combination. Intersect them.
    ha=outward((-joint_aff_bound(coeff,j,-1),joint_aff_bound(coeff,j,1)))
    h=join(hp,ha);tight_units+=int(h!=hp)
    shared_readout+=mul(c[j],hp)[1];joint+=mul(c[j],h)[1]
   best=min(independent,shared_readout,joint);excluded=best<=threshold if strict else best<threshold
   pairbad=[key for key,v in items if (pairupper[key]<=localpairs[key][2] if localpairs[key][3] else pairupper[key]<localpairs[key][2])]
   results.append(dict(kind=kind,weights={k:str(v) for k,v in items},coeff={k:str(v) for k,v in coeff.items() if v},threshold=str(threshold),strict=strict,independent_upper=str(independent),shared_readout_upper=str(shared_readout),joint_upper=str(joint),best_upper=str(best),excluded=excluded,joint_only=excluded and not pairbad,pair_excluded=pairbad,tight_units=tight_units))
  # Distinguish a genuinely joint contradiction from an already sufficient single pair.
  summary=dict(combinations=len(results),joint_strict_improvement=sum(F(v['joint_upper'])<F(v['independent_upper']) for v in results),shared_affine_improvement=sum(F(v['joint_upper'])<F(v['shared_readout_upper']) for v in results),excluded=sum(v['excluded'] for v in results),joint_only=sum(v['joint_only'] for v in results),pair_excluded=[k for k,u in pairupper.items() if (u<=localpairs[k][2] if localpairs[k][3] else u<localpairs[k][2])])
  best=min(results,key=lambda v:F(v['best_upper'])-F(v['threshold']))
  cases[case]=dict(U_R=str(ur),U_H=str(uh),reference_selection=localmeta,pairs={k:dict(a=a,b=b,required=str(th),strict=st,upper=str(pairupper[k])) for k,(a,b,th,st) in localpairs.items()},results=results,summary=summary)
  print(seed,case,json.dumps(dict(summary=summary,best=dict(kind=best['kind'],weights=best['weights'],upper=float(F(best['best_upper'])),required=float(F(best['threshold'])),gap=float(F(best['best_upper'])-F(best['threshold'])),joint_only=best['joint_only'])),sort_keys=True),flush=True)
 out['results'][seed]=dict(witnesses=source,anchor_parity=True,cases=cases,elapsed=time.monotonic()-start)
out['status']='JOINT_NECESSARY_SUPPORT_FOCUSED_COMPLETE'
out['limits']='Four CP206 unresolved rectangles only; frozen CP202 top roster and 8 CP206 references per rectangle; finite nonnegative combinations, no full-domain joint feasibility inference. ReLU affine residual enclosure and shared coefficient support, pair zonotopes; no LP or model calls.'
dest=Path('diagnostics')/(op+'_JOINT_V01');dest.mkdir(exist_ok=False)
data=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
with (dest/'terminal.json').open('xb') as f:f.write(data)
print('TERMINAL_SHA256='+hashlib.sha256(data).hexdigest()+' BYTES='+str(len(data)),flush=True)
