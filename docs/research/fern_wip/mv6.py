import mv4; from mv4 import *
import itertools as it
F.clear()
from mam import main
RB='struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };\n'
C('00b850ac','PhS_',*['struct E { u32 a[4]; }; extern const E tb[][16] __asm__("lbl_tb");\nint f(u8* s, u8* d) { %s return 0; }'%b for b in (
 'for (u64 i = 0; i != 4; i++) { for (int j = 0; j < 16; j++) { const E* e = &tb[i & 1][j]; d[e->a[0]] = s[j * 4]; d[e->a[1]] = s[j * 4 + 1]; d[e->a[2]] = s[j * 4 + 2]; d[e->a[3]] = s[j * 4 + 3]; } s += 64; d += 64; }',
 'for (u64 i = 0; ; ) { const E* e = tb[i & 1]; u8* q = s; for (int j = 0; j < 16; j++) { d[e->a[0]] = q[0]; d[e->a[1]] = q[1]; d[e->a[2]] = q[2]; d[e->a[3]] = q[3]; e++; q += 4; } i++; s += 64; if (i == 4) break; d += 64; }',
 'for (u64 i = 0; i < 4; i++, s += 64, d += 64) { const E* e = tb[i & 1]; u8* q = s; for (int j = 0; j < 16; j++) { d[e->a[0]] = q[0]; d[e->a[1]] = q[1]; d[e->a[2]] = q[2]; d[e->a[3]] = q[3]; e++; q += 4; } }',
 'for (u64 i = 0; i < 4; i++) { const E* e = tb[i % 2]; for (int j = 0; j < 16; j++) { const u8* q = &s[i * 64 + j * 4]; u8* o = &d[i * 64]; o[e[j].a[0]] = q[0]; o[e[j].a[1]] = q[1]; o[e[j].a[2]] = q[2]; o[e[j].a[3]] = q[3]; } }')])
P=[]
for idx in ('(E*)((char*)t + r->o + t->o16)','(E*)((char*)t + t->o16 + r->o)'):
 for a in ('if (e->i < t->n) p = (char*)t->o16 + (u32)((char*)t + ((D*)((char*)t + t->o60 + t->o16))[e->i].o);','if (t->n > e->i) p = (char*)t + *(u32*)((char*)t + e->i * 8 + t->o60 + t->o16) + t->o16;','if (e->i < t->n) p = t->b() + ((D*)(t->b() + t->o60))[e->i].o;'):
  for lp in ('for (u32 k = 0; k < r->n; k++, e++)','for (u32 k = r->n; k != 0; k--, e++)'):
   for q in ('v |= *(u32*)(p + ((M*)p)->o56 + ((M*)p)->o16 + 16);','M* m = (M*)p; v |= *(u32*)(p + m->o56 + m->o16 + 16);'):
    P.append('struct D { u32 o, z; }; struct M { int x[4]; u32 o16; int y[9]; u32 o56; }; struct E { u16 i; int x[4]; }; struct T { int x[4]; u32 o16; int y[8]; u16 h; u16 n; int z; u32 o60; inline char* b() { return (char*)this + o16; } }; struct R { int x; u32 n; u32 o; };\nu32 f(T* t, R* r) { u32 v = 0; E* e = %s; %s { char* p = 0; %s %s } return v; }'%(idx,lp,a,q))
C('00b5dc0c','P1TP1R',*P)
P=[]
for st in ('struct Fl { bool a, b, c, d; };\n','struct Fl { u8 a, b, c, d; };\n'):
 for v in ('((v.c & 1) << 2) | ((v.b & 1) << 1) | (v.a & 1) | ((v.d & 1) << 3)','(v.a & 1) | ((v.b & 1) << 1) | ((v.c & 1) << 2) | ((v.d & 1) << 3)'):
  P.append(st+'struct G { u16 x[5]; u16 h; }; extern G g __asm__("lbl_G");\nstruct Q { u16 a, b; }; struct T { int x[7]; Q q[18]; short z; u16 n; char w[28]; u32 c; };\nvoid f(T* t, Fl v) { u8 k = %s; if (t->n > 15) { u32 i = t->c; t->q[i].a = 5; t->q[i].b = g.h; t->c = i + 1; t->n = i; } *((u8*)t + t->q[t->n].b) = k; }'%v)
