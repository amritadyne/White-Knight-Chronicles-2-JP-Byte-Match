import os,re,sys,itertools; S=os.environ['S']; exec(open(S+'/n243.py').read().split("go5('00bb75f4'")[0])
g0=W[28]; W=[]; nt=[]
i=g0.index('template <class F> static inline'); j=g0.index('static inline const Cc_X& ue_X')
G=['if (pf != 0) ; else if (ps != 0) pf = (const @T*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_X(); else { @X }',
'if (pf == 0) { if (ps == 0) { if (F::cat(&ps) == (sz)-1) throw bc_X(); @Y } pf = (const @T*)ps; }',
'if (pf == 0) { if (ps == 0) { if (F::cat(&ps) == (sz)-1) throw bc_X(); else { @Y } } pf = (const @T*)ps; }',
'if (pf == 0) { if (ps != 0) pf = (const @T*)ps; else { if (F::cat(&ps) == (sz)-1) throw bc_X(); @X } }']
Yy='sv = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps);'
XX=[Yy+' pf = (const @T*)ps;','pf = (const @T*)ps; '+Yy,'pf = (const @T*)ps; sv = pf; fn_0102b5c4(pf); fn_00bb0aa8(pf);','pf = (const @T*)ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf);']
for t in ('Fc_X','F'):
 for f in range(4):
  for x in range(4):
   if f in(1,2) and x: continue
   n=body(t,XX[x],G[f].replace('@Y',Yy))
   for ue in (0,1):
     if ue: h=g0[:i]+n+g0[g0.index('extern "C" const Pu_X& fn_00bce350'):]; h=h.replace('ue_X(*l)','uf_X<Cc_X>(*l, g_0157f46c, g_0157f468)')
     else: h=g0[:i]+n+g0[j:]
     W.append(h); nt.append((t,f,x,ue))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in enumerate(nt): print(q,end=' ')
