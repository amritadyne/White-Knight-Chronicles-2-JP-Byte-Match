import mv8; from mv8 import *
G8={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
cs=('case 5: fn_00b26bd0(y, 3, p, x); break;','case 9: case 18: fn_00b26bd0(y, 2, p, x); break;','case 12: case 17: fn_00b26bd0(y, 1, p, x); break;','default: %s break;'%TRAP)
C('00b26e04','P1TPcP1Xj',*[SA+TC%('00b26bd0','u32 a, int k, void* b, void* c','"r"(a), "r"(k), "r"(b), "r"(c)')+'struct T { u8 a, b, k; int x[3]; u32 o; }; struct X;\nvoid f(T* t, char* a, X* x, u32 y) { char* p = a + t->o; switch (t->k) { %s } }'%' '.join(p) for p in it.permutations(cs)])
F['00b415c8']=[]
P=[]
for w in WV+['p += 2; p[-1] = b; p[-2] = a;','p[1] = b; p[0] = a; p += 2;','u32* q = p; p += 2; q[1] = b; q[0] = a;','p[1] = b; u32* q = p; p += 2; q[0] = a;','p += 2; u32* q = p - 2; q[1] = b; q[0] = a;']:
 for v in ('*(V4*)p = *(const V4*)s; p += 4;','__builtin_memcpy(p, s, 16); p += 4;','p += 4; *(V4*)(p - 4) = *(const V4*)s;','V4* q = (V4*)p; *q = *(const V4*)s; p += 4;'):
   P.append('struct V4 { u32 a[4]; }; struct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } inline void v4(const void* s) { %s } }; struct M { int x[2]; Cb b; }; struct C { int x[2]; M* m; }; struct T { char x[3488]; u32 a[4]; u32 b[4]; };\nvoid f(T* t, C* c) { Cb* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 1); b->v4(t->b); }'%(w,v))
C('00b415c8','P1TP1C',*P)
for a,o in (('00b20f0c',10),('00b212f8',7)):
 P=[]
 for e in ('if (s) { if (q && !fn_00bc97a0(q, s)) RR } else if (!q) RR','if (s ? (q && !fn_00bc97a0(q, s)) : !q) RR','if (eq(q, s)) RR'):
  for eq in ('if (b) return a && !fn_00bc97a0(a, b); return !a;','if (!b) return !a; return a && !fn_00bc97a0(a, b);') if 'eq(' in e else ('return 0;',):
   for ne in ('p != o.p','o.p != p'):
    for l in ('I i = v->b(); I e = v->e(); if (i != e) { do { N* n = *i; ++i; const char* q = n->s; %s } while (i != e); } return 0;','N* r = 0; I i = v->b(); I e = v->e(); for (; i != e; ++i) { N* n = *i; const char* q = n->s; %s } return r;','I i = v->b(); I e = v->e(); while (i != e) { N* n = *i; ++i; const char* q = n->s; %s } return 0;','for (I i = v->b(); i != v->e(); ++i) { N* n = *i; const char* q = n->s; %s } return 0;','for (I i = v->b(), e = v->e(); i != e; ++i) { N* n = *i; const char* q = n->s; %s } return 0;'):
     rr='{ r = n; break; }' if 'N* r' in l else 'return n;'
     P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct I { N** p; I(N** q) : p(q) {} inline bool operator!=(const I& o) const { return %s; } inline N* operator*() { return *p; } inline void operator++() { ++p; } }; struct V { int x; u32 n; N** d; inline I b() { return I(d); } inline I e() { return I(d + n); } }; struct T { int x[%d]; V v; };\nstatic inline bool eq(const char* a, const char* b) { %s }\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(ne,o,eq,(l%e).replace('RR',rr)))
 C(a,'P1TPKc',*P)
RAW=['(E*)((u32)(void*)g.e + i * 60)','(E*)((u32)&g + 4 + i * 60)','(E*)(i * 60 + (u32)g.e)','bb(g.e, i)','b2(&g.z, i)','b3((u32)g.e, i)','(E*)((unsigned long long)g.e + i * 60)','&(*(E(*)[32])(&g.z + 1))[i]','&((E*)(&g.z + 1))[i]','(E*)(&g.z + 1) + i']
RR='struct G { int z; E e[32]; }; static inline E* bb(E* p, u32 i) { return p + i; } static inline E* b2(int* p, u32 i) { return (E*)(p + 1) + i; } static inline E* b3(u32 p, u32 i) { return (E*)(p + i * sizeof(E)); }'
P=[]
for q in RAW:
  P.append(SA+TC%('00b2ebd4','void* e, u32 a, u32 b, u32 c','"r"(e), "r"(a), "r"(b), "r"(c)')+CK+'struct E { int x[8]; int u; int y[6]; }; %s extern G g __asm__("lbl_G");\nvoid f(u32 a, u32 i, u32 m, u32 n) { CK(i <= 31); E* e = %s; CK(e->u == 0); CK(n == 0 || (n & 0xfffff) == 0); CK(!(m == 3 && n != 0)); fn_00b2ebd4(e, a << 20, m, n); }'%(RR,q))