C('00afffd0','P1T2Fl',*P)
WV=['u32* q = p; p = q + 2; q[1] = b; q[0] = a;','u32* q = p; p = q + 2; q[0] = a; q[1] = b;']
P=[]
for w in ('u32* q = p; p = q + 4; q[0] = a; q[1] = b; q[3] = e; q[2] = d;','u32* q = p; q[0] = a; q[1] = b; q[3] = e; q[2] = d; p = q + 4;'):
 for al in ('','__attribute__((aligned(128)))'):
  for c in ('if (t->b[i] == 0 || (m & 1) == 0) { if (!t->a[i])','bool k = m & 1; if (!(t->b[i] && k)) { if (t->a[i] == 0)','u32 k = m & 1; if (t->b[i] && k) continue; { if (t->a[i] == 0)'):
   P.append('struct Cb { int x[2]; u32* p; inline void w2(u32 a, u32 b, u32 d, u32 e) { %s } }; struct %s T { char x[592]; u32 b[16]; u32 a[16]; char y[11216]; u32 m; };\nvoid f(T* t, Cb* c) { u32 m = t->m; for (u32 i = 0; i < 16; i++, m >>= 1) { %s { t->a[i] = 1; c->w2((0x1740 + i * 4) | 0x40000, 2, (0x1680 + i * 4) | 0x40000, 0); } } }'%(w,al,c) if 'continue' not in c else 'struct Cb { int x[2]; u32* p; inline void w2(u32 a, u32 b, u32 d, u32 e) { %s } }; struct %s T { char x[592]; u32 b[16]; u32 a[16]; char y[11216]; u32 m; };\nvoid f(T* t, Cb* c) { u32 m = t->m; for (u32 i = 0; i < 16; i++) { u32 k = m & 1; m >>= 1; if (t->b[i] && k) continue; if (t->a[i] == 0) { t->a[i] = 1; c->w2((0x1740 + i * 4) | 0x40000, 2, (0x1680 + i * 4) | 0x40000, 0); } } }'%(w,al))
C('00b41084','P1TP2Cb',*P)
C('00b2e754','jP1O',*['extern "C" int fn_00b31d50(void*);\n'+CK+'struct E { int x[8]; u32 f32; int y; u32 f40, f44, f48; bool b52; int z; }; struct G { int z; E e[32]; }; extern G g __asm__("lbl_G");\nstruct O { u32 a, b, c, d, e; };\nvoid f(u32 i, O* o) { CK(i <= 31); E* e = &g.e[i]; CK(!fn_00b31d50(e)); %s }'%b for b in ('o->a = e->f40; o->b = e->f32; o->c = o->d = e->f44; o->e = e->f48; e->b52 = true; if (o->e == 2) o->d |= 0x80000000;','o->a = e->f40; o->b = e->f32; o->d = e->f44; o->c = e->f44; o->e = e->f48; e->b52 = true; if (o->e == 2) o->d |= 0x80000000;','e->b52 = true; o->a = e->f40; o->b = e->f32; o->d = e->f44; o->c = e->f44; o->e = e->f48; if (e->f48 == 2) o->d = e->f44 | 0x80000000;')])
C('00b415c8','P1TP1C',*['struct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } inline void v4(const u32* s) { %s } }; struct M { int x[2]; Cb b; }; struct C { int x[2]; M* m; }; struct T { char x[3488]; u32 a[4]; u32 b[4]; };\nvoid f(T* t, C* c) { Cb* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 1); b->v4(t->b); }'%(w,v) for w in WV for v in ('u32* q = p; q[0] = s[0]; q[1] = s[1]; q[2] = s[2]; q[3] = s[3]; p += 4;','p[0] = s[0]; p[1] = s[1]; p[2] = s[2]; p[3] = s[3]; p += 4;','u32* q = p; q[0] = s[0]; q[1] = s[1]; q[2] = s[2]; q[3] = s[3]; p = q + 4;')])
P=[]
for ini in ('f24 = 0; f0 = 0; f4 = 0; f12 = 0; f8 = 0; f16 = 0; f20 = 0; f28 = 0;','f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0;'):
 for al in ('u32 o = c; if (!o) { o = b; c = o; } u32 a = (o + 7) & ~7; c = a + 32; return (N*)a;','if (!c) c = b; u32 a = (c + 7) & ~7; c = a + 32; return (N*)a;','if (c == 0) c = b; c = (c + 7) & ~7; u32 a = c; c += 32; return (N*)a;'):
  for h in ('if (h) { if (h->n) { N* o = h->n; h->n = n; n->f4 = o; } else h->n = n; }','if (h) { N* o = h->n; if (o == 0) h->n = n; else { h->n = n; n->f4 = o; } }','if (h) { N* o = h->n; if (o) n->f4 = o; h->n = n; }'):
   P.append('struct N { u32 f0; N* f4; u32 f8, f12, f16, f20, f24, f28; inline void in() { %s } }; struct H { N* n; }; struct T { int x[4]; u32 b; int y[5]; u32 c; inline N* al() { %s } };\nN* f(T* t, H* h) { N* n = t->al(); n->in(); %s return n; }'%(ini,al,h))
