import os,re,sys,itertools; S=os.environ['S']; exec(open(S+'/n239.py').read().split("R0=go5")[0])
g=W[int(os.environ.get('GG','17'))].replace('virtual ~Vb_X();','virtual ~Vb_X() {}').replace('virtual ~Cb_X();','virtual ~Cb_X() {}'); W=[]; nt=[]
i=g.index('static inline const Cc_X& ue_X'); j=g.index('extern "C" const Pu_X& fn_00bce350')
FS=['if (pf != 0) ; else if (ps != 0) pf = (const @T*)ps; else if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else { @X }',
'if (pf != 0) ; else if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else { @X } } else pf = (const @T*)ps;',
'if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @X } else pf = (const @T*)ps; }',
'if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Y } pf = (const @T*)ps; }',
'if (pf != 0) return *(const Cc_X*)pf; if (ps != 0) return *(const Cc_X*)ps; if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @X',
'if (pf == 0) { if (ps != 0) return *(const Cc_X*)ps; if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @X }',
'if (pf == 0) { pf = (const @T*)ps; if (pf == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @X } }',
]
Y='g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps);'
XS=[Y+' pf = (const @T*)ps;','pf = (const @T*)ps; '+Y,'pf = (const @T*)ps; g_0157f468 = pf; fn_0102b5c4(pf); fn_00bb0aa8(pf);']
for t in ('Cc_X','Fc_X','Vb_X'):
 for f in range(len(FS)):
  for x in range(3):
   if f==3 and x: continue
   n='''static inline const Cc_X& ue_X(const Lc_X& c) {
  Lk_X l(0); const Fc_X* ps = g_0157f468; sz i = g_0157f46c; const @T* pf = (const @T*)fn_00bb0b1c(&c, i);
  @F
  return *(const Cc_X*)pf;
}
'''.replace('@F',FS[f]).replace('@X',XS[x]).replace('@Y',Y).replace('@T',t)
   W.append(g[:i]+n+g[j:]); nt.append((t,f,x))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in enumerate(nt): print(q,end=' ')
