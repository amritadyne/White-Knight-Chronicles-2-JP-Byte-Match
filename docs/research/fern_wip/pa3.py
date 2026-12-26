from fx import *
import random
a='00ac88f0'; add(a,V(P+AT+'struct M;\nextern volatile u32 G __asm__("lbl_0153d208");\n'+X(a,'void fn_00adfefc(M*)','void fn_00ab6ca0(M*, u32, int)')+'void f() { @0 fn_00adfefc(o); fn_00ab6ca0(o, 0x10420000, 3); }',
 ['M* o; do { o = (M*)ld(&G); if (!o) return; } while (@1);','M* o; for (;;) { o = (M*)ld(&G); if (!o) return; if (!(@1)) break; }'],['!casb(&G, (u32)o, 0)','unlikely(!casb(&G, (u32)o, 0))','casi(&G, (u32)o, 0) != (int)o','(u32)casi(&G, (u32)o, 0) != (u32)o']))
random.seed(1)
for a in ('00aca384','00aca484'):
 for _ in range(900):
  asg=['nm.s = k;','w152 = 0;','w216 = 0;','m0 = 0x46494f53;','m1 = 0x6f626a20;','st = 0;']; ini=[]
  for x,y in (('st = 0;','st(0)'),('nm.s = k;','nm(k)'),('w152 = 0;','w152(0)'),('w216 = 0;','w216(0)'),('m0 = 0x46494f53;','m0(0x46494f53)'),('m1 = 0x6f626a20;','m1(0x6f626a20)')):
    if random.random()<.5: asg.remove(x); ini.append(y)
  if 'nm(k)' not in ini: ini.append('nm()')
  ini+=['n72()','v()']; random.shuffle(asg)
  vs=random.choice(['V() : a(0), b(0), c(0), d(0), e(0) {}','V() : a(0), b(0), c(0), d(0), e(0) {}','V(u32 x = 0, u32 y = 0, u32 z = 0, u64 w = 0, u32 q = 0) : a(x), b(y), c(z), d(w), e(q) {}','V() { a = b = c = 0; d = 0; e = 0; }','V() { @ }'])
  if '@' in vs: q=['a = 0;','b = 0;','c = 0;','d = 0;','e = 0;']; random.shuffle(q); vs=vs.replace('@',' '.join(q))
  add(a,'struct Nm { u32 s, h; %s Nm(u32 k) : s(k), h(0) {} }; struct V { u32 a, b, c; u64 d; u32 e; %s };\nstruct X { u32 z[12]; u32 st; Nm nm; u32 z1[3]; Nm n72; V v; u32 z2[10]; u32 w152; u32 z3[15]; u32 w216, m0, m1; X(u32 k); };\nX::X(u32 k) : %s { %s }\n// as ._ZN1XC1Ej '%(random.choice(['Nm() { s = 0; h = 0; }','Nm() : s(0), h(0) {}']),vs,', '.join(sorted(ini,key=['st(0)','nm()','nm(k)','n72()','v()','w152(0)','w216(0)','m0(0x46494f53)','m1(0x6f626a20)'].index)),' '.join(asg))+a)
a='00ac88f0'
CASs=['static inline bool cq(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }','static inline bool cq(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }','static inline bool cq(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); } while (r == o && !__stwcx(p, n)); return r == o; }','static inline u32 cq_(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return r; } while (!__stwcx(p, n)); return o; }\nstatic inline bool cq(volatile u32* p, u32 o, u32 n) { return cq_(p, o, n) == o; }']
add(a,V(P+AT+'@1\nstruct M;\nextern volatile u32 G __asm__("lbl_0153d208");\n'+X(a,'void fn_00adfefc(M*)','void fn_00ab6ca0(M*, u32, int)')+'void f() { @0 fn_00adfefc((M*)o); fn_00ab6ca0((M*)o, 0x10420000, 3); }',
 ['u32 o; do { o = ld(&G); if (!o) return; } while (!cq(&G, o, 0));','u32 o; do { o = ld(&G); if (!o) return; } while (unlikely(!cq(&G, o, 0)));','M* o; do { o = (M*)ld(&G); if (!o) return; } while (!cq(&G, (u32)o, 0));','M* o; do { o = (M*)ld(&G); if (!o) return; } while (unlikely(!cq(&G, (u32)o, 0)));','M* o; for (;;) { o = (M*)ld(&G); if (!o) return; if (likely(cq(&G, (u32)o, 0))) break; }','M* o = (M*)ld(&G); while (o) { if (cq(&G, (u32)o, 0)) goto k; o = (M*)ld(&G); } return; k: ;','M* o; for (;;) { o = (M*)ld(&G); if (!o) break; if (cq(&G, (u32)o, 0)) break; } if (!o) return;'],CASs))
if __name__=='__main__': run(420)
