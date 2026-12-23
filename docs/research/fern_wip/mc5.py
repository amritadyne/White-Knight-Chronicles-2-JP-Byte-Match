from mab import *; F.clear()
from mam import main
import itertools as it
import mc4; O={k:list(v) for k,v in mc4.F.items()}; F.clear()
# nested subobject at 11920 in 41c8c
F['00b41c8c']=[(k,s.replace('char d[1332]; int sz; int dirty;','struct Bu { char d[1332]; int sz; } bu; int dirty;').replace('fn_00bc8580(d,','bu.set(').replace('bu.set( p->s, p->n); sz = p->sz;','bu.set(p);').replace('int sz; } bu;','int sz; void set(const U* p) { fn_00bc8580(d, p->s, p->n); sz = p->sz; } } bu;')) for k,s in O['00b41c8c']]
F['00b41c8c']+=[(k+'x',s.replace('fn_00bc8580(d,','fn_00bc8580((char*)((u32)this + 11200),')) for k,s in O['00b41c8c']]
C('00b56908','P1Ti',*['struct T { int a; %s h; };\nextern "C" int fn_00b78e44(%s, %s);\nvoid f(T* t, int x) { %s }'%(h,h,ty,b) for h in ('u32',) for ty in ('int','u32') for b in ('switch (x) { case 0: x = 0; break; case 1: x = 1; break; default: return; } fn_00b78e44(t->h, x);','int m; switch (x) { case 0: m = 0; goto a; case 1: m = 1; a: fn_00b78e44(t->h, m); }','if (x == 0) fn_00b78e44(t->h, 0); else if (x == 1) fn_00b78e44(t->h, 1);')],*['struct T { int a; u32 h; };\nextern "C" int fn_00b78e44(u32, int);\nstatic inline bool g(int x, long& m) { switch (x) { case 0: m = 0; return true; case 1: m = 1; return true; } return false; }\nvoid f(T* t, int x) { long m; if (g(x, m)) fn_00b78e44(t->h, m); }'])
C('00b78680','P1Th',*['struct E { u8 k; char x[7]; }; struct T { int x; u8 n; char y[27]; E e[1]; %s };\nbool f(T* t, u8 k) { %s }'%(m,b) for m,b in (('const E* g(u8 k) const { for (u32 i = 0; i < n; i++) if (e[i].k == k) return &e[i]; return 0; }','return t->g(k) != 0;'),('bool g(int k) const { for (u32 i = 0; i < n; i++) if (e[i].k == k) return true; return false; }','return t->g(k);'),('bool g(u32 k) const { for (int i = 0; i < n; i++) if (k == e[i].k) return true; return false; }','return t->g(k);'))])
C('00b78680','P1Ti',*['struct E { u8 k; char x[7]; }; struct T { int x; u8 n; char y[27]; E e[1]; };\nbool f(T* t, int k) { %s }'%(b) for b in ('for (u32 i = 0; i < t->n; i++) if ((k & 255) == t->e[i].k) return true; return false;','for (int i = 0; i < t->n; i++) if (t->e[i].k == (u8)k) return true; return false;')])
V='typedef __attribute__((altivec(vector__))) float V4;\nstruct M4 { V4 v[4]; };\nstruct E { char* d; u32 i; }; struct Ar { int c; int n; E* p; E* b() { return p; } E* e() { return p + n; } };\nstruct H { int x[5]; char* m; }; struct T { int x[2]; H* h; int z; Ar a; };\n'
prs=[]
for p in it.permutations(range(4)):
  prs.append(V+'void f(T* t) { Ar& A = t->a; for (E* e = A.b(), *z = A.e(); e != z; e++) { M4* o = (M4*)(e->d + 32); const M4& m = *(M4*)(t->h->m + e->i * 64); V4 %s; %s } }'%(', '.join('%s = m.v[%d]'%('abcd'[i],i) for i in p),' '.join('o->v[%d] = %s;'%(i,'abcd'[i]) for i in p)))
