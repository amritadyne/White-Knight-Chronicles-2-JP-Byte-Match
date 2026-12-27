s0=open(__import__('os').environ['S']+'/u2/rk1.py').read()
exec(s0.replace("try2(","0 and try2("))
V2=[];V3=[]
import itertools
# printf thread
exec(s0[s0.index("V=[]\nh="):s0.index("try2('00b310d4'")])
for v in V:
  for e in ('u64 a_','u32 a_'):
    x=v.replace('void f(A* a) {','void f(%s) { A* a = (A*)(u32)a_;'%e).replace('_Z1fP1A','_Z1fy' if 'u64' in e else '_Z1fj')
    for m in (0,1,2):
      y=x
      if m==1: y=x.replace('sc2(t, (u32)r, 190)','sc2(t, r, 190)').replace('register u64 p2 __asm__("4") = a2;','register u64 p2 __asm__("4") = (u32)a2;').replace('sc2(u64 a1, u64 a2','sc2(u32 a1, u32 a2')
      if m==2: y=x.replace('sc2(u64 a1, u64 a2','sc2(u32 a1, int a2').replace('register u64 p2 __asm__("4") = a2;','register u64 p2 __asm__("4") = a2; p2 = (u32)p2;')
      V2.append(y)
try2('00b310d4',V2,600)
exec(s0[s0.index("V=[]\nh='''"):s0.index("V=V[:len")].replace("for i in (","for i in ('q->cnt = 0; q->n = n - 1; q->rd = 0;','q->n = n - 1; q->cnt = 0; q->rd = 0;','int k = n - 1; q->cnt = 0; q->rd = 0; q->n = k;','q->rd = 0; q->cnt = 0; q->n = n - 1;','q->rd = 0; q->n = n - 1; q->cnt = 0;',"))
V=[v for v in V if 'void f(Q* q' in v]
V+=[v.replace('Q* q, int n) { q->n = n - 1;','Q* q, int n) { --n; q->n = n;').replace('(int)(n - 1)','n') for v in V if 'n) { q->n = n - 1;' in v]
try2('00b32aec',V,600)
