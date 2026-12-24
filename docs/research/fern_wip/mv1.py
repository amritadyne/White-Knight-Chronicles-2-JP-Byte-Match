from mab import *; F.clear()
from mam import main
import itertools as it
from mr9 import sc,U,SA,TC
F.clear()
ST='extern "C" char* fn_00b2e4dc(u32, u32);\n'+TC%('00b32aec','void* p, u32 n','"r"(p), "r"(n)')+'static inline void CK(bool b) { if (!b) %s }\nstruct E { char* d; int b; bool c; }; struct P { u32 n; E* a; E* b; u32 w; bool o; u32 sz; };\n'%TRAP
INI=[]
for i in ('p->b = s; p->a = s; p->o = o; p->n = n; p->w = w;','p->n = n; p->a = s; p->b = s; p->w = w; p->o = o;'):
 for hs in ('u32 hs = (n * sizeof(E) + 127) & ~127; char* d = (char*)s + hs;',):
  for lo in ('char* q = d; for (u32 i = 0; i < n; i++) { s[i].d = q; s[i].c = false; s[i].b = 0; q += w; }','char* q = d; for (u32 i = 0; i < n; i++, q += w) { E* e = &s[i]; e->d = q; e->b = 0; e->c = false; }'):
   for ck in ('(char*)s + sz >= d + w + w * (n - 1)','d + w * (n - 1) + w <= (char*)s + sz'):
     INI.append('static inline void ini(P* p, E* s, u32 w, u32 n, u32 sz, bool o) { %s %s %s CK(%s); }\n'%(hs,i,lo,ck))
     INI.append('static inline void ini(P* p, E* s, u32 w, u32 n, u32 sz, bool o) { %s %s %s CK(%s); }\n'%(i,hs,lo,ck))
C('00b33d60','P1PP1Ejjj',*[SA+ST+x+'void f(P* p, E* s, u32 w, u32 n, u32 sz) { ini(p, s, w, n, sz, false); }' for x in INI])
C('00b34024','P1PP1Ejjj',*[SA+ST+x+'void f(P* p, E* s, u32 w, u32 n, u32 sz) { ini(p, s, w, n, sz, false); fn_00b32aec(p, n); }' for x in INI])
C('00b33f08','P1Pjj',*[SA+ST+x+'void f(P* p, u32 w, u32 n) { %s ini(p, (E*)fn_00b2e4dc(p->sz, 128), w, n, p->sz, true); fn_00b32aec(p, n); }'%y for x in INI for y in ('p->sz = (n * ((w + 127) & ~127) + ((n * sizeof(E) + 127) & ~127)) & ~127;','u32 hs = (n * sizeof(E) + 127) & ~127; u32 ws = (w + 127) & ~127; p->sz = (n * ws + hs) & ~127;')])
EH='extern "C" { void fn_00ae80e8(void*); void fn_00ae9770(void*); void fn_00bc8190(void*); }\nstruct Ba { int x[3]; virtual ~Ba() {} };\n'
DS=['struct De : Ba { int m; %s virtual ~De(); };\nDe::~De() { fn_00ae80e8(this); fn_00ae9770(&m); }','struct De : Ba { int m; %s inline void cl() { fn_00ae80e8(this); fn_00ae9770(&m); } virtual ~De(); };\nDe::~De() { cl(); }','struct Md : Ba { int m; ~Md() { fn_00ae80e8(this); fn_00ae9770(&m); } };\nstruct De : Md { %s virtual ~De(); };\nDe::~De() { }']
DL='void operator delete(void* p) { fn_00bc8190(p); }'
for a in ('00ae9428','00ae948c'):
  for i,q in enumerate(DS): F.setdefault(a,[]).append((str(i),W0+EH+q%''+'\n// as ._ZN2DeD1Ev %s\n'%a))
for i,q in enumerate(DS): F.setdefault('00ae93b0',[]).append((str(i),W0+EH+q%DL+'\n// as ._ZN2DeD0Ev %s\n'%'00ae93b0'))
OS='extern "C" { void fn_00bcdc40(void*); void fn_01056974(void*); void fn_00bc8190(void*); }\nstruct Ba { int x; virtual ~Ba() {} };\nstruct De : Ba { void* p; int y[2]; int n; %s virtual ~De(); };\nDe::~De() { %s }'
for i,b in enumerate(('if (n > 0) fn_00bcdc40(p); else if (n == 0) { if (p) fn_01056974(p); }','if (n == 0) { if (p) fn_01056974(p); } else if (n > 0) fn_00bcdc40(p);','if (n > 0) fn_00bcdc40(p); else if (n == 0 && p) fn_01056974(p);')):
  F.setdefault('00c648d8',[]).append((str(i),W0+OS%('',b)+'\n// as ._ZN2DeD1Ev 00c648d8\n'))
  F.setdefault('00c64960',[]).append((str(i),W0+OS%(DL,b)+'\n// as ._ZN2DeD0Ev 00c64960\n'))
