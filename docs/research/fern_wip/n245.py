import os,re,sys,itertools; S=os.environ['S']; src=open(S+'/n244.py').read(); exec(src.split("for t in ('Fc_X','F'):")[0])
g1=g0[:i]+body('Fc_X',XX[2],G[0])+g0[j:]
Ub='uf_X<Ng_X>(*l, g_0157f540, g_0157f544)'; assert Ub in g1
for t in ('Fc_X','F'):
 for f in range(4):
  for x in range(4):
   if f in(1,2) and x: continue
   for rt in (0,1):
    n=body(t,XX[x],G[f].replace('@Y',Yy)).replace('uf_X','ub_X')
    if rt: n=n.replace('const @T* pf'.replace('@T',t),'%s* pf'%t).replace('(const %s*)'%t,'(%s*)'%t)
    W.append(g1.replace('extern "C" const Pu_X& fn_00bce350',n+'extern "C" const Pu_X& fn_00bce350',1).replace(Ub,Ub.replace('uf','ub'))); nt.append((t,f,x,rt))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in enumerate(nt): print(q,end=' ')