C('00b6bb54','P1TP1H',*P)
P=[]
for ini in ('f0 = 1; f44 = 0; f36 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f40 = 0;',):
 for al in ('u32 o = c; if (!o) { o = b; c = o; } u32 a = (o + 15) & ~15; c = a + 48; return (N*)a;','if (!c) c = b; u32 a = (c + 15) & ~15; c = a + 48; return (N*)a;'):
  for h in ('if (h) { if (h->n) { N* o = h->n; h->n = n; n->f36 = o; } else h->n = n; }','if (h) { N* o = h->n; if (o == 0) h->n = n; else { h->n = n; n->f36 = o; } }','if (h) { N* o = h->n; if (o) n->f36 = o; h->n = n; }'):
   P.append('struct N { u32 f0, f4, f8, f12, f16, f20, f24, f28, f32; N* f36; u32 f40, f44; inline void in() { %s } }; struct H { int x[8]; N* n; }; struct T { int x[4]; u32 b; int y[2]; N* l; int z[2]; u32 c; inline N* al() { %s } };\nN* f(T* t, H* h) { N* n = t->al(); n->in(); %s if (!t->l) t->l = n; return n; }'%(ini,al,h))
C('00b6bc08','P1TP1H',*P)
PR='struct Pr { u32 a, b; Pr() : a(0), b(0) {} };\nstruct Tr { u32 a, b, c; Tr() : a(0), b(0), c(0) {} };\n'
VT='typedef vector float vf;\n'
P=[]
for m in ('struct Mi : Rb { Pr p; Mi() {} virtual void v0(); };\nstruct De : Mi { int f16; %s virtual void v0(); De(); };\nDe::De() : f16(-1) { %s }','struct Mi : Rb { Pr p; int f16; Mi() : f16(-1) {} virtual void v0(); };\nstruct De : Mi { %s virtual void v0(); De(); };\nDe::De() { %s }'):
  P.append(VT+RB+PR+m%('vf a, b; Pr c; Tr d;','a = (vf){0,0,0,0}; b = (vf){0,0,0,0};'))
  P.append(VT+'struct V { vf v; V() : v((vf){0,0,0,0}) {} };\n'+RB+PR+m%('V a, b; Pr c; Tr d;',''))
  P.append(VT+'struct V { vf v; V() : v((vf){0,0,0,0}) {} };\n'+RB+PR+m%('V a[2]; Pr c; Tr d;',''))
  P.append(VT+'struct V { vf a, b; V() { a = (vf){0,0,0,0}; b = (vf){0,0,0,0}; } };\n'+RB+PR+m%('V a; Pr c; Tr d;',''))
K('00b0d338 00b0d7a8','De','v',*P)
P=[]
for m in ('struct Mi : Rb { Pr p; Mi() {} virtual void v0(); };\nstruct De : Mi { float f[4]; int a[4], b[4], c[4]; Tr d, e; virtual void v0(); De(); };\nDe::De() { %s }',):
  for l in ('for (int i = 0; i < 4; i++) { f[i] = 1.0f; a[i] = 0; b[i] = 0; c[i] = 0; }','for (u32 i = 0; i < 4; i++) { a[i] = 0; b[i] = 0; c[i] = 0; f[i] = 1.0f; }','for (int i = 0; i < 4; ++i) { a[i] = 0; f[i] = 1.0f; b[i] = 0; c[i] = 0; }'):
   P.append(RB+PR+m%l)