B5=[]
for bf in ('struct Bf { u32 a : 4, b : 4, c : 8, d : 16; };','struct Bf { u32 a : 8, c : 8, d : 16; };','struct Bf { u32 z : 1, a : 3, b : 4, c : 8, d : 16; };'):
 for bi in ('*(u32*)&f = 0; f.c = 7; f.d = 0; f.a = %s;','*(u32*)&f = 0; f.a = %s; f.c = 7; f.d = 0;'):
  v='7' if 'a : 8' not in bf else '0x70'
  for o in ('w0 = 0; h4 = 7808; b6 = 6; b7 = 2; c8 = 1; c9 = 1; c10 = 1; w12 = 0; BB w20 = 0; h24 = 1; b26 = 1; w28 = 0; f32 = FF;','BB f32 = FF; w0 = 0; h4 = 7808; b6 = 6; b7 = 2; c8 = 1; c9 = 1; c10 = 1; w12 = 0; w20 = 0; h24 = 1; b26 = 1; w28 = 0;'):
   B5.append(bf+'\nstruct De { u32 w0; u16 h4; u8 b6, b7; u8 c8, c9, c10; u32 w12; Bf f; u32 w20; u16 h24; u8 b26; u32 w28; float f32; De(); };\nDe::De() { %s }'%o.replace('BB',bi%v).replace('FF','1.0f'))
K('00b5b528 00b5b5a4','De','v',*B5)
VT='typedef vector float vf;\n'
P=[]
for i in (': a(c1), f(FF), b((vf){0, 0, 0, 0}), n(0), c(c2), d(false) {}','{ a = c1; f = FF; b = (vf){0, 0, 0, 0}; n = 0; c = c2; d = false; }','{ d = false; n = 0; a = c1; c = c2; f = FF; b = (vf){0, 0, 0, 0}; }'):
  P.append(VT+'extern const vf c1 __asm__("lbl_c1"), c2 __asm__("lbl_c2");\nstruct Ba { int x[2]; Ba() __asm__("fn_00b6960c"); virtual void v0(); };\nstruct De : Ba { char y[224]; vf a; float f; vf b; int n; vf c; bool d; virtual void v0(); De(); };\nDe::De() %s'%i.replace('FF','1.0f'))
K('00b64940 00b649bc','De','v',*P)
C('00b49c4c','P1AP1BP1O',*['extern "C" { %s fn_00b895b0(int); int fn_00b89588(int); }\nextern const u8 tb[] __asm__("lbl_tb");\nstruct A { u16 a, b, c, d; }; struct B { int x[2]; int h; }; struct O { u16 a, b, c; u8 d, e; int f; };\nvoid f(A* a, B* b, O* o) { %s }'%(r,b) for r in ('u8','int') for b in ('o->e = fn_00b895b0(b->h); o->f = fn_00b89588(b->h) + a->d; o->d = tb[a->b]; o->b = 0;','o->e = fn_00b895b0(b->h); o->b = 0; o->d = tb[a->b]; o->f = fn_00b89588(b->h) + a->d;','o->e = fn_00b895b0(b->h); int k = fn_00b89588(b->h); o->b = 0; o->f = k + a->d; o->d = tb[a->b];')])
QV='struct V { float x, y; int z; float u, v; };\n'
C('00afdf60','P1Vffffffffff',*[QV+'void f(V* p, float x, float y, float w, float h, float u, float v, float du, float dv, float sx, float sy) { %s }'%b for b in (
 'x = sx * CC + x; y = sy * CC + y; w = sx + w; h = sy + h; p[0].x = x; p[0].y = y; p[0].z = 0; p[0].u = u; p[0].v = v; p[1].x = x + w; p[1].y = y; p[1].z = 0; p[1].u = u + du; p[1].v = v; p[2].x = x; p[2].y = y + h; p[2].z = 0; p[2].u = u; p[2].v = v + dv; p[3].x = x + w; p[3].y = y + h; p[3].z = 0; p[3].u = u + du; p[3].v = v + dv;'.replace('CC','-0.5f'),)])
