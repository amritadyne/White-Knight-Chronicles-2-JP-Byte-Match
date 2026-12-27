s0=open(__import__('os').environ['S']+'/u2/rk4.py').read()
exec(s0[:s0.rindex("try2('00b30ee8'")])
X=[]
for w in W[:14]:
  X.append(w.replace('struct G { void* s; u32 m_4; Ar a; };','struct G { void* s; u32 m_4; };').replace('\nG g_01550c28_;\n','\nG g_01550c28_;\nAr g_01550c30_;\n').replace('g_01550c28_.a','g_01550c30_'))
  X.append(w.replace('u8 port = 1;','int one = 1; u8 port = one;').replace('a.t = 1;','a.t = one;'))
  X.append(w.replace('int fn_0105af68(u64*, void (*)(u64), ','int fn_0105af68(u32, void (*)(u64), ').replace('fn_0105af68(&g_01550c28_.a.th','fn_0105af68(z + 8').replace('QA a;','u32 z = (u32)&g_01550c28_.a; QA a;').replace('(u32)&g_01550c28_.a,','z,'))
  X.append(w.replace('int f(int prio) {','int f(int prio) { Ar& g = g_01550c28_.a; ').replace('g_01550c28_.a.','g.').replace('&g_01550c28_.a,','&g,'))
try2('00b30ee8',X,500)
for i in range(0,8):
  r,D=bat.score('00b30ee8',[X[i]],fl=['-O2']); print(r,end=' ')
