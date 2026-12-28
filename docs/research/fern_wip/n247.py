import os,re,sys,itertools; S=os.environ['S']; src=open(S+'/n245.py').read(); exec(src.split("\nfor t in ('Fc_X','F'):")[0]); W=[]; nt=[]
a=g1.index('static inline const Cc_X& ue_X'); z=g1.index('extern "C" const Pu_X& fn_00bce350')
Yq='g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps);'
F_=['if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Y } pf = ps; } return *(const Cc_X*)pf;',
'if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else { @Y } } pf = ps; } return *(const Cc_X*)pf;',
'const Fc_X* r = pf; if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Y } r = ps; } return *(const Cc_X*)r;',
'const Cc_X* r = (const Cc_X*)pf; if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Y } r = (const Cc_X*)ps; } return *r;',
'if (pf != 0) return *(const Cc_X*)pf; if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Y } return *(const Cc_X*)ps;',
'if (pf != 0) ; else { if (ps != 0) ; else if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else { @Y } pf = ps; } return *(const Cc_X*)pf;',
'if (pf == 0) { if (ps == 0) { if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); @Z } pf = ps; } return *(const Cc_X*)pf;',
'return *(const Cc_X*)(pf != 0 ? pf : ps != 0 ? ps : (Cc_X::cat(&ps), g_0157f468 = ps, fn_0102b5c4(ps), fn_00bb0aa8(ps), ps));',
]
D_=['Lk_X l(0); const Fc_X* ps = g_0157f468; sz i = g_0157f46c; const Fc_X* pf = fn_00bb0b1c(&c, i);','Lk_X l(0); const Fc_X* ps = g_0157f468; const Fc_X* pf = fn_00bb0b1c(&c, g_0157f46c);']
for d in range(2):
 for f in range(8):
  n='static inline const Cc_X& ue_X(const Lc_X& c) { '+D_[d]+' '+F_[f].replace('@Y',Yq).replace('@Z','pf = ps; g_0157f468 = pf; fn_0102b5c4(pf); fn_00bb0aa8(pf);')+' }\n'
  W.append(g1[:a]+n+g1[z:]); nt.append((d,f))
# all facets with form f
for f in (0,2,4,5):
  n='template <class F> static inline const F& uf_X(const Lc_X& c, Id_X& id, const Fc_X*& sv) { '+D_[0].replace('g_0157f468','sv').replace('g_0157f46c','id')+F_[f].replace('Cc_X','F').replace('@Y',Yq.replace('g_0157f468','sv'))+' }\n'
  W.append(g1[:g1.index('template <class F> static inline')]+n+g1[z:].replace('ue_X(*l)','uf_X<Cc_X>(*l, g_0157f46c, g_0157f468)')); nt.append(('all',f))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in enumerate(nt): print(q,end=' ')