K('00b0d3e8 00b0d4c4','De','v',*P)
C('00b5c5f8','P1T',*['struct A { u16 t, z; }; struct M { int x[5]; u16 n, o; int y[2]; char d[4]; }; struct T { int x[4]; u32 o16; int y[9]; u32 o56; };\nu32 f(T* t) { %s u32 v = 0; %s return v; }'%(m,l%('switch (a->t) { %s }'%c)) for m in ('M* m = (M*)((char*)t + t->o16 + t->o56);',) for l in ('A* a = (A*)(m->d + m->o * 16); for (u32 i = 0; i < m->n; i++, a++) { %s }','u32 n = m->n; A* a = (A*)(m->d + m->o * 16); for (u32 i = 0; i != n; i++, a++) { %s }') for c in ('case 5: v |= 1; break; case 7: v |= 2; break; case 9: v |= 4; break; case 11: v |= 8; break;','case 5: v |= 1; break; case 7: v |= 2; break; case 11: v |= 8; break; case 9: v |= 4; break;','case 7: v |= 2; break; case 5: v |= 1; break; case 11: v |= 8; break; case 9: v |= 4; break;')])
C('00b26e04','P1TPcP1Xj',*[SA+TC%('00b26bd0','u32 a, int k, void* b, void* c','"r"(a), "r"(k), "r"(b), "r"(c)')+'struct T { u8 a, b, k; int x[3]; u32 o; }; struct X;\nvoid f(T* t, char* a, X* x, u32 y) { %s }'%b for b in ('char* p = a + t->o; switch (t->k) { default: %s return; case 12: case 17: fn_00b26bd0(y, 1, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 5: fn_00b26bd0(y, 3, p, x); break; }'%TRAP,'char* p = a + t->o; switch (t->k) { case 12: case 17: fn_00b26bd0(y, 1, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 5: fn_00b26bd0(y, 3, p, x); break; default: %s }'%TRAP)])
C('00b2a538','P1T',*['extern "C" { int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32); void fn_00b2e380(void*, u32); }\n'+CK+'struct T { int x; u32 a, b; char y[744]; void* p; u32 n; };\nvoid f(T* t) { if (t->p) { %s fn_00b2e380(t->p, t->n); %s } }'%(b,c) for b in ('int r = fn_01059308(t->a); CK(r == 0); r = fn_01059408(t->a); CK(r == 0); fn_010591e8(t->b); CK(r == 0);','CK(fn_01059308(t->a) == 0); int r = fn_01059408(t->a); CK(r == 0); fn_010591e8(t->b); CK(r == 0);') for c in ('t->p = 0; t->n = 0;','t->n = 0; t->p = 0;')])
F['00b2a538']+=[(k+'u',s.replace('int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32);','int fn_01059308(int); int fn_01059408(int); int fn_010591e8(int);')) for k,s in F['00b2a538']]
P=[]
for pt in ('u32','unsigned long long','int'):
 for e in ('(int)(a * CC) & 0xfff','(u16)(int)(a * CC) & 0xfff'):
  pass
  D='extern "C" void fn_00b7a418(void*, u32, u32, %s);\nstruct T { int x; void* p; };\n'%pt
  P.append(D+'void f(T* t, u32 i, float a, float b, u32 c) { %s fn_00b7a418(t->p, i, 4, c); }'%' '.join('fn_00b7a418(t->p, i, %d, %s);'%(k,e.replace('CC','16.0f').replace('a *',v+' *')) for k,v in ((2,'a'),(3,'b'))))
