import os,re,sys,itertools; S=os.environ['S']; src=open(S+'/n245.py').read(); exec(src.split("\nfor t in ('Fc_X','F'):")[0]); W=[]; nt=[]
Uc='uf_X<Np_X>(*l, g_01557118, g_01557120)'; assert Uc in g1
K='extern "C" const Pu_X& fn_00bce350'
for bx in (0,1,2):
 b_=body('Fc_X',XX[bx],G[0]).replace('uf_X','ub_X')
 for t in ('Fc_X','F'):
  for f in (0,3):
   for x in range(3):
    n=b_+body(t,XX[x],G[f]).replace('uf_X','uc_X')
    W.append(g1.replace(K,n+K,1).replace(Ub,Ub.replace('uf','ub')).replace(Uc,Uc.replace('uf','uc'))); nt.append((bx,t,f,x))
Un=[]
# ps/pf order of declaration for B and C
for o in ('Lk_X l(0); const Fc_X* pf; const Fc_X* ps = sv; sz i = id; pf = fn_00bb0b1c(&c, i);','Lk_X l(0); const Fc_X* ps; const Fc_X* pf; ps = sv; pf = fn_00bb0b1c(&c, id);','Lk_X l(0); const Fc_X* ps = sv; const Fc_X* pf = fn_00bb0b1c(&c, id);'):
  a='Lk_X l(0); const Fc_X* ps = sv; sz i = id; const Fc_X* pf = (const Fc_X*)fn_00bb0b1c(&c, i);'; assert a in g1
  W.append(g1.replace(a,o)); nt.append(o[:40])
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in enumerate(nt): print(q,end=' ')
