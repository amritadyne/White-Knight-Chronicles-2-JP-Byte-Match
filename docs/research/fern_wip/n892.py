import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run
AP='01040308'; YK='_ZNK11Np_010403084fputE11Oi_01040308R3IostPKcjjjj'
s=open(S+'/near_01040308_004.cpp').read()
VT="virtual Bs<E> tn() const;"
def r_(t,*p):
  for a,b in p: assert a in t,a; t=t.replace(a,b)
  return t
s=r_(s,(VT,VT+" E tsw() const { return ts(); } E dpw() const { return dp(); } Bs<char> grw() const { return gr(); }"),("= pf.ts();","= pf.tsw();"))
Z1="({ const u32& a_ = (u32)io.width(); a_ <= z; })"; D1="    { int dp = pf.dp(); d = rep(d, dp, 1); }"
OPT={'z':[[],[(Z1,"(u32)io.width() <= z")]],'d':[[],[(D1,"    d = rep(d, pf.dpw(), 1);")],[(D1,"    { int dp = pf.dpw(); d = rep(d, dp, 1); }")],[(D1,"    { const E dp = pf.dpw(); d = rep(d, dp, 1); }")]],'g':[[],[("= pf.gr();","= pf.grw();")]],
'h':[[],[('/hv/my1.h','/hv/a_my1.h')],[('/hv/my1.h','/hv/a_my1_my3.h')],[('/hv/my1.h','/hv/mo2.h')]],
'p':[[],[("p = &gs.at(0);","p = gs.cstr();")]]}
if __name__=='__main__':
  J=[]
  for c in itertools.product(*[range(len(v)) for v in OPT.values()]):
    t=s
    for (k,v),i in zip(OPT.items(),c): t=r_(t,*v[i])
    J.append((t,''.join(map(str,c))))
  r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:50]); open(S+'/w_n3.cpp','w').write(J[r[0][2]][0])