C('00b661f8','P1T',*prs)
C('00b661f8','P1T',V.replace('V4 v[4];','V4 v[4]; void s(const M4& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; }')+'void f(T* t) { Ar& A = t->a; for (E* e = A.b(), *z = A.e(); e != z; e++) ((M4*)(e->d + 32))->s(*(M4*)(t->h->m + e->i * 64)); }')
TT='struct T { int x[4]; int a16; char y[30]; u16 n; int z[3]; int a64; int* p() const { return (int*)((char*)this + %s); } u16 g(int k) const { %s } };\n'
C('00b60a50','P1Ti',*[TT%(o,g)+'%s f(T* t, int k) { return (short)t->g(k); }'%r for o in ('a64 + a16','(a64 + a16)') for r in ('int','short') for g in ('u16 c = n; int* e = p(); for (u16 i = 0; i != c; i++) if (e[i] == k) return i; return c;','int* e = p(); u16 c = n; u16 i = 0; for (; i < c; i++) if (e[i] == k) return i; return c;')])
C('00b5dcb0','P1Ti',*['struct E { int k, a, b; }; struct T { int x[4]; int a16; char y[28]; int a48; u16 n; u16 z[2]; u16 d; E* p() const { return (E*)((char*)this + %s); } };\nu32 f(T* t, int k) { %s }'%(o,b) for o in ('a48 + a16','(a48 + a16)') for b in ('E* e = t->p(); for (u32 i = 0; i < t->n; i++) if (e[i].k == k) return i; return t->d;','u32 n = t->n; E* e = t->p(); for (u32 i = 0; i < n; i++) if (e[i].k == k) return i; return t->d;')])

SC4='typedef unsigned long long u64;\nstatic inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
A='struct At { u32 pr, rc, ps, ad; u64 key; int fl; int pad; char nm[8]; };\n'
for a in ('00ae94f0','00ae9888'):
  C(a,'P1T',*[SC4+A+'struct T { u32 id; };\nvoid f(T* t) { At a; %s sc4((u64)(u32)&t->id, (u64)(u32)&a, 100); }'.replace('(u64)(u32)&t->id',q) %b for q in ('(u64)(u32)&t->id','(u64)&t->id') for b in ('a.pr = 2; a.rc = 32; a.ps = 512; a.ad = 8192; a.fl = 0; a.nm[0] = 0;','a.rc = 32; a.pr = 2; a.ps = 512; a.ad = 8192; a.fl = 0; a.nm[0] = 0;','a.pr = 2; a.ps = 512; a.rc = 32; a.ad = 8192; a.fl = 0; a.nm[0] = 0;')])
V4='typedef __attribute__((altivec(vector__))) float V4;\nstruct M4 { V4 v[4]; };\n'
for a,o in (('00b42744',2816),('00b426f8',2880)):
  C(a,'PvS_P1X',*[V4+'struct Q { char x[1936]; bool b1; char y[19]; bool b2; }; struct X { int a; M4* m; };\nvoid f(void* t, void*, X* x) { char* q = (char*)t + 720; %s }'%b.replace('MM','(M4*)((char*)t + %d)'%(o+720)) for b in ('*MM = *x->m; q[2676] = 1; q[2656] = 1;','q[2676] = 1; *MM = *x->m; q[2656] = 1;','q[2656] = 1; q[2676] = 1; *MM = *x->m;')]+[V4+'struct X { int a; M4* m; };\nvoid f(void* t, void*, X* x) { char* q = (char*)t + 720; const M4& m = *x->m; M4* o = (M4*)((char*)t + %d); V4 %s; %s q[2676] = 1; q[2656] = 1; }'%(o+720,', '.join('%s = m.v[%d]'%('abcd'[i],i) for i in p),' '.join('o->v[%d] = %s;'%(i,'abcd'[i]) for i in p)) for p in it.permutations(range(4))])

for a in ('00ae94f0','00ae9888'):
  C(a,'P1T',*[SC4+A.replace('char nm[8]',nm)+'struct T { u32 id; };\nvoid f(T* t) { At a; %s sc4((u64)(u32)&t->id, (u64)(u32)&a, 100); }'.replace('(u64)(u32)&t->id',q) %b for nm in ('char nm[8]',) for q in ('(u64)&t->id',) for b in ('a.pr = 2; a.rc = 32; a.ps = 512; a.ad = 8192; a.key = 0; a.fl = 0; a.nm[0] = 0;','a.pr = 2; a.ps = 512; a.rc = 32; a.ad = 8192; a.key = 0; a.fl = 0; a.nm[0] = 0;','a.nm[0] = 0; a.pr = 2; a.ps = 512; a.rc = 32; a.ad = 8192; a.key = 0; a.fl = 0;')])
C('00b2df78','v',*['extern "C" { static __attribute__((noinline)) int fn_0105b108(void*) throw(); }\n'])
F['00b2df78']=[]; del F['00b2df78']
if __name__=='__main__': main()
