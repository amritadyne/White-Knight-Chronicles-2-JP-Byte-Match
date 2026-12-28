import os,re,sys,itertools; S=os.environ['S']; exec(open(S+'/n236.py').read().split("tu='template")[0])
i=v.index('template <class F> static inline'); j=v.index('extern "C" const Pu_X& fn_00bce350')
def body(t,x,z): return '''template <class F> static inline const F& uf_X(const Lc_X& c, Id_X& id, const Fc_X*& sv) {
  Lk_X l(0); const Fc_X* ps = sv; sz i = id; const @T* pf = (const @T*)fn_00bb0b1c(&c, i);
  @Z
  return *(const F*)pf;
}
'''.replace('@Z',z).replace('@X',x).replace('@T',t)
Z='if (pf != 0) ; else if (ps != 0) pf = (const @T*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_X(); else { @X }'
X1='sv = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); pf = (const @T*)ps;'
tm=[None,('Fc_X',X1),('Fc_X','pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf);')]
cc0='Cc_X(sz r = 0) : Vb_X(r) { Lf_X i("C"); init(i); }'
ccs=[cc0,'Cc_X(sz r = 0) : Vb_X(r) { { Lf_X i("C"); } }','Cc_X(sz r = 0) : Vb_X(r) { init(Lf_X("C")); }']
inits=['void init(const Lf_X&) {}','void init(const Lf_X&) { ; }','static void init(const Lf_X&) {}']
def ng(b,m):
  for k in ('Ng','Np'):
    a='%s_X(sz r = 0) : Fc_X(r) { Lf_X i("C"); init(i); }'%k; assert a in b
    if m==1: b=b.replace(a,'%s_X(sz r = 0) : Fc_X(r) { init(Lf_X("C")); }'%k)
    if m==2: b=b.replace(a,'%s_X(sz r = 0) : Fc_X(r) { { Lf_X i("C"); init(i); } }'%k)
    if m==3: b=b.replace(a,'%s_X(sz r = 0) : Fc_X(r) { Lf_X i("C"); v = fn_0102b580(&i); }'%k)
  return b
W=[];nt=[]
for ti,t in enumerate(tm):
 for c in range(3):
  for ii in (0,1):
   for m in range(4):
    if t is None: n=b
    else: n=v[:i]+body(t[0],t[1],Z)+v[j:]
    n=ng(n.replace(cc0,ccs[c]),m)
    if ii: n=n.replace('init(const Lf_X&) {} static sz','init(const Lf_X& i) { const Lf_X* q = &i; (void)q; } static sz')
    W.append(n); nt.append((ti,c,ii,m))
R0=go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
print(nt[:0])