HP='struct Et { bool u; u8 k; u16 g; int x[5]; int v; int y[3]; }; struct Pq { int z[2]; char x[768]; Et e[128]; };\n'
CK='static inline void CK(bool b) { if (!b) %s }\n'%TRAP
C('00b26b44','PP2Pqj',*['extern "C" void fn_00b2ac1c(void*, int);\n'+CK+HP+'static inline Et* at(Pq* p, u32 i) { %s }\nvoid f(Pq** pp, u32 h) { %s }'%(a,b) for a in ('return i <= 127 ? &p->e[i] : 0;','Et* e = 0; if (i < 128) e = &p->e[i]; return e;') for b in ('Pq* p = *pp; Et* e = at(p, h >> 16); CK(e->g == (h & 0xffff)); if (!e->k) { fn_00b2ac1c(&p->z[2], e->v); e->k = 1; }','Pq* p = *pp; Et* e = at(p, h >> 16); if (e->g != (u16)h) %s if (e->k == 0) { fn_00b2ac1c(p->x, e->v); e->k = 1; }'%TRAP)])
C('00b2ee00','jjij',*[SA+TC%('00b2ebd4','void* e, u32 a, u32 b, u32 c','"r"(e), "r"(a), "r"(b), "r"(c)')+CK+'struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; extern G g __asm__("lbl_G");\nvoid f(u32 a, u32 i, %s m, u32 n) { %s }'%(ty,b) for ty in ('u32','int') for b in ('CK(i <= 31); E* e = &g.e[i]; CK(e->u == 0); CK(n == 0 || (n & 0xfffff) == 0); CK(!(m == 3 && n != 0)); fn_00b2ebd4(e, a << 20, m, n);','CK(i < 32); E* e = &g.e[i]; CK(!e->u); CK((n & 0xfffff) == 0 || n == 0); CK(m != 3 || n == 0); fn_00b2ebd4(e, a << 20, m, n);','CK(i < 32); E* e = &g.e[i]; CK(!e->u); CK(!n || !(n & 0xfffff)); CK(m != 3 || n == 0); fn_00b2ebd4(e, a << 20, m, n);')])
F['00b2ee00']=[(k,s.replace('_Z1fjjij','_Z1fjjjj') if ', u32 m, u32 n)' in s else s) for k,s in F['00b2ee00']]
C('00b2f3c0','P1T',*['extern "C" { void fn_0105af08(void*, u64); bool fn_00b31d50(int); void fn_00bcdc80(const char*); void fn_00b3227c(void*); void fn_0105af28(void*); }\nstruct G { char x[1864]; int l; }; extern G g __asm__("lbl_G");\nstruct T { int x[11]; int k; };\nvoid f(T* t) { %s }'.replace('u64','unsigned long long')%b for b in ('int* l = &g.l; fn_0105af08(l, 0); if (!fn_00b31d50(t->k)) { fn_00bcdc80("x"); %s } fn_00b3227c(t); fn_0105af28(l);'%TRAP,'fn_0105af08(&g.l, 0); if (!fn_00b31d50(t->k)) { fn_00bcdc80("x"); %s } fn_00b3227c(t); fn_0105af28(&g.l);'%TRAP)])
F['00b2f3c0']+= [(k+'i',s.replace('bool fn_00b31d50','int fn_00b31d50')) for k,s in F['00b2f3c0']]
P=[]
for b in ('u32 c = CMP; if (k < 0) ;',): pass
for t2 in ('*o = *(E*)((char*)t + i * 48 + t->a + t->b);','*o = *(E*)((char*)t + t->a + t->b + i * 48);','E* e = (E*)((char*)t + i * 48 + t->a + t->b); *o = *e;'):
  for z in ('o->k = x >> 31; o->g = o->b + (x & 0x7fffffff);','o->g = o->b + (x & 0x7fffffff); o->k = x >> 31;','o->g = (x & 0x7fffffff) + o->b; o->k = (x & 0x80000000) != 0;'):
    P.append('struct E { u32 a, b, c, d, e, f, z; u16 h; u8 k, l; u32 i, g, j, m; }; struct T { int x[4]; u32 b; int y[7]; u32 a; };\nvoid f(T* t, u32 i, u32 x, E* o) { %s %s }'%(t2,z))
C('00b639f4','P1TjjP1E',*P)
for a,k,mx in (('00b238c8',10,2),('00b239f8',1,3)):
  C(a,'P1T',*['struct Q { int x[3]; int k; int y[9]; u32 s; }; struct O { int x[5]; u32 n; Q** q; }; struct T { int x[7]; int n; O** o; int y; int c[4]; };\nvoid f(T* t) { %s }'%b for b in ('for (int i = 0; i < t->n; i++) { O* o = t->o[i]; for (u32 j = 0; j < o->n; j++) { Q* q = o->q[j]; if (q->k == %d) { if (q->s <= %d) t->c[q->s]++; } } }'%(k,mx),'int n = t->n; for (int i = 0; i != n; i++) { O* o = t->o[i]; u32 m = o->n; for (u32 j = 0; j != m; j++) { Q* q = o->q[j]; if (q->k == %d) { u32 s = q->s; int* c = &t->c[s]; if (s <= %d) ++*c; } } }'%(k,mx),'for (int i = 0; i < t->n; i++) { O* o = t->o[i]; for (u32 j = 0; j < o->n; j++) { Q* q = o->q[j]; if (q->k == %d) { u32 s = q->s; int* c = &t->c[s]; if (s <= %d) ++*c; } } }'%(k,mx))])
