import os,re,itertools,random
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct E { u16 t; UA a, b; };
struct Tm { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60; E e[5]; const E* at(int i) const { return e + i; } const E& ar(int i) const { return e[i]; } };
template <int N> struct Vo { char* m_0; char* m_4; char* m_8; u32 m_12; u16 t[N]; u32 a[N]; u32 b[N]; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
template <int N> static inline void s1(Vo<N>* o, int i, const E* e) { o->t[i] = e->t; o->a[i] = e->a; o->b[i] = e->b; }
template <int N> static inline void s2(Vo<N>* o, int i, const E& e) { o->t[i] = e.t; o->a[i] = e.a; o->b[i] = e.b; }
template <int N> static inline void s3(Vo<N>* o, int i, const Tm* t, int j) { const E* e = t->at(j); o->t[i] = e->t; o->a[i] = e->a; o->b[i] = e->b; }
template <int N> static inline void s4(Vo<N>* o, int i, E e) { o->t[i] = e.t; o->a[i] = e.a; o->b[i] = e.b; }
template <int N> static inline void s5(Vo<N>* o, int i, u32 p) { const E* e = (const E*)p; o->t[i] = e->t; o->a[i] = e->a; o->b[i] = e->b; }
template <int N> static inline void hd(Vo<N>* o, char* b, char* v, char* i, u32 n) { o->m_0 = b; o->m_4 = v; o->m_8 = i; o->m_12 = n; }
template <int N> static inline void he(Vo<N>* o, char* b, u32 v, u32 i, u32 n) { o->m_0 = b; o->m_4 = b + v; o->m_8 = b + i; o->m_12 = n; }
'''
V=[]
for ua in ('u32','int','float'):
 for s in ('s1(o, 0, t->at(0));','s1(o, 0, &t->e[0]);','s2(o, 0, t->ar(0));','s2(o, 0, t->e[0]);','s3(o, 0, t, 0);','s4(o, 0, t->e[0]);','s5(o, 0, (u32)&t->e[0]);','s5(o, 0, (u32)t + 64);','E e = t->e[0]; s2(o, 0, e);','const E* e = t->e; o->t[0] = e->t; o->a[0] = e->a; o->b[0] = e->b;','for (int i = 0; i < 1; i++) s1(o, i, t->at(i));'):
  for hh in ('he(o, (char*)t + t->m_16, t->m_48, t->m_32, t->m_36);','hd(o, (char*)t + t->m_16, (char*)t + t->m_16 + t->m_48, (char*)t + t->m_16 + t->m_32, t->m_36);','char* b = (char*)t + t->m_16; o->m_12 = t->m_36; o->m_4 = b + t->m_48; o->m_8 = b + t->m_32; o->m_0 = b;','char* b = (char*)t + t->m_16; o->m_0 = b; o->m_8 = b + t->m_32; o->m_4 = b + t->m_48; o->m_12 = t->m_36;'):
   for od in (0,1):
    V.append(h.replace('UA',ua)+'void f(const Tm* t, Vo<1>* o) { '+(hh+' '+s if od else s+' '+hh)+' }\n// as ._Z1fPK2TmP2VoILi1EE 00b5b10c\n')
r,D=bat.score('00b5b10c',V,fl=['-O2']); print(r); go('00b5b10c',V)