C('00b2ee00','jjjj',*P)
P=[]
for q in RAW:
 for b in ('o->a = e->f40; u32 k = e->f48; u32 d = e->f44; u32 b = e->f32; e->b52 = true; o->b = b; o->d = d; o->c = d; o->e = k; if (k == 2) o->d = d | 0x80000000;','u32 a = e->f40; u32 k = e->f48; o->a = a; u32 d = e->f44; u32 b = e->f32; e->b52 = true; o->b = b; o->d = d; o->c = d; o->e = k; if (k == 2) o->d = d | 0x80000000;'):
   P.append('extern "C" int fn_00b31d50(void*);\n'+CK+'struct E { int x[8]; u32 f32; int y; u32 f40, f44, f48; bool b52; int z; }; %s extern G g __asm__("lbl_G");\nstruct O { u32 a, b, c, d, e; };\nvoid f(u32 i, O* o) { CK(i <= 31); E* e = %s; CK(!fn_00b31d50(e)); %s }'%(RR,q,b))
C('00b2e754','jP1O',*P)
P=[]
for v in ('((v & 1) << 3) | ((((v >> 8) & 1) << 2) | (((v >> 16) & 1) << 1) | ((v >> 24) & 1))','((((v >> 8) & 1) << 2) | (((v >> 16) & 1) << 1) | ((v >> 24) & 1)) | ((v & 1) << 3)'):
 for ty in ('u32','unsigned long long','u8'):
  for e in ('u16* n = &t->n; if (*n > 15) { u32 i = t->c; t->c = i + 1; t->q[i].a = 5; t->q[i].b = g.h; *n = i; } *((u8*)t + t->q[*n].b) = k;','u16& n = t->n; u32 m = n; if (m > 15) { u32 i = t->c++; t->q[i].a = 5; t->q[i].b = g.h; n = i; m = n; } *((u8*)t + t->q[m].b) = k;'):
   P.append('typedef unsigned long long Fl;\nstruct G { u16 x[5]; u16 h; }; extern G g __asm__("lbl_G");\nstruct Q { u16 a, b; }; struct T { int x[7]; Q q[18]; short z; u16 n; int y[7]; u32 c; };\nvoid f(T* t, Fl v) { %s k = %s; %s }'%(ty,v,e))
   P.append(P[-1].replace('u8 k = ','u32 k_ = ').replace(' k = ',' k = ').replace('= k;','= %s;'%v) if ty=='u32' else P[-1])
C('00afffd0','P1Ty',*P)
Pp='struct Pr { u32 a, b; Pr() : a(0), b(0) {} };\nstruct Tr { u32 a, b, c; Tr() : a(0), b(0), c(0) {} };\n'
P=[];Q=[]
for pa in ('a = 0; b = 0;','b = 0; a = 0;'):
 for pb in ('a = 0; b = 0;','b = 0; a = 0;'):
  for tr in ('a = 0; b = 0; c = 0;','c = 0; a = 0; b = 0;','c = 0; b = 0; a = 0;','b = 0; a = 0; c = 0;'):
   PX='struct Pr { u32 a, b; Pr() { %s } };\nstruct Pq { u32 a, b; Pq() { %s } };\nstruct Tr { u32 a, b, c; Tr() { %s } };\n'%(pa,pb,tr)
   for v in ('a = (vf){0,0,0,0}; b = (vf){0,0,0,0};','b = (vf){0,0,0,0}; a = (vf){0,0,0,0};'):
    P.append(VT+'struct V { vf a, b; V() { %s } };\n'%v+RB+PX+RO+'struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { int f16; V a; Pq c; Tr d; virtual void v0(); De(); };\nDe::De() : f16(-1) { }')
   if pb[0]=='a':
    for l in ('for (int i = 0; i < 4; i++) { f[i] = 1.0f; a[i] = 0; b[i] = 0; c[i] = 0; }','for (int i = 0; i < 4; ++i) { a[i] = 0; f[i] = 1.0f; b[i] = 0; c[i] = 0; }'):
     Q.append(RB+PX.replace('struct Tr { u32 a, b, c','struct Tr { void *a, *b, *c')+RO+'struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { float f[4]; int a[4], b[4], c[4]; Tr d, e; virtual void v0(); De(); };\nDe::De() { %s }'%l)
     Q.append(RB+PX+RO+'struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { float f[4]; int a[4], b[4], c[4]; Tr d, e; virtual void v0(); inline void rs() { %s } De(); };\nDe::De() { rs(); }'%l)
K('00b0d338 00b0d7a8','De','v',*P)
K('00b0d3e8 00b0d4c4','De','v',*Q)
if __name__=='__main__': main()