P2=[x+'\n' for x in P]
B4='struct Bt { u32 v : 12; u32 z : 20; };'
C('00b56b98','P1Tjffj',*P)
C('00b563ec','P1Tjfjjj',*['extern "C" void fn_00b7a418(void*, u32, u32, %s);\nstruct T { int x; void* p; };\nvoid f(T* t, u32 i, float a, u32 b, u32 c, u32 d) { fn_00b7a418(t->p, i, 11, %s); fn_00b7a418(t->p, i, 12, b); fn_00b7a418(t->p, i, 13, c); fn_00b7a418(t->p, i, 14, d); }'%(pt,e) for pt in ('u32','unsigned long long','int') for e in ('(int)(a * 16.0f) & 0x1fff','(u16)(int)(a * 16.0f) & 0x1fff')])
for a,o in (('00b20f0c',10),('00b212f8',7)):
 C(a,'P1TPKc',*['extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; inline N** begin() { return d; } inline N** end() { return d + n; } }; struct T { int x[%d]; V v; };\nstatic inline bool eq(const char* a, const char* b) { %s }\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(o,e,l) for e in ('if (a == 0 || b == 0) return a == b; return fn_00bc97a0(a, b) == 0;','if (a == 0) return b == 0; if (b == 0) return false; return fn_00bc97a0(a, b) == 0;','return a && b ? fn_00bc97a0(a, b) == 0 : a == b;') for l in ('for (N** i = v->begin(), **e = v->end(); i != e; ++i) { N* n = *i; if (eq(n->s, s)) return n; } return 0;','N** e = v->end(); for (N** i = v->begin(); i != e; ++i) { if (eq((*i)->s, s)) return *i; } return 0;')])
P=[]
for z in ('((n * 12 + 127) & ~127)','((sizeof(E) * n + 127) & ~127)'):
 for t in ('%s + n * ((a + 127) & ~127) + 1023 + (f48 * 256 * f52 + a * f48)','(f48 * 256) * f52 + a * f48 + (n * ((a + 127) & ~127) + %s + 1023)','a * f48 + f48 * 256 * f52 + (%s + n * ((a + 127) & ~127) + 1023)'):
  P.append('struct E { int x[3]; }; struct S { u32 a, n; int x[2]; u32 f16, f20, f24, f28, f32, f36, f40, f44, f48, f52; }; struct O { u32 a, b, c, d, e, f; };\nvoid f(const S* s, O* o) { u32 a = s->a, n = s->n, f48 = s->f48, f52 = s->f52; o->f = 128; o->b = 128; o->e = ((s->f36 * s->f40 + 127) & ~127) + ((s->f28 + 127) & ~127); o->c = (s->f40 * s->f32 + 0xfffff + s->f16 * s->f24) & ~0xfffff; o->d = 0x100000; o->a = ((%s) & ~127) + 30976; }'%(t%z))
C('00b323c8','PK1SP1O',*P)
P=[]
for p2 in ('a = 0; b = 0;','b = 0; a = 0;'):
 for p3 in ('a = 0; b = 0; c = 0;','c = 0; b = 0; a = 0;','a = 0; c = 0; b = 0;'):
  for c in ('',': f0(0), f4(0), f8(0), f12(0)'):
   P.append('struct A { u32 a, b; A() { %s } }; struct B { u32 a, b, c; B() { %s } };\nstruct De { u32 f0, f4, f8, f12; A a, b; B c; A d, e, f, g, h; B i, j, k; A l; De(); };\nDe::De() %s { %s }'%(p2,p3,c,'' if c else 'f0 = 0; f4 = 0; f8 = 0; f12 = 0;'))
K('00af7d1c 00af7dfc','De','v',*P)
C('00b898f4','P1T',*['struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); }; struct A { int x[5]; Cx* c; }; struct B { char x[92]; A* a; }; extern B* g __asm__("lbl_G");\nstruct T { int x[4]; u32 v; u32 i; };\nstatic inline u32 sw(u32 v) { return %s; }\nstatic inline void wr(Cx* c, u8 i, u32 v) { if (c->c + 4 > c->e) { if (c->cb(c, 4) != 0) return; } %s }\nvoid f(T* t) { %s }'%(sw,w,b) for sw in ('(v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16)','(v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v << 16) & 0xff0000)') for w in ('c->c[0] = 0x41d6c; c->c[1] = i << 4; c->c += 2; c->c[0] = 0x41d70; c->c[1] = sw(v); c->c += 2;','u32* q = c->c; q[0] = 0x41d6c; q[1] = i << 4; q += 2; q[0] = 0x41d70; q[1] = sw(v); q += 2; c->c = q;','u32* q = c->c; q[1] = i << 4; q[0] = 0x41d6c; q += 2; q[1] = sw(v); q[0] = 0x41d70; c->c = q + 2;') for b in ('u32 v = ++t->v; wr(g->a->c, t->i, v);','wr(g->a->c, t->i, ++t->v);')])
if __name__=='__main__': main()