LN='struct N { int x[2]; N* p; N* q; int y[5]; int z; }; struct T { int x[2]; N* a; N* b; N* c; u32 i; N** v; };\n'
C('00b6b934','P1T',*[LN+'N* f(T* t) { %s }'%b for b in ('N* r = t->a; t->b = r; r->p = 0; t->b->q = 0; t->b->z = 0; if (t->c) { t->c->p = t->b; t->c->q = t->b; } u32 i = t->i++; if (t->v[i]) t->v[i]->q = t->b; t->v[i] = t->b; t->c = t->b; return r;','N* r = t->a; t->b = r; t->b->p = 0; t->b->q = 0; t->b->z = 0; if (t->c) { t->c->p = t->b; t->c->q = t->b; } N** v = &t->v[t->i]; t->i++; if (*v) (*v)->q = t->b; *v = t->b; t->c = t->b; return r;','N* r = t->a; t->b = r; r->p = 0; t->b->q = 0; t->b->z = 0; if (t->c) { t->c->p = t->b; t->c->q = t->b; } N** v = &t->v[t->i]; if (*v) (*v)->q = t->b; *v = t->b; t->i++; t->c = t->b; return r;')])
C('00b65e3c','P1T',*[VT+'struct M { int x[12]; vf a, b, c; }; struct W { int z; u32 n; M** v; }; struct A { int x[4]; W w; }; struct V3 { vf a, b, c; }; struct T { int x[6]; int k; V3* o; int y[7]; A* a; };\nvoid f(T* t) { A* a = t->a; if (t->k != a->w.n) return; V3* o = t->o; %s }'%b for b in ('for (M** i = a->w.v; i != a->w.v + a->w.n; ++i, ++o) { M* m = *i; o->c = m->b; o->a = m->a; o->b = m->c; }','W* w = &a->w; for (M** i = w->v; i != w->v + w->n; ++i) { M* m = *i; o->c = m->b; o->a = m->a; o->b = m->c; o++; }','M** i = a->w.v; W* w = &a->w; M** e = w->v + w->n; for (; i != e; ++i) { M* m = *i; o->c = m->b; o->a = m->a; o->b = m->c; o++; }')])
C('00b45d0c','P1TP2CbPKj',*['typedef long long s64;\nunion Un { u8 b[8]; s64 v; };\nstruct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } }; struct T { char x[64]; s64 v; };\nvoid f(T* t, Cb* c, const u32* h) { %s }'%(w,b) for w in ('u32* q = p; q[1] = b; q[0] = a; p = q + 2;','u32* q = p; p = q + 2; q[1] = b; q[0] = a;','u32* q = p; q[0] = a; q[1] = b; p = q + 2;') for b in ('Un u; for (int i = 0; i < 8; i++) u.b[i] = ((const u8*)h)[i]; if (t->v == u.v) return; c->w(0x4031c, h[0]); c->w(0x4037c, h[1]);','Un u; const u8* s = (const u8*)h; u8* d = u.b; for (u32 i = 0; i < 8; i++) d[i] = s[i]; if (t->v != u.v) { c->w(0x4031c, h[0]); c->w(0x4037c, h[1]); }')])
C('00b26048','P1Tj',*['extern "C" char* fn_00b2efc0(void*);\nstruct S { int x; u32 o; }; struct T { int x[2]; S s; }; struct H { u32 n; u32 o; }; struct E { int v; int y[4]; };\nint f(T* t, u32 i) { %s }'%b for b in ('S* s = &t->s; char* b = fn_00b2efc0(s); H* h = (H*)(b + s->o); if (i < h->n) { E* e = (E*)(b + h->o); return e[i].v != 0; } return 0;','S* s = &t->s; char* b = fn_00b2efc0(s); H* h = (H*)(b + s->o); int r = 0; if (h->n > i) r = ((E*)(b + h->o))[i].v != 0; return r;','S* s = &t->s; char* b = fn_00b2efc0(s); H* h = (H*)(b + s->o); if (i >= h->n) return 0; return ((E*)(b + h->o))[i].v > 0;')])
if __name__=='__main__': main()
