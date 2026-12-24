import mv6; from mv6 import *
F.clear()
from mam import main
import itertools as it
C('00b26e04','P1TPcP1Xj',*[SA+TC%('00b26bd0','u32 a, int k, void* b, void* c','"r"(a), "r"(k), "r"(b), "r"(c)')+'struct T { u8 a, b, k; int x[3]; u32 o; }; struct X;\nvoid f(T* t, char* a, X* x, u32 y) { %s }'%b for b in ('char* p = a + t->o; switch (t->k) { default: %s return; case 12: case 17: fn_00b26bd0(y, 1, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 5: fn_00b26bd0(y, 3, p, x); break; }'%TRAP,'char* p = a + t->o; switch (t->k) { case 11: case 17: fn_00b26bd0(y, 1, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 5: fn_00b26bd0(y, 3, p, x); break; default: %s }'%TRAP,'char* p = a + t->o; switch (t->k) { case 12: case 17: fn_00b26bd0(y, 1, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 5: fn_00b26bd0(y, 3, p, x); break; default: %s }'%TRAP)])
AL=lambda q,s:['if (c) { u32 a = (c + %d) & ~%d; c = a + %d; return (N*)a; } c = b; u32 a = (c + %d) & ~%d; c = a + %d; return (N*)a;'%((q,q,s)*2),'u32 o = c ? c : (c = b); u32 a = (o + %d) & ~%d; c = a + %d; return (N*)a;'%(q,q,s),'again: if (c) { u32 a = (c + %d) & ~%d; c = a + %d; return (N*)a; } c = b; goto again;'%(q,q,s),'u32 o = c; if (o != 0) ; else { o = b; c = o; } u32 a = (o + %d) & ~%d; c = a + %d; return (N*)a;'%(q,q,s),'u32 o = c; if (__builtin_expect(!o, 0)) { o = b; c = o; } u32 a = (o + %d) & ~%d; c = a + %d; return (N*)a;'%(q,q,s),'while (!c) c = b; u32 a = (c + %d) & ~%d; c = a + %d; return (N*)a;'%(q,q,s),'u32 o = c; while (1) { if (o) { u32 a = (o + %d) & ~%d; c = a + %d; return (N*)a; } o = b; c = o; }'%(q,q,s),'u32 o = c; if (o) goto k; o = b; c = o; k: u32 a = (o + %d) & ~%d; c = a + %d; return (N*)a;'%(q,q,s)]
P=[]
for ini in (': f0(0), f4(0), f8(0), f12(0), f16(0), f20(0), f24(0), f28(0)',):
 for pr in ('','inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'):
  for al in AL(7,32):
   for h in ('if (h) { if (h->n) { N* o = h->n; h->n = n; n->f4 = o; } else h->n = n; }',):
    P.append(pr+'struct N { u32 f0; N* f4; u32 f8, f12, f16, f20, f24, f28; inline void in() { f24 = 0; f0 = 0; f4 = 0; f12 = 0; f8 = 0; f16 = 0; f20 = 0; f28 = 0; } N() %s {} }; struct H { N* n; }; struct T { int x[4]; u32 b; int y[5]; u32 c; inline N* al() { %s } };\nN* f(T* t, H* h) { %s %s return n; }'%(ini,al,'N* n = new (t->al()) N;' if pr else 'N* n = t->al(); n->in();',h))
C('00b6bb54','P1TP1H',*P)
P=[]
for al in AL(15,48):
  for h in ('if (h) { if (h->n) { N* o = h->n; h->n = n; n->f36 = o; } else h->n = n; }',):
   for ini in ('f0 = 1; f44 = 0; f36 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f40 = 0;','f0 = 1; f36 = 0; f44 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f40 = 0;','f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f40 = 0; f0 = 1; f44 = 0; f36 = 0;'):
    P.append('struct N { u32 f0, f4, f8, f12, f16, f20, f24, f28, f32; N* f36; u32 f40, f44; inline void in() { %s } }; struct H { int x[8]; N* n; }; struct T { int x[4]; u32 b; int y[2]; N* l; int z[2]; u32 c; inline N* al() { %s } };\nN* f(T* t, H* h) { N* n = t->al(); n->in(); %s if (!t->l) t->l = n; return n; }'%(ini,al,h))
