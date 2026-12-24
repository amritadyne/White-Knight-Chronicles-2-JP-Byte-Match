import mv9; from mv9 import *
G9={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
C('00b84fa0','Ph',*['void f(u8* t) { %s }'%b for b in ('for (int i = 0; i < 16; i += 2) { for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8* a = &t[(i + 1) * 64 + j * 4 + k]; u8* b = &t[i * 64 + 32 + j * 4 + k]; u8 x = *a; *a = *b; *b = x; } } }'.replace('(i + 1) * 64','i * 64 + 64'),'for (int i = 0; i < 16; i += 2) { u8* p = t + i * 64; for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8 x = p[64 + j * 4 + k]; p[64 + j * 4 + k] = p[32 + j * 4 + k]; p[32 + j * 4 + k] = x; } } }','for (int i = 0; i < 16; i += 2, t += 128) { for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8 x = t[64 + j * 4 + k]; t[64 + j * 4 + k] = t[32 + j * 4 + k]; t[32 + j * 4 + k] = x; } } }','for (int i = 0; i < 16; i += 2, t += 128) { u8* a = t + 64; u8* b = t + 32; for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8 x = a[k]; a[k] = b[k]; b[k] = x; } a += 4; b += 4; } }','for (int i = 0; i < 16; i += 2) { for (int j = 0; j < 8; j++) { u8* a = t + i * 64 + 64 + j * 4; u8* b = t + i * 64 + 32 + j * 4; u8 x; x = a[0]; a[0] = b[0]; b[0] = x; x = a[1]; a[1] = b[1]; b[1] = x; x = a[2]; a[2] = b[2]; b[2] = x; x = a[3]; a[3] = b[3]; b[3] = x; } }')])
CX='struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); }; extern Cx* g __asm__("lbl_G");\n'
W1=['u32* q = c->c; q[0] = m; q[1] = v; c->c += 2;','u32* q = c->c; q[0] = m; q[1] = v; q += 2; c->c = q;','c->c[0] = m; c->c[1] = v; c->c += 2;','u32* q = c->c; q[1] = v; q[0] = m; c->c = q + 2;']
C('00b79a40','v',*[CX+'static inline void w(Cx* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } %s }\nvoid f() { w(g, 0x417c8, 1); w(g, 0x417cc, 1); }'%w for w in W1])
P=[]
for w in ('c->c[0] = 0x41d6c; c->c[1] = i << 4; c->c += 2; c->c[0] = 0x41d70; c->c[1] = sw(v); c->c += 2;','u32* q = c->c; q[0] = 0x41d6c; q[1] = i << 4; q += 2; q[0] = 0x41d70; q[1] = sw(v); q += 2; c->c = q;'):
 for b in ('u32 v = ++t->v; wr(g, 72, v);','wr(g, 72, ++t->v);'):
  P.append(CX+'extern "C" void fn_00ae33f8(Cx*);\nstruct T { int x[12]; u32 v; bool k; };\nstatic inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16); }\nstatic inline void wr(Cx* c, u8 i, u32 v) { if (c->c + 4 > c->e) { if (c->cb(c, 4) != 0) return; } %s }\nvoid f(T* t) { %s fn_00ae33f8(g); t->k = true; }'%(w,b))
C('00b796a4','P1T',*P)
OS='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void fn_00c6b7a8(void*); }\nextern int co __asm__("lbl_co");\n'
P=[]
for lk in ('int r = fn_0105af08(this, 0); if (r) fn_00c6b7a8(fn_00c6d290(fn_00c61740(&co, "a"), r));','int r = fn_0105af08(this, 0); if (r != 0) { fn_00c61740(&co, "a"); fn_00c6d290(&co, r); fn_00c6b7a8(&co); }'):
 for ul in ('if (fn_0105af28(this)) fn_00c6b7a8(fn_00c61740(&co, "b"));','int r = fn_0105af28(this); if (r != 0) fn_00c6b7a8(fn_00c61740(&co, "b"));'):
  for b in ('fn_00bcdf70(g, 64, t->k); fn_00bce120(g, 64, t->k); fn_00ae3450(g, t->k); t->k++;',):
   P.append(OS+'extern "C" { void fn_00bcdf70(void*, u32, u32); void fn_00bce120(void*, u32, u32); void fn_00ae3450(void*, u32); }\nextern void* g __asm__("lbl_G"); struct Mx { int x[6]; inline void lk() { %s } inline void ul() { %s } }; struct T { int x[9]; u32 k; int y[194]; Mx m; };\nvoid f(T* t) { t->m.lk(); %s t->m.ul(); }'%(lk,ul,b))
C('00b7b438','P1T',*P)
D='extern "C" { void fn_0105af08(void*, unsigned long long); int fn_00b31d50(u32); void fn_00bcdc80(const char*); void fn_00b3227c(void*); void fn_0105af28(void*); void fn_0105b108(void*); void fn_0105b068(void*); }\nstruct T { int x[4]; u32 rc; int y[6]; u32 k; };\nstruct Mx { int l; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } }; struct G { char x[1864]; Mx m; %s }; %s\nstatic inline void CK(bool b, const char* s) { if (!b) { fn_00bcdc80(s); '+TRAP+' } }\n'
P=[];Q=[]
for ex in ('extern G g __asm__("lbl_G");','extern G* gp __asm__("lbl_G");\n#define g (*gp)')[:1]:
 for fr in ('m.lk(); CK(fn_00b31d50(t->k), "x"); fn_00b3227c(t); m.ul();','m.lk(); if (!fn_00b31d50(t->k)) { fn_00bcdc80("x"); %s } fn_00b3227c(t); m.ul();'%TRAP,'fn_0105af08(&m, 0); CK(fn_00b31d50(t->k), "x"); fn_00b3227c(t); fn_0105af28(&m);'):
  DD=D%('inline void fr(T* t) { %s }'%fr,ex)
  P.append(DD+'void f(T* t) { g.fr(t); }')
  P.append(DD+'static inline void ff(T* t) { g.fr(t); }\nvoid f(T* t) { ff(t); }')
  P.append(DD+'inline void frr(G* p, T* t) { p->fr(t); }\nvoid f(T* t) { G* p = &g; frr(p, t); }')
  for r in ('u32 n = t->rc - 1; t->rc = n;','u32 n = --t->rc;'):
   Q.append(DD+'void f(T* t) { fn_0105b108(&g); %s fn_0105b068(&g); if (n == 0) g.fr(t); }'%r)
   Q.append(DD+'void f(T* t) { G* p = &g; fn_0105b108(p); %s fn_0105b068(p); if (n == 0) p->fr(t); }'%r)
C('00b2f3c0','P1T',*P)
C('00b2f4a0','P1T',*Q)
P=[]
for e in ('if (a && b) return fn_00bc97a0(a, b) == 0; return a == b;','if (!a || !b) return a == b; return fn_00bc97a0(a, b) == 0;','if (a == 0) return b == 0; return b && !fn_00bc97a0(a, b);'):
 for l in ('for (N** i = v.d, **e = v.d + v.n; i != e; ++i) { N* r = (*i)->fd(s); if (r) return r; } return 0;','N* r = 0; for (N** i = v.d, **e = v.d + v.n; i != e; ++i) { r = (*i)->fd(s); if (r) break; } return r;','N** i = v.d; N** e = v.d + v.n; while (i != e) { N* r = (*i++)->fd(s); if (r) return r; } return 0;','N* r = 0; N** i = v.d; N** e = v.d + v.n; while (i != e && !r) { r = (*i++)->fd(s); } return r;','N** i = v.d; N** e = v.d + v.n; N* r = 0; while (i != e) { r = (*i++)->fd(s); if (r) break; } return r;'):
   P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { %s }\nstruct N; struct V { int x; u32 n; N** d; };\nstruct N { %s virtual N* fd(const char* s); int x[2]; const char* nm; int y[52]; V v; };\nN* f(N* t, const char* s) { if (eq(t->nm, s)) return t; %s }'%(e,' '.join('virtual void v%d();'%i for i in range(9)),l.replace('v.','t->v.').replace('return 0;','return 0;')))
C('00b69814','P1NPKc',*P)
C('00b63da8','PKc',*['u32 f(const char* s_) { const u8* s = (const u8*)s_; u32 c = 0xffffffff; %s return c; }'%b for b in ('if (s) { while (*s) { u32 v = (c ^ *s) & 0xff; for (int i = 0; i < 8; i++) v = (v & 1) ? (v >> 1) ^ 0xedb88320 : v >> 1; c = v ^ (c >> 8); s++; } }','if (s && *s) { do { u32 v = (c ^ *s) & 0xff; for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); s++; } while (*s); }','if (!s) return c; for (; *s; s++) { u32 v = (u8)(c ^ *s); for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); }','if (!s) return c; u8 k; while ((k = *s) != 0) { u32 v = (u8)(c ^ k); for (int i = 0; i < 8; i++) { u32 z = v & 1; v >>= 1; if (z) v ^= 0xedb88320; } c = v ^ (c >> 8); ++s; }','if (!s) return c; while (*s) { u32 v = (u8)(c ^ *s++); for (int i = 0; i < 8; i++) { u32 z = v & 1; v >>= 1; if (z) v ^= 0xedb88320; } c = v ^ (c >> 8); }')])
P=[]
for i in ('u16','u32','int'):
 for g_ in ('S* s = t->s52 ? (S*)((char*)t + t->s52 + t->o16) : 0; if (!s) return 0;','if (!t->s52) return 0; S* s = (S*)((char*)t + t->s52 + t->o16); if (!s) return 0;'):
  for r in ('int','u16'):
   P.append('extern "C" u32 fn_00b63da8(const char*);\nstruct S { int x[2]; u16 y, n; int z; u32 o; }; struct T { int x[4]; u32 o16; int y[8]; u32 s52; };\nstatic inline %s g(T* t, u32 h) { %s u32 n = s->n; u32* a = (u32*)((char*)t + s->o + t->o16); for (%s i = 0; i < s->n; i++) if (a[i] == h) return i; return s->n; }\nint f(T* t, const char* s) { return g(t, fn_00b63da8(s)); }'%(r,g_,i))
C('00b63c9c','P1TPKc',*P)
P=[]
for eq in ('a && b ? fn_00bc97a0(a, b) == 0 : a == b','a && !fn_00bc97a0(a, b)'):
 for r in ('int i = fd(&t->v, "x"); if (i == -1) return R(0); return R(i);','if (t->v.n == 0) return R(0); int i = fd(&t->v, "x"); return i != -1 ? R(i) : R(0);','if (t->v.n) { int i = fd(&t->v, "x"); if (i != -1) return R(i); } return R(0);'):
  P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { return %s; }\nstruct E { int x; const char* s; int y[3]; }; struct V { int x; int n; E* d; }; struct T { int x[4]; V v; };\nstruct R { int i; R(int j) : i(j) {} ~R() {} };\nstatic inline int fd(V* v, const char* s) { for (int i = 0; i < v->n; i++) if (eq(v->d[i].s, s)) return i; return -1; }\nR f(T* t) { %s }'%(eq,r))
  P.append(P[-1].replace('i < v->n','i != v->n').replace('struct V { int x; int n;','struct V { int x; int n;'))
C('00b2168c','P1T',*P)
D='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }\n'
P=[]
for ty in ('int','u32'):
 for sg in ('int r = fn_0105af08(m, 0); if (r) fn_00bcc1d0("a", r); if (n == 0) %s n--; r = fn_0105b268(c); if (r) fn_00bcc1d0("b", r); r = fn_0105af28(m); if (r) fn_00bcc1d0("c", r);'%TRAP,'int r = fn_0105af08(m, 0); if (r) fn_00bcc1d0("a", r); if (n == 0) %s --n; int s = fn_0105b268(c); if (s) fn_00bcc1d0("b", s); int q = fn_0105af28(m); if (q) fn_00bcc1d0("c", q);'%TRAP):
  for rr in ('i = (i + 1) % n;','i++; i %= n;'):
   P.append(D+'struct Sm { int m[8]; int c[2]; %s n; inline void dn() { %s } }; struct T { u32 n; int x[5]; u32 i; int z; int m[6]; Sm s; inline void nx() { fn_0105af08(m, 0); %s fn_0105af28(m); } };\nvoid f(T* t) { t->nx(); t->s.dn(); }'%(ty,sg,rr))
C('00b3374c 00b33864','P1T',*P)
D='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00bcdf30(u32, u32); }\n'+CK
P=[]
for up in ('g.b++; g.c += n; if (g.c > g.d) g.d = g.c;','g.c += n; g.b++; if (g.c > g.d) g.d = g.c;','u32 k = g.c + n; g.b++; g.c = k; if (k > g.d) g.d = k;'):
 for q in ('if (g.cb) return g.cb(n, a); return fn_00bcdf30(a, n);','return g.cb ? g.cb(n, a) : fn_00bcdf30(a, n);','if (!g.cb) return fn_00bcdf30(a, n); return g.cb(n, a);'):
  P.append(D+'struct G { u32 a, b, c, d; int x[2]; int m[6]; bool ok; void* (*cb)(u32, u32); }; extern G g __asm__("lbl_G");\nvoid* f(u32 n, u32 a) { CK(g.ok); fn_0105af08(g.m, 0); %s fn_0105af28(g.m); %s }'%(up,q))
C('00b2e4dc','jj',*P)
D='extern "C" { int fn_0105afe8(void*, void*); int fn_0105b1e8(void*, void*, void*); int fn_00bcc1d0(const char*, ...); int fn_0105af68(void*, void*, unsigned long long, int, u32, u64, const char*); void en() __asm__("fn_en"); }\n'.replace('u64','unsigned long long')
P=[]
for o in ('t->h = h; t->b49 = 0; t->b50 = 0; t->b48 = 0;','t->b48 = 0; t->b49 = 0; t->b50 = 0; t->h = h;','t->h = h; t->b48 = 0; t->b49 = 0; t->b50 = 0;'):
 for a in ('At a; a.p = 2; a.r = 32; a.n = 0;','At a = {2, 32}; a.n = 0;'):
  P.append(D+'struct At { u32 p, r; char n; int z; }; struct Ca { char n; int y[1]; }; struct T { unsigned long long id; int m[6]; int c1[2]; int c2[2]; bool b48, b49, b50; int z[3]; void* h; };\nvoid f(T* t, void* h) { %s %s int r = fn_0105afe8(t->m, &a); if (r) { fn_00bcc1d0("x", r); %s } Ca c; c.n = 0; fn_0105b1e8(t->c1, t->m, &c); fn_0105b1e8(t->c2, t->m, &c); fn_0105af68(t, (void*)en, (u32)t, 999, 0x20000, 1, "n"); }'%(o,a,TRAP))
C('00b07594','P1TPv',*P)
VS='typedef vector float vf;\n'+''.join('extern const vf c%d __asm__("lbl_c%d");\n'%(i,i) for i in range(1,8))
P=[]
for ini in ('u = c6; v = c1; w = (vf){0,0,0,0}; m[0] = c2; m[1] = c7; m[2] = c4; m[3] = c1;',):
 for iv in ('p.a = 0; p.b = 0; f24 = -1; f28 = 1; f32 = 0; f36 = 0;','f24 = -1; f28 = 1; f32 = 0; f36 = 0;'):
  P.append(VS+RB+PR+RO+'struct Mi : Ro { Mi() {} virtual void v0(); };\nstruct De : Mi { Pr p; int f24, f28, f32, f36; vf u, v, w; int z[16]; vf m[4]; virtual void v0(); De(); };\nDe::De() { %s %s }'%(iv,ini))
K('00b0d5a0 00b0d6a4','De','v',*P)
P=[]
H='extern "C" { void* fn_00bc8b30(u32); void fn_00bc8190(void*); }\ninline void* operator new(__SIZE_TYPE__ n) throw() { return fn_00bc8b30(n); }\ninline void operator delete(void* p) { fn_00bc8190(p); }\n'
for th in ('',):
 for as_ in ('if (this != &o) { rel(); p = o.p; if (p) p->rc++; }','if (&o != this) { rel(); p = o.p; if (p) ++p->rc; }'):
  P.append('extern "C" void* fn_00bc8b30(u32);\ninline void* operator new(__SIZE_TYPE__ n) { return fn_00bc8b30(n); }\nstruct O { int x[3]; int rc; }; struct H { O* p; void rel() __asm__("fn_00b89af8"); H() : p(0) {} H(O* q) : p(q) { if (p) p->rc++; } ~H() { rel(); } H& operator=(const H& o) { %s return *this; } };\nextern "C" O* fn_00b7bf50(void*, void*);\nstruct B { virtual ~B(); H h; B() {} };\nstruct T;\nint f(T* t, void* a, void* b, B** o) { B* r = new B; H h(fn_00b7bf50(a, b)); r->h = h; *o = r; return 0; }'%as_)
C('00b7e100','P1TPvS1_PP1B',*P)
if __name__=='__main__': main()
