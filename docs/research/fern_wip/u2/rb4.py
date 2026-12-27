import os,re,itertools,random
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct E { u16 t; u32 a, b; };
struct Tm { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60; E e[5]; };
struct Vo { char* m_0; char* m_4; char* m_8; u32 m_12; E m_16; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + b + i; }
static inline void st(Vo* o, char* b, char* v, char* i, u32 n, const E& e) { o->m_0 = b; o->m_4 = v; o->m_8 = i; o->m_12 = n; o->m_16 = e; }
static inline void sr(Vo* o, char* b, char* v, char* i, u32 n, const E* e) { o->m_16 = *e; o->m_12 = n; o->m_0 = b; o->m_8 = i; o->m_4 = v; }
static inline void sp(Vo* o, char* b, char* v, char* i, u32 n, const E* e) { o->m_12 = n; o->m_16 = *e; o->m_4 = v; o->m_8 = i; o->m_0 = b; }
struct Vq : Vo { Vq(char* b, char* v, char* i, u32 n, const E& e) { m_0 = b; m_4 = v; m_8 = i; m_12 = n; m_16 = e; } };
'''
V=[]
BS=['char* b = (char*)t + t->m_16; ']
for f in ('st(o, %s, %s, %s, t->m_36, t->e[0]);','sr(o, %s, %s, %s, t->m_36, &t->e[0]);','sp(o, %s, %s, %s, t->m_36, &t->e[0]);','const E& e = t->e[0]; st(o, %s, %s, %s, t->m_36, e);','const E* e = &t->e[0]; sr(o, %s, %s, %s, t->m_36, e);','const E* e = &t->e[0]; sp(o, %s, %s, %s, t->m_36, e);','*o = Vq(%s, %s, %s, t->m_36, t->e[0]);','E e = t->e[0]; st(o, %s, %s, %s, t->m_36, e);','E e = t->e[0]; sp(o, %s, %s, %s, t->m_36, &e);','u32 n = t->m_36; const E* e = &t->e[0]; sp(o, %s, %s, %s, n, e);'):
 for a in (('b','b + t->m_48','b + t->m_32'),('(char*)t + t->m_16','(char*)t + t->m_16 + t->m_48','(char*)t + t->m_16 + t->m_32'),('f3(t, 0, t->m_16)','f4(t, t->m_16, t->m_48)','f4(t, t->m_16, t->m_32)'),('(char*)((u32)t + t->m_16)','(char*)((u32)t + t->m_16 + t->m_48)','(char*)((u32)t + t->m_16 + t->m_32)')):
  V.append(h+'void f(const Tm* t, Vo* o) { '+(BS[0] if a[0]=='b' else '')+f%a+' }\n// as ._Z1fPK2TmP2Vo 00b5b10c\n')
  if f[0]!='*': V.append(h.replace('E m_16; };','E m_16; Vo() {} };').replace('u32 a, b; };','u32 a, b; };',1)+'void f(const Tm* t, Vo* o) { '+(BS[0] if a[0]=='b' else '')+f%a+' }\n// as ._Z1fPK2TmP2Vo 00b5b10c\n')
r,D=bat.score('00b5b10c',V,fl=['-O2']); print(r); go('00b5b10c',V)
