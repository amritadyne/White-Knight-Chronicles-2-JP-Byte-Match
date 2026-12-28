import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run
AP='01040308'; YK='_ZNK11Np_010403084fputE11Oi_01040308R3IostPKcjjjj'
s=open(S+'/near_01040308_004.cpp').read()
K="  const E ks = pf.ts();\n"; MB="struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };"; M="u16 w = 0; Mb s;"; E0="  const E e0 = mk('0', cv);\n"
assert all(x in s for x in (K,MB,M,E0))
def r_(*p):
  t=s
  for a,b in p: assert a in t,a; t=t.replace(a,b)
  return t
MBs={'0':MB}
for o in itertools.permutations(['a = 0;','b = 0;','c = 0;']): MBs['m'+''.join(x[0] for x in o)]="struct Mb { u32 a; u16 b, c; Mb() { %s } };"%' '.join(o)
for o in (('a','b','c'),): MBs['il']="struct Mb { u32 a; u16 b, c; Mb() : a(0), b(0), c(0) { } };"
MBs['ch']="struct Mb { u32 a; u16 b, c; Mb() { a = b = c = 0; } };"; MBs['ch2']="struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = c = 0; } };"
MBs['pl']="struct Mb { u32 a; u16 b, c; };"
J=[]
for k,m in MBs.items():
  for j,w in {'0':M,'sw':'Mb s; u16 w = 0;','ws':'u16 w; Mb s; w = 0;','ag':'u16 w = 0; Mb s = Mb();','as':'u16 w = 0; Mb s; s.a = 0; s.b = 0; s.c = 0;','br':'u16 w = 0; Mb s = {0};','br2':'u16 w = 0; Mb s = {0, 0, 0};','sbr':'Mb s = {0}; u16 w = 0;'}.items():
    J.append((r_((MB,m),(M,w)),k+'/'+j))
for k,q in {'i':'  const int ks = pf.ts();\n','u':'  E ks = pf.ts();\n','r':'  const E& ks = pf.ts();\n','n':'  E ks; ks = pf.ts();\n','c':'  const E ks = (E)pf.ts();\n','ii':'  int ks0 = pf.ts(); const E ks = ks0;\n','u3':'  u32 ks0 = pf.ts(); const E ks = ks0;\n','x':'  const E ks(pf.ts());\n'}.items():
  J.append((r_((K,q)),'k'+k))
for k,q in {'r':"  const E& e0 = mk('0', cv);\n",'i':"  const int e0 = mk('0', cv);\n",'n':"  E e0; e0 = mk('0', cv);\n"}.items(): J.append((r_((E0,q)),'e'+k))
r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:80]); open(S+'/w_n3.cpp','w').write(J[r[0][2]][0])
