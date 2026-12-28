import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n908 import *
def uf(T,ret='pf',pre=''):
  def f(t):
    i=t.index('static inline const Mb_A& uf0_A'); j=t.index('struct Mw_A',i); 
    b=t[i:j]
    return t[:i]+T+t[j:]
  return f
H='static inline const %s& uf0_A(const Lo& c) {\n  Lk l(0); const Fb* ps = ps_A; u32 i = id_A; const Fb* pf = fn_00bb0b1c(&c, i);\n'
A="if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_A::cat(&ps) == (u32)-1) ; else { "
T={}
for t in ('Mb_A','Mp_A','Fc_A'):
  k=t[:2]
  T[k+'v']=H%t+A+"pf = ps; ps_A = (const %s*)ps; Fb* m = (Fb*)pf; m->inc(); fn_00bb0aa8(m); }\n  return *(const %s*)pf;\n}\n"%(t,t)
  T[k+'w']=H%t+A+"pf = ps; ps_A = (const %s*)ps; Fb* m = (Fb*)ps; m->inc(); fn_00bb0aa8(m); }\n  return *(const %s*)pf;\n}\n"%(t,t)
  T[k+'r']=H%t+A+"pf = ps; ps_A = (const %s*)ps; Fb* m = (Fb*)ps; m->inc(); fn_00bb0aa8(m); }\n  const %s& r = *(const %s*)pf; return r;\n}\n"%(t,t,t)
  T[k+'d']=H.replace('*pf = fn','*pg = fn')%t+"const %s* pf = (const %s*)pg; "%(t,t)+A.replace('pf = ps','pf = (const %s*)ps'%t)+"pf = (const %s*)ps; ps_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }\n  return *pf;\n}\n"%t
  T[k+'e']=H%t+"const %s* pr; if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_A::cat(&ps) == (u32)-1) ; else { pf = ps; ps_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }\n  pr = (const %s*)pf; return *pr;\n}\n"%(t,t)
S3=dict(S2); S3['i']=rp((OLD,'  const Mb_A* p;\n  if (i) { const Mb_A& r_ = uf1_A(io.getloc()); p = &r_; } else { const Mb_A& r_ = uf0_A(io.getloc()); p = &r_; }'))
S3['cn']=rp((OLD,'  Mb_A* p;\n  if (i) p = (Mb_A*)&uf1_A(io.getloc()); else p = (Mb_A*)&uf0_A(io.getloc());'))
if __name__=='__main__':
  J=[(base(uf(T[a]),S3[b]),a+'/'+b) for a in T for b in ('s0','c','cn','t','i')]
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
