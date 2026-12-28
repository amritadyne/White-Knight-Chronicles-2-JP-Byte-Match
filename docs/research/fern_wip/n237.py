import os,re,sys; S=os.environ['S']; exec(open(S+'/n236.py').read().split("tu='template")[0])
o='else { pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }'; 
W=[]; nt=[]
i=v.index('template <class F> static inline'); j=v.index('extern "C" const Pu_X& fn_00bce350')
for t in ('F','Fc_X'):
 for x in ('sv = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); pf = (const @T*)ps;','pf = (const @T*)ps; sv = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps);','pf = (const @T*)ps; sv = ps; { Fc_X* m = (Fc_X*)ps; fn_0102b5c4(m); fn_00bb0aa8(m); }'):
  for z in (0,1,2):
   for keepue in (0,1):
    if keepue and t=='F': continue
    body='''template <class F> static inline const F& uf_X(const Lc_X& c, Id_X& id, const Fc_X*& sv) {
  Lk_X l(0); const Fc_X* ps = sv; sz i = id; const @T* pf = (const @T*)fn_00bb0b1c(&c, i);
  @Z
  return *(const F*)pf;
}
'''.replace('@Z',['if (pf != 0) ; else if (ps != 0) pf = (const @T*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_X(); else { @X }','if (pf == 0) { if (ps != 0) pf = (const @T*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_X(); else { @X } }','if (pf == 0) { if (ps == 0) { if (F::cat(&ps) == (sz)-1) throw bc_X(); @X } else pf = (const @T*)ps; }'][z]).replace('@X',x).replace('@T',t)
    n=v[:i]+body+(ueblk if 0 else '')+v[j:]
    if keepue: n=b[:b.index('template <class F> static inline')]+body+b[b.index('static inline const Cc_X& ue_X'):]
    W.append(n); nt.append((t,x[:12],z,keepue))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for q in list(enumerate(nt)): print(*q)
