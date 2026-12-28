import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run
AP='01040308'; YK='_ZNK11Np_010403084fputE11Oi_01040308R3IostPKcjjjj'
s=open(S+'/near_01040308_004.cpp').read()
K="  const E ks = pf.ts();\n"; VT="virtual E ts() const;"
def r_(*p):
  t=s
  for a,b in p: assert a in t,a; t=t.replace(a,b)
  return t
W1=VT+" E tsw() const { return ts(); }"
T={'w':[(VT,W1),(K,"  const E ks = pf.tsw();\n")],
'w1':[(VT,VT+" E tsw() const { E r_ = ts(); return r_; }"),(K,"  const E ks = pf.tsw();\n")],
'w2':[(VT,VT+" E tsw() const { const E& r_ = ts(); return r_; }"),(K,"  const E ks = pf.tsw();\n")],
'w3':[(VT,VT+" int tsw() const { return ts(); }"),(K,"  const E ks = pf.tsw();\n")],
'w4':[(VT,VT+" u32 tsw() const { return ts(); }"),(K,"  const E ks = pf.tsw();\n")],
'c':[(K,"  const E ks0 = pf.ts(); E ks = ks0;\n")],
'c2':[(K,"  E ks0 = pf.ts(); E ks; ks = ks0;\n")],
'v':[(K,"  volatile E ks0; E ks = ks0 = pf.ts();\n")],
'q':[(K,"  E ks = 0; ks = pf.ts();\n")],
'st':[(K,"  struct { E v; } kv = { pf.ts() }; const E ks = kv.v;\n")],
'cnd':[(K,"  const E ks = g.size() == 0 ? (E)0 : pf.ts();\n")],
'at':[(K,"  E ks = pf.ts(); __asm__(\"\" : \"+r\"(ks));\n")],
'at2':[(K,"  E ks; { E k0 = pf.ts(); __asm__(\"\" : \"=r\"(ks) : \"0\"(k0)); }\n")],
'cv':[(VT,"virtual const E ts() const;")],
'sg':[(VT,"virtual short ts() const;")],
'wi':[(VT,"virtual wchar_t ts() const;")],
'i':[(VT,"virtual int ts() const;")],
'dc':[("virtual E dp() const;","virtual const E dp() const;")],
'ld':[(K,"  register const E ks = pf.ts();\n")],
}
J=[(s,'0')]
for k,p in T.items(): J.append((r_(*p),k))
r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:80]); open(S+'/w_n3.cpp','w').write(J[r[0][2]][0])
