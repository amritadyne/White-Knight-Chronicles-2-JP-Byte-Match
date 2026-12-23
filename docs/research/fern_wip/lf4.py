import lf3; from lf3 import *
Z=dict(F['00b0c968']); Y=dict(F['00b0c9dc']); F.clear()
for a,q in (('00b0c968',Z),('00b0c9dc',Y)):
  for k,s in q.items():
    if 'a1c.y();' in k and 'Pz' in k: A_(a,k,s.replace('a1c.y();','a1c.z();'))
# 6b4b4: zeros placed through methods
PZ3='struct Az3 { u32 cap, n; int* d; Az3() { d = 0; n = 0; cap = 0; } ~Az3(); };\nstruct Bz3 { u32 cap, n; float* d; Bz3() { d = 0; n = 0; cap = 0; } ~Bz3(); };\n'
for v in ('{}',';'):
 for y in itertools.permutations(('f8 = 0;','f24 = 0;','f28 = 1;','a2c.@();')):
  for w in 'yz':
   both('00b6b4b4','00b6b540',v[0]+w+' '.join(y),B8+AR3+P2Z+PZ3+'struct B0 : stub_C { int f8; Az3 ac; Bz3 a18; B0() {} virtual ~B0() %s };\nstruct Cv : B0 { int f24; bool f28; Pz a2c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(v,' '.join(y).replace('@',w)),'Cv')
if __name__=='__main__': main()