C('00b6bc08','P1TP1H',*P)
RO='struct Ro : Rb { Pr p; Ro() {} virtual void v0(); };\n'
P=[]
for m in ('struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { int f16; %s virtual void v0(); De(); };\nDe::De() : f16(-1) { %s }','struct Mi : Ro { int f16; Mi() : f16(-1) {} virtual void v0(); };\nstruct De : Mi { %s virtual void v0(); De(); };\nDe::De() { %s }'):
  for v in ('struct V { vf v; V() : v((vf){0,0,0,0}) {} };\n',): 
   P.append(VT+RB+PR+RO+m%('vf a, b; Pr c; Tr d;','a = (vf){0,0,0,0}; b = (vf){0,0,0,0};'))
   P.append(VT+v+RB+PR+RO+m%('V a, b; Pr c; Tr d;',''))
   P.append(VT+v+RB+PR+RO+m%('V a[2]; Pr c; Tr d;',''))
   P.append(VT+'struct V { vf a, b; V() { a = (vf){0,0,0,0}; b = (vf){0,0,0,0}; } };\n'+RB+PR+RO+m%('V a; Pr c; Tr d;',''))
   P.append(VT+'struct V { vf a, b; V() { b = (vf){0,0,0,0}; a = (vf){0,0,0,0}; } };\n'+RB+PR+RO+m%('V a; Pr c; Tr d;',''))
K('00b0d338 00b0d7a8','De','v',*P)
P=[]
for tr in ('Tr d, e;',):
  for l in ('for (int i = 0; i < 4; i++) { f[i] = 1.0f; a[i] = 0; b[i] = 0; c[i] = 0; }','for (u32 i = 0; i < 4; i++) { a[i] = 0; b[i] = 0; c[i] = 0; f[i] = 1.0f; }','for (int i = 0; i < 4; ++i) { a[i] = 0; f[i] = 1.0f; b[i] = 0; c[i] = 0; }'):
   for ty in ('int','void*'):
    P.append(RB+PR+RO+'struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { float f[4]; %s a[4], b[4], c[4]; Tr d, e; virtual void v0(); De(); };\nDe::De() { %s }'%(ty,l))
K('00b0d3e8 00b0d4c4','De','v',*P)
P=[]
for p2 in ('a = 0; b = 0;','b = 0; a = 0;'):
 for p3 in ('a = 0; b = 0; c = 0;','c = 0; b = 0; a = 0;','a = 0; c = 0; b = 0;','b = 0; c = 0; a = 0;','c = 0; a = 0; b = 0;'):
   P.append('struct A { u32 a, b; A() { %s } }; struct B { u32 a, b, c; B() { %s } };\nstruct De { A y, z, a, b; B c; A d, e, f, g, h; B i, j, k; A l; De(); };\nDe::De() { }'%(p2,p3))
K('00af7d1c 00af7dfc','De','v',*P)
EB={'a':'if (!s) { if (!n->s) return n; } else if (n->s && fn_00bc97a0(n->s, s) == 0) return n;','b':'if (n->s ? (s && fn_00bc97a0(n->s, s) == 0) : !s) return n;','c':'const char* q = n->s; bool r; if (s == 0) r = q == 0; else r = q != 0 && fn_00bc97a0(q, s) == 0; if (r) return n;','d':'const char* q = n->s; if (s) { if (q && !fn_00bc97a0(q, s)) return n; } else if (!q) return n;','e':'if (eq(n->s, s)) return n;','f':'if (eq2(n->s, s)) return n;'}
for a,o in (('00b20f0c',10),('00b212f8',7)):
 P=[]
 for k,e in EB.items():
  for l in ('N** i = v->d; N** e = v->d + v->n; if (i != e) { do { N* n = *i; ++i; %s } while (i != e); } return 0;','N** i = v->d; N** e = v->d + v->n; while (i != e) { N* n = *i++; %s } return 0;','for (N** i = v->d; i != v->d + v->n; ++i) { N* n = *i; %s } return 0;','for (N** i = v->d, **e = v->d + v->n; i != e; ++i) { N* n = *i; %s } return 0;','N* r = 0; for (N** i = v->d, **e = v->d + v->n; i != e; ++i) { N* n = *i; %s } return r;'):
   ee=e if 'N* r' not in l else e.replace('return n;','{ r = n; break; }').replace('bool r;','bool g;').replace(' r = q',' g = q').replace('if (r)','if (g)')
   P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; }; struct T { int x[%d]; V v; };\nstatic inline bool eq(const char* a, const char* b) { if (a && b) return fn_00bc97a0(a, b) == 0; return a == b; }\nstatic inline bool eq2(const char* a, const char* b) { if (!b) return !a; if (!a) return false; return fn_00bc97a0(a, b) == 0; }\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(o,l%ee))
 C(a,'P1TPKc',*P)
