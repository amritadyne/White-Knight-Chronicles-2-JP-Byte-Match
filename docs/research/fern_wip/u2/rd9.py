from rf1 import *
import tryd,re,itertools
s=open(S+'/u2/efd8c.cpp').read(); B='struct Bs { Sb b[31]; };' ; print(re.findall(r'struct Bs.*',s),re.findall(r'struct Gm.*',s))
b=re.findall(r'struct Bs.*',s)[0]
V=[];N=[]
D=['~Bs() { }','~Bs() { Sb* e = b; }','~Bs() { for (int i = 30; i >= 0; i--) b[i].~Sb(); }']
for nb in (b,'struct Bs { Sb b[31]; Bs() {} ~Bs() {} };','struct S0 { Sb b[31]; }; struct Bs : S0 { };','struct S0 { Sb b[31]; S0() {} ~S0() {} }; struct Bs : S0 { ~Bs() {} };','struct Bs { union { u32 q; }; Sb b[31]; };'):
 for g in ('Al ga; Al2 gb;\nGm g_01550498_;','Al ga; Al2 gb;\nstatic Gm g1_;\n','Al ga; Al2 gb;\nGm g_01550498_ = Gm();'):
  for p in ('','void p1(u32* a) { *a = 1; }','void p1(u32* a) { a[0] = 1; a[1] = 2; }','void p1(u32* a) { a[1] = 1; a[0] = 1; }'):
   if 'q;' in nb: continue
   x=s.replace(b,nb).replace('Al ga; Al2 gb;\nGm g_01550498_;',g+'\n'+p)
   if 'g1_' in g: x=x.replace('extern Gm g_01550498_;','static Gm g_01550498_;').replace('static Gm g1_;','')
   V.append(x); N.append((nb,g,p))
r=tryd.score('00b2efd8',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])); open(S+'/u2/efd8d.cpp','w').write(V[i])
