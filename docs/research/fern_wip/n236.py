import os,re,sys; S=os.environ['S']; exec(open(S+'/n235.py').read().split("go5('00bb75f4'")[0])
b=W[0]; W=[]; ueblk=b[b.index('static inline const Cc_X& ue_X'):b.index(k)]
tu='template <class F> static inline'
ueblk=b[b.index('static inline const Cc_X& ue_X'):b.index(k)]
def mvu(b): return b.replace(ueblk,'').replace(tu,ueblk+tu)
def pt(b): return b.replace(ueblk,'').replace('template <class F> static inline const F& uf_X','static inline const Cc_X& ue_X(const Lc_X& c);\n'+tu+' const F& uf_X').replace(k,ueblk+k) 
cc_ctor=re.search(r'Cc_X\(sz r = 0\) : Vb_X\(r\) \{ Lf_X i\("C"\); init\(i\); \}',b).group(0)
E1=[('def',lambda b:b),('nodtor',lambda b:b.replace(cc_ctor,'Cc_X(sz r = 0) : Vb_X(r) { const Lf_X& i = Lf_X("C"); init(i); }')),
('catout',lambda b:b.replace('*p = new Cc_X;','{ *p = new Cc_X; return 2; }')),
('cattern',lambda b:b.replace('if (p != 0 && *p == 0) *p = new Cc_X; return 2;','if (p == 0 || *p != 0) return 2; *p = new Cc_X; return 2;')),
('order',lambda b:b.replace(cc_ctor,'').replace('struct Cc_X : Vb_X {','struct Cc_X : Vb_X { '+cc_ctor)),
('ngorder',lambda b:re.sub(r'(struct (N[gp])_X : Fc_X \{ Cv_X v; )(.*?\{ init\(i\); \}) (N[gp]_X\(sz r = 0\) : Fc_X\(r\) \{ Lf_X i\("C"\); init\(i\); \})',r'\1\4 \3',b)),
('incl',lambda b:b.replace('if (ps != 0) pf = (const Cc_X*)ps; else if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else {','if (ps != 0) pf = (const Cc_X*)ps; else if (__builtin_expect(Cc_X::cat(&ps) == (sz)-1, 0)) throw bc_X(); else {')),
('exp',lambda b:b.replace('if (ps != 0) pf = (const Cc_X*)ps; else if (Cc_X','if (__builtin_expect(ps != 0, 1)) pf = (const Cc_X*)ps; else if (Cc_X')),
]
for n,f in E1:
  for g in (lambda b:b,mvu): W.append(g(b) if n=='def' else f(g(b)))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
