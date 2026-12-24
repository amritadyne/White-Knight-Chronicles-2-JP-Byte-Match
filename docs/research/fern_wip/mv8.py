import mv7; from mv7 import *
G7={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
C('00b26e04','P1TPcP1Xj',*[SA+TC%('00b26bd0','u32 a, int k, void* b, void* c','"r"(a), "r"(k), "r"(b), "r"(c)')+'struct T { u8 a, b, k; int x[3]; u32 o; }; struct X;\nvoid f(T* t, char* a, X* x, u32 y) { %s }'%b for b in ('char* p = a + t->o; switch (t->k) { default: %s return; case 5: fn_00b26bd0(y, 3, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 12: case 17: fn_00b26bd0(y, 1, p, x); break; }'%TRAP,'char* p = a + t->o; switch (t->k) { case 5: fn_00b26bd0(y, 3, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 12: case 17: fn_00b26bd0(y, 1, p, x); break; default: %s }'%TRAP)])
P1='struct Pr { u32 a, b; Pr() : a(0), b(0) {} };'
prs=('struct Pr { u32 a, b; Pr() { b = 0; a = 0; } };','struct Pr { u32 a, b; Pr() { a = b = 0; } };','struct Pr { void *a; u32 b; Pr() : a(0), b(0) {} };','struct Pr { void *a; u32 b; Pr() { b = 0; a = 0; } };')
for ad in ('00b0d338','00b0d7a8','00b0d3e8','00b0d4c4'):
  src=G7[ad]
  F[ad]=[]
  for k,s in src:
    for i,p in enumerate(prs):
      F[ad].append((k+'p%d'%i,s.replace(P1,p)))
      F[ad].append((k+'q%d'%i,s.replace(P1,P1+'\n'+p.replace('Pr','Pq')).replace('Pr c;','Pq c;')))
      if 'float f[4]' in s: F[ad].append((k+'t%d'%i,s.replace(P1,p).replace('Tr() : a(0), b(0), c(0) {}','Tr() { a = 0; b = 0; c = 0; }')))
for a,o in (('00b20f0c',10),('00b212f8',7)):
 P=[]
 for e in ('if (s) { if (q && !fn_00bc97a0(q, s)) RR } else if (!q) RR','if (!s) { if (!q) RR } else if (q && !fn_00bc97a0(q, s)) RR','if (q ? (s && !fn_00bc97a0(q, s)) : !s) RR'):
  for l in ('do { N* n = *i; ++i; const char* q = n->s; %s } while (i != e);','do { N* n = *i++; const char* q = n->s; %s } while (e != i);','do { N* n = *i; ++i; const char* q = n->s; %s } while (!(i == e));','do { N* n = *i; ++i; const char* q = n->s; %s if (i == e) break; } while (1);'):
   for wr in ('if (i != e) { %s } return 0;','if (i == e) return 0; %s return 0;','N* r = 0; if (i != e) { %s } return r;','N* r; if (i != e) { %s } r = 0; out: return r;'):
    rr='{ r = n; goto out; }' if 'out:' in wr else '{ r = n; break; }' if 'N* r' in wr else 'return n;'
    P.append('extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; }; struct T { int x[%d]; V v; };\nN* f(T* t, const char* s) { V* v = &t->v; N** i = v->d; N** e = v->d + v->n; %s }'%(o,wr%(l%e).replace('RR',rr)))
 C(a,'P1TPKc',*P)
RAW=[('struct G { int z; char r[1920]; inline E* at(u32 i) { return (E*)r + i; } };','g.at(i)'),('struct G { int z; char r[1920]; inline E* at(u32 i) { return &((E*)r)[i]; } };','g.at(i)'),('struct G { int z; int r[480]; inline E* b() { return (E*)r; } inline E* at(u32 i) { return b() + i; } };','g.at(i)'),('struct G { int z; int r[480]; inline E& operator[](u32 i) { return ((E*)(void*)&r[0])[i]; } };','&g[i]'),('struct R { int r[480]; inline E& operator[](u32 i) { return ((E*)this)[i]; } }; struct G { int z; R r; };','&g.r[i]'),('struct R { E r[32]; inline E& operator[](u32 i) { return r[i]; } }; struct G { int z; R r; };','&g.r[i]')]
P=[]
for r,q in RAW:
  P.append(SA+TC%('00b2ebd4','void* e, u32 a, u32 b, u32 c','"r"(e), "r"(a), "r"(b), "r"(c)')+CK+'struct E { int x[8]; int u; int y[6]; }; %s extern G g __asm__("lbl_G");\nvoid f(u32 a, u32 i, u32 m, u32 n) { CK(i <= 31); E* e = %s; CK(e->u == 0); CK(n == 0 || (n & 0xfffff) == 0); CK(!(m == 3 && n != 0)); fn_00b2ebd4(e, a << 20, m, n); }'%(r,q))
C('00b2ee00','jjjj',*P)
P=[]
for r,q in RAW:
 for b in ('u32 k = e->f48; o->a = e->f40; o->b = e->f32; e->b52 = true; o->c = o->d = e->f44; o->e = k; if (k == 2) o->d = o->c | 0x80000000;','o->a = e->f40; o->e = e->f48; o->b = e->f32; o->c = o->d = e->f44; e->b52 = true; if (o->e == 2) o->d |= 0x80000000;','o->a = e->f40; u32 k = e->f48; u32 d = e->f44; u32 b = e->f32; e->b52 = true; o->b = b; o->d = d; o->c = d; o->e = k; if (k == 2) o->d = d | 0x80000000;','o->a = e->f40; o->b = e->f32; u32 k = e->f48; u32 d = e->f44; o->d = o->c = d; o->e = k; e->b52 = true; if (k == 2) o->d = d | 0x80000000;'):
   P.append('extern "C" int fn_00b31d50(void*);\n'+CK+'struct E { int x[8]; u32 f32; int y; u32 f40, f44, f48; bool b52; int z; }; %s extern G g __asm__("lbl_G");\nstruct O { u32 a, b, c, d, e; };\nvoid f(u32 i, O* o) { CK(i <= 31); E* e = %s; CK(!fn_00b31d50(e)); %s }'%(r,q,b))
C('00b2e754','jP1O',*P)
F['00afffd0']=[(k,s.replace('int x[3]; Q q','int x[7]; Q q')) for k,s in G7['00afffd0']]
for a,q,s,ini in (('00b6bb54',7,32,None),('00b6bc08',15,48,None)):
 P=[]
 N=[('struct N { u32 f0; N* f4; u32 f8, f12, f16, f20, f24, f28;','struct H { N* n; };','int y[5];','f4','','f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0;','f24 = 0; f0 = 0; f4 = 0; f12 = 0; f8 = 0; f16 = 0; f20 = 0; f28 = 0;'),('struct N { u32 f0, f4, f8, f12, f16, f20, f24, f28, f32; N* f36; u32 f40, f44;','struct H { int x[8]; N* n; };','int y[2]; N* l; int z[2];','f36','if (!t->l) t->l = n;','f0 = 1; f44 = 0; f36 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f40 = 0;','f0 = 1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f36 = 0; f40 = 0; f44 = 0;')][q>7]
 for ini in N[5:]:
  for al in ('if (!c) c = b; char* a = (char*)(((u32)c + %d) & ~%d); c = a + %d; return (N*)a;'%(q,q,s),'char* o = c; if (!o) { o = b; c = o; } char* a = (char*)(((u32)o + %d) & ~%d); c = a + %d; return (N*)a;'%(q,q,s),'if (!c) c = b; c = (char*)(((u32)c + %d) & ~%d); char* a = c; c += %d; return (N*)a;'%(q,q,s)):
   for h in ('if (h) { if (h->n) { N* o = h->n; h->n = n; n->%s = o; } else h->n = n; }'%N[3],'if (h) { if (h->n) n->%s = h->n; h->n = n; }'%N[3]):
    P.append(N[0]+' inline void in() { %s } }; %s struct T { int x[4]; char* b; %s char* c; inline N* al() { %s } };\nN* f(T* t, H* h) { N* n = t->al(); n->in(); %s %s return n; }'%(ini,N[1],N[2],al,h,N[4]))
 C(a,'P1TP1H',*P)
P=[]
for w in WV+['p += 2; p[-1] = b; p[-2] = a;','p[1] = b; p[0] = a; p += 2;','u32* q = p; p += 2; q[1] = b; q[0] = a;','struct D { u32 a, b; }; D* q = (D*)p; p = (u32*)(q + 1); q->b = b; q->a = a;']:
 for v in ('*(V4*)p = *(const V4*)s; p += 4;','__builtin_memcpy(p, s, 16); p += 4;','p += 4; *(V4*)(p - 4) = *(const V4*)s;'):
   P.append('struct V4 { u32 a[4]; }; struct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } inline void v4(const void* s) { %s } }; struct M { int x[2]; Cb b; }; struct C { int x[2]; M* m; }; struct T { char x[3488]; u32 a[4]; u32 b[4]; };\nvoid f(T* t, C* c) { Cb* b = &c->m->b; b->w(0x141efc, 0); b->v4(t->a); b->w(0x141efc, 0); b->v4(t->b); }'%(w,v))
C('00b415c8','P1TP1C',*P)
if __name__=='__main__': main()
