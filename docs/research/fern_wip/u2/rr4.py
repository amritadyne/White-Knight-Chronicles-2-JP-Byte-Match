from rr3 import *
z=open(S+'/u2/last_00a4a478.cpp').read()
z2=re.sub(r'\bu32 (\(\*m_152\))',r'u64 \1',z); print(z2!=z)
V=[]
for y in (z,z2):
 for ret in ('u32 f(','u64 f(','int f('):
  for v in ('u64 v = 52000;','u32 v = 52000;'):
   w=y.replace('u64 f(',ret).replace('u64 v = 52000;',v)
   V.append(w); V.append(w.replace('return v;','return (u32)v;').replace('return er;','return (u32)er;').replace('return r;','return (u32)r;'))
   V.append(re.sub(r'\{ (u\d\d v = 52000;) if \(k != 4 && k != 5 && k != 6\) return v; (.*?) er = stub_00a4a400\(\); if \(er\) return er; u64 r = 2; (.*) return r; \}',r'{ \1 if (k >= 4 && k <= 6) { v = stub_00a4a400(); if (!v) { u64 r = 2; \3 v = r; } } return (u32)v; }',w))
go2('00a4a478',V,['-O2'],'u2',900)
