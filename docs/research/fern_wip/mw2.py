import mw1; from mw1 import *
G1={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
C('00b84fa0','Ph',*['void f(u8* t) { %s }'%b for b in [h%(l) for h in ('for (int i = 0; ; i += 2, t += 128) { %s if (i == 14) break; }','int i = 0; while (1) { %s if (i == 14) break; i += 2; t += 128; }','int i = 0; do { %s if (i == 14) return; i += 2; t += 128; } while (1);') for l in ('for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8 x = t[64 + j * 4 + k]; t[64 + j * 4 + k] = t[32 + j * 4 + k]; t[32 + j * 4 + k] = x; } }','u8* a = t + 64; u8* b = t + 32; for (int j = 0; j < 8; j++) { for (int k = 0; k < 4; k++) { u8 x = a[k]; a[k] = b[k]; b[k] = x; } a += 4; b += 4; }')]])
for a in ('00b2f3c0','00b2f4a0'):
  F[a]=[]
  for k,s in G1[a]:
    for i,g in enumerate(('G g;','extern "C" char lbl_G[]; \n#define g (*(G*)lbl_G)','static G& gr() { static G g_; return g_; }\n#define g gr()','extern G g __asm__("lbl_G"); static inline G& gr() { return g; }\n#define g gr()')):
      F[a].append((k+'g%d'%i,s.replace('extern G g __asm__("lbl_G");',g)))
P=[]
for e in ('if (a && b) return fn_00bc97a0(a, b) == 0; return a == b;','if (!a || !b) return a == b; return fn_00bc97a0(a, b) == 0;','if (a == 0) return b == 0; return b && !fn_00bc97a0(a, b);'):
 for vv in ('t->v.','v->'):
  for l in ('for (N** i = v.d, **e = v.d + v.n; i != e; ++i) { r = (*i)->fd(s); if (r) break; }','N** i = v.d; N** e = v.d + v.n; while (i != e) { r = (*i++)->fd(s); if (r) break; }','N** i = v.d; N** e = v.d + v.n; while (i != e && !r) { r = (*i++)->fd(s); }','N** i = v.d; N** e = v.d + v.n; if (i != e) { do { N* n = *i++; r = n->fd(s); if (r) break; } while (i != e); }'):
   for sh in ('N* r = t; if (!eq(t->nm, s)) { r = 0; %s } return r;','if (eq(t->nm, s)) return t; N* r = 0; %s return r;'):
    P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { %s }\nstruct N; struct V { int x; u32 n; N** d; };\nstruct N { %s virtual N* fd(const char* s); int x[2]; const char* nm; int y[52]; V v; };\nN* f(N* t, const char* s) { %s }'%(e,' '.join('virtual void v%d();'%i for i in range(9)),sh%(('V* v = &t->v; ' if '->' in vv and vv[0]=='v' else '')+l.replace('v.',vv))))
C('00b69814','P1NPKc',*P)
C('00b63da8','PKh',*['u32 f(const u8* s) { %s }'%b for b in ('u32 c = 0xffffffff; if (s) { while (*s) { u32 v = (c ^ *s) & 0xff; for (int i = 0; i < 8; i++) v = (v & 1) ? (v >> 1) ^ 0xedb88320 : v >> 1; c = v ^ (c >> 8); s++; } } return c;','if (!s) return 0xffffffff; u32 c = 0xffffffff; for (; *s; s++) { u32 v = (u8)(c ^ *s); for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); } return c;','u32 c = 0xffffffff; if (s != 0) for (; *s; s++) { u32 v = (u8)(c ^ *s); for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); } return c;','u32 c = 0xffffffff; while (s && *s) { u32 v = (u8)(c ^ *s); for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); s++; } return c;')])
P=[]
for s,ex in (('const u8* s = (const u8*)s_;',''),):
  P=['u32 f(const char* s) { u32 c = 0xffffffff; %s return c; }'%b for b in ('if (s) { while (*s) { u32 v = (c ^ (u8)*s) & 0xff; for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); s++; } }','if (s) { u8 k; while ((k = *s) != 0) { u32 v = (c ^ k) & 0xff; for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); s++; } }','if (s) { const u8* p = (const u8*)s; while (*p) { u32 v = (c ^ *p) & 0xff; for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); p++; } }')]
C('00b63da8','PKc',*P)
F['00b63c9c']=[(k,s.replace('(char*)t + t->s52 + t->o16',r)) for k,s in G1['00b63c9c'] for r in ('t->s52 + (char*)t + t->o16','((u32)t + t->s52) + t->o16','(t->s52 + (u32)t) + t->o16')]
P=[]
for eq in ('a && b ? fn_00bc97a0(a, b) == 0 : a == b','a && !fn_00bc97a0(a, b)'):
 for fd in ('int n = v->n; E* d = v->d; for (int i = 0; i != n; i++) if (eq(d[i].s, s)) return i; return -1;','int n = v->n; if (n) { E* d = v->d; for (int i = 0; i != n; ++i) if (eq(d[i].s, s)) return i; } return -1;'):
  for r in ('int i = fd(&t->v, "x"); return i == -1 ? R(0) : R(i);','if (t->v.n == 0) return R(0); int i = fd(&t->v, "x"); return i != -1 ? R(i) : R(0);','if (t->v.n == 0) return R(0); int i = fd(&t->v, "x"); if (i == -1) return R(0); return R(i);','if (t->v.n == 0) return R(0); int i = fd(&t->v, "x"); if (i == -1) i = 0; return R(i);'):
   for rr in ('~R() {}','R(const R& o) : i(o.i) {}'):
    P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstatic inline bool eq(const char* a, const char* b) { return %s; }\nstruct E { int x; const char* s; int y[3]; }; struct V { int x; int n; E* d; }; struct T { int x[4]; V v; };\nstruct R { int i; R(int j) : i(j) {} %s };\nstatic inline int fd(V* v, const char* s) { %s }\nR f(T* t) { %s }'%(eq,rr,fd,r))
C('00b2168c','P1T',*P)
D='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }\n'
P=[]
for sg in ('int r = fn_0105af08(t->m2, 0); if (r) fn_00bcc1d0("a", r); if (t->k == 0) %s t->k--; r = fn_0105b268(t->c); if (r) fn_00bcc1d0("b", r); r = fn_0105af28(t->m2); if (r) fn_00bcc1d0("c", r);'%TRAP,'int* m = t->m2; int r = fn_0105af08(m, 0); if (r) fn_00bcc1d0("a", r); if (t->k == 0) %s t->k--; r = fn_0105b268(t->c); if (r) fn_00bcc1d0("b", r); r = fn_0105af28(m); if (r) fn_00bcc1d0("c", r);'%TRAP):
 for cl in ('static inline void dn(T* t) { %s }\nstatic inline void nx(T* t) { fn_0105af08(t->m, 0); t->i = (t->i + 1) %% t->n; fn_0105af28(t->m); }\nvoid f(T* t) { nx(t); dn(t); }',):
   P.append(D+'struct T { u32 n; int x[5]; u32 i; int z; int m[6]; int m2[8]; int c[2]; int k; };\n'+cl%sg)
P.append(D+'struct Mx { int m[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } inline void l2() { int r = fn_0105af08(this, 0); if (r) fn_00bcc1d0("a", r); } inline void u2() { int r = fn_0105af28(this); if (r) fn_00bcc1d0("c", r); } }; struct T { u32 n; int x[5]; u32 i; int z; Mx m; Mx m2; int zz[2]; int c[2]; int k; inline void cs() { int r = fn_0105b268(c); if (r) fn_00bcc1d0("b", r); } inline void dn() { m2.l2(); if (k == 0) %s k--; cs(); m2.u2(); } };\nvoid f(T* t) { t->m.lk(); t->i = (t->i + 1) %% t->n; t->m.ul(); t->dn(); }'%TRAP)
C('00b3374c','P1T',*P)
F['00b2e4dc']=[(k+str(i),s.replace('fn_0105af08(g.m, 0)','g.m.lk()').replace('fn_0105af28(g.m)','g.m.ul()').replace('int m[6];','Mx m;').replace('struct G {','struct Mx { int m[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } }; struct G {').replace('if (g.c > g.d) g.d = g.c;',b).replace('if (k > g.d) g.d = k;',b.replace('g.c','k'))) for k,s in G1['00b2e4dc'] for i,b in enumerate(('if (g.d < g.c) g.d = g.c;','g.d = g.c > g.d ? g.c : g.d;','g.d = g.d < g.c ? g.c : g.d;','if (!(g.c <= g.d)) g.d = g.c;'))]
F['00b07594']=[(k+str(i),s.replace('P1TPv','P1TPvy').replace('void* h) {','void* h, unsigned long long g) {').replace('int z[3]; void* h;','unsigned long long g; void* h;').replace('t->h = h;',b)) for k,s in G1['00b07594'] for i,b in enumerate(('t->h = h; t->g = g;','t->g = g; t->h = h;'))]
F['00b7e100']=[(k,s.replace('H h(fn_00b7bf50(a, b)); r->h = h; *o = r;',b)) for k,s in G1['00b7e100'] for b in ('{ H h(fn_00b7bf50(a, b)); r->h = h; } *o = r;','r->h = fn_00b7bf50(a, b); *o = r;')]
if __name__=='__main__': main()
