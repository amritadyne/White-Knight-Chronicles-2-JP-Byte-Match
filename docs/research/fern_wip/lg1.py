import lf4; from lf4 import *
F.clear()
PQ='struct Pq { int a, b, c, d; Pq() {} void z() { a = 0; b = 0; c = 0; d = 0; } void y() { d = 0; c = 0; b = 0; a = 0; } };\n'
BA={'0':BB,'1':BB.replace('B0() : f10(0), f14(0) {}','B0() { f10 = 0; f14 = 0; }'),'2':BB.replace('int f10, f14; Ar<int> a18; B0() : f10(0), f14(0) {}','Pz f10; Az3 a18; B0() { f10.z(); }'),'3':BB.replace('int f10, f14; Ar<int> a18; B0() : f10(0), f14(0) {}','int f10, f14; Az3 a18; B0() : f10(0), f14(0) {}')}
for b,bb in BA.items():
  for m,ms in (('q','Pq f28;'),('z','Pz f28, f30;'),('w','int f28; Pz f2c; int f34;')):
    c={'q':'f28.@();','z':'f28.@(); f30.@();','w':'f28 = 0; f2c.@(); f34 = 0;'}[m]
    for y in itertools.permutations(('f24 = 0;','f38 = 0;',c)):
      for w in 'yz':
        both('00b23d9c','00b23e40',b+m+w+' '.join(y),B8+AR3+P2Z+PZ3+PQ+bb+'struct Cv : B0 { int f24; %s int f38; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(ms,' '.join(y).replace('@',w)),'Cv')
AZ='struct Vf4 { float v[4]; void s(float f) { for (int i = 0; i < 4; i++) v[i] = f; } }; struct Vi4 { int v[4]; void s(int f) { for (int i = 0; i < 4; i++) v[i] = f; } };\n'
for n,h in (('1',A1),('2',A2),('b',AM+'struct B0 : A0 { B0() {} virtual ~B0() {} };\n')):
 for m,(ds,y) in {'a':('float f10[4]; int f20[4], f30[4], f40[4];','for (int i = 0; i < 4; i++) { f10[i] = 1.0f; f20[i] = 0; f30[i] = 0; f40[i] = 0; }'),
  'b':('struct Q { float s; int a, b, c; }; float f10[4]; int f20[3][4];','for (int i = 0; i < 4; i++) { f10[i] = 1.0f; for (int j = 0; j < 3; j++) f20[j][i] = 0; }'),
  'c':('float f10[4]; int f20[4], f30[4]; u32 f40[4];','for (int i = 0; i < 4; i++) { f10[i] = 1; f20[i] = 0; f30[i] = 0; f40[i] = 0; }')}.items():
  for a in ('Ar<int>','Az3'):
   for o in (0,1):
    both('00b0d3e8','00b0d4c4',n+m+a+str(o),B8+AR3+P2Z+PZ3+h+'struct Cv : B0 { %s %s a50; %s a5c; void rs() { %s } Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(ds,a,a,y,'rs();' if o else y),'Cv')
if __name__=='__main__': main()