P=[]
for w in WV:
 for v in ('*(V4*)p = *(const V4*)s; p += 4;','__builtin_memcpy(p, s, 16); p += 4;','u32* q = p; __builtin_memcpy(q, s, 16); p += 4;'):
  for x in ('u32','float'):
   P.append('struct V4 { u32 a[4]; }; struct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } inline void v4(const void* s) { %s } }; struct M { int x[2]; Cb b; }; struct C { int x[2]; M* m; }; struct T { char x[3488]; %s a[4]; %s b[4]; };\nvoid f(T* t, C* c) { Cb* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 1); b->v4(t->b); }'%(w,v,x,x))
   P.append(P[-1].replace('0x141efc, 1','0x141efc, 0'))
C('00b415c8','P1TP1C',*P)
P=[]
for q in ('E* e = &g.e[i];','E* e = g.at(i);'):
 for ex in ('extern G g __asm__("lbl_G");','G g;','static G g; void* zz() { return &g; }'):
  for b in ('u32 k = e->f48; o->a = e->f40; o->b = e->f32; e->b52 = true; o->c = o->d = e->f44; o->e = k; if (k == 2) o->d = o->c | 0x80000000;','o->a = e->f40; u32 k = e->f48; u32 d = e->f44; u32 b = e->f32; e->b52 = true; o->b = b; o->d = d; o->c = d; o->e = k; if (k == 2) o->d = d | 0x80000000;','O r; r.a = e->f40; r.b = e->f32; r.c = r.d = e->f44; r.e = e->f48; e->b52 = true; *o = r; if (r.e == 2) o->d |= 0x80000000;'):
   P.append('extern "C" int fn_00b31d50(void*);\n'+CK+'struct E { int x[8]; u32 f32; int y; u32 f40, f44, f48; bool b52; int z; }; struct G { int z; E e[32]; inline E* at(u32 i) { CK(i <= 31); return &e[i]; } }; %s\nstruct O { u32 a, b, c, d, e; };\nvoid f(u32 i, O* o) { %s %s CK(!fn_00b31d50(e)); %s }'%(ex,'CK(i <= 31);' if 'at' not in q else '',q,b))
C('00b2e754','jP1O',*P)
P=[]
for ex in ('G g;','static G g; void* zz() { return &g; }'):
  P.append(SA+TC%('00b2ebd4','void* e, u32 a, u32 b, u32 c','"r"(e), "r"(a), "r"(b), "r"(c)')+CK+'struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; %s\nvoid f(u32 a, u32 i, u32 m, u32 n) { CK(i <= 31); E* e = &g.e[i]; CK(e->u == 0); CK(n == 0 || (n & 0xfffff) == 0); CK(!(m == 3 && n != 0)); fn_00b2ebd4(e, a << 20, m, n); }'%ex)
C('00b2ee00','jjjj',*P)
P=[]
for st,v in (('struct Fl { u8 z0 : 7, a : 1, z1 : 7, b : 1, z2 : 7, c : 1, z3 : 7, d : 1; };\n','v.a | (v.b << 1) | (v.c << 2) | (v.d << 3)'),('struct Fl { u32 z0 : 7, a : 1, z1 : 7, b : 1, z2 : 7, c : 1, z3 : 7, d : 1; };\n','v.a | (v.b << 1) | (v.c << 2) | (v.d << 3)'),('typedef unsigned long long Fl;\n','((v >> 24) & 1) | (((v >> 16) & 1) << 1) | (((v >> 8) & 1) << 2) | ((v & 1) << 3)'),('typedef unsigned long long Fl;\n','((v & 1) << 3) | ((((v >> 8) & 1) << 2) | (((v >> 16) & 1) << 1) | ((v >> 24) & 1))')):
 for e in ('*((u8*)t + t->q[t->n].b) = k;','u32 n = t->n; *((u8*)t + t->q[n].b) = k;'):
  P.append(st+'struct G { u16 x[5]; u16 h; }; extern G g __asm__("lbl_G");\nstruct Q { u16 a, b; }; struct T { int x[3]; Q q[18]; short z; u16 n; int y[7]; u32 c; };\nvoid f(T* t, Fl v) { u32 k = %s; if (t->n > 15) { u32 i = t->c; t->c = i + 1; t->q[i].a = 5; t->q[i].b = g.h; t->n = i; } %s }'%(v,e))
C('00afffd0','P1T2Fl',*P)
F['00afffd0']=[(k,s.replace('P1T2Fl','P1Ty') if 'typedef unsigned long long Fl' in s else s) for k,s in F['00afffd0']]
if __name__=='__main__': main()
