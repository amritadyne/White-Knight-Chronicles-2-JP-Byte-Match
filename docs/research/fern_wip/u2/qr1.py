exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
a='00b5b10c'; h='#include "wkc2.h"\nstruct E { u16 t; u32 a, b; }; struct Sr { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36; char x[8]; u32 m_48; char w[12]; E e[8]; };\nstruct Ou { u32 m_0, m_4, m_8, m_12; u16 h[1]; u32 a[1], b[1]; };\n'
V=[]
for q in ('u32 q = (u32)s + s->m_16; u32 v = q + s->m_48; u32 w = q + s->m_32;','char* q = (char*)s + s->m_16; char* v = q + s->m_48; char* w = q + s->m_32;'):
  P=re.findall(r'(?:u32|char\*) [qvw] =[^;]*;',q)
  c='u32 c = s->m_36;'; e='const E* e = &s->e[0];'; e2=e+' u16 t = e->t;'
  for pre in ([c]+P+[e],P+[c,e],[e,c]+P,P+[e],[e]+P,[c]+P+[e2],P+[c,e2],[e2,c]+P,P+[e2]):
   for st in itertools.permutations(('o->m_12 = C;','o->h[0] = T; o->a[0] = e->a; o->b[0] = e->b;','o->m_4 = (u32)v; o->m_8 = (u32)w; o->m_0 = (u32)q;')):
    for alt in (0,1):
     b=' '.join(pre)+' '+' '.join(st); b=b.replace('= C;','= c;' if 'u32 c ' in b else '= s->m_36;').replace('= T;','= t;' if 'u16 t' in b else '= e->t;')
     if alt: b=b.replace('o->m_4 = (u32)v; o->m_8 = (u32)w; o->m_0 = (u32)q;','o->m_0 = (u32)q; o->m_4 = (u32)v; o->m_8 = (u32)w;')
     V.append(h+'void f(Sr* s, Ou* o) { %s }\n// as ._Z1fP2SrP2Ou %s\n'%(b,a))
     if alt==0:
      for x in ('static inline void ini(Ou* o, u32 q, u32 v, u32 w, u32 c, const E* e) { o->m_0 = q; o->m_4 = v; o->m_8 = w; o->m_12 = c; o->h[0] = e->t; o->a[0] = e->a; o->b[0] = e->b; }\n','static inline void ini(Ou* o, u32 q, u32 v, u32 w, u32 c, const E& e) { o->m_12 = c; o->h[0] = e.t; o->a[0] = e.a; o->b[0] = e.b; o->m_4 = v; o->m_8 = w; o->m_0 = q; }\n'):
       V.append(h+x+'void f(Sr* s, Ou* o) { u32 q = (u32)s + s->m_16; ini(o, q, q + s->m_48, q + s->m_32, s->m_36, %ss->e[0]); }\n// as ._Z1fP2SrP2Ou %s\n'%('&' if 'E* e' in x else '',a))
# struct copies
go(a,V,'u2_%s.cpp'%a)
