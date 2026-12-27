s=open(__import__('os').environ['S']+'/u2/rb5.py').read(); exec(s[:s.index("V=[]\nfor ua")])
import collections
V=[];N=[]
SL=['for (int i = 0; i < 1; i++) { const E& e = t->e[i]; o->t[i] = e.t; o->a[i] = e.a; o->b[i] = e.b; }','for (u32 i = 0; i < 1; i++) { const E* e = &t->e[i]; o->t[i] = e->t; o->a[i] = e->a; o->b[i] = e->b; }','const E* e = t->e; for (u32 i = 0; i < 1; i++, e++) { o->t[i] = e->t; o->a[i] = e->a; o->b[i] = e->b; }','for (u32 i = 0; i < 1; i++) s1(o, i, t->at(i));','for (u32 i = 0; i < 1; i++) s4(o, i, t->e[i]);','for (u32 i = 0; i < 1; i++) { o->t[i] = t->e[i].t; o->a[i] = t->e[i].a; o->b[i] = t->e[i].b; }','s1(o, 0, t->at(0));','s5(o, 0, (u32)t + 64);','s1(o, 0, (const E*)((const char*)t + 64));','s1(o, 0, (const E*)f3(t, 64, 0));','s1(o, 0, (const E*)f3(t, 0, 64));','const volatile E* e = &t->e[0]; o->t[0] = e->t; o->a[0] = e->a; o->b[0] = e->b;','const E* volatile_e = t->e; __asm__("" : "+r"(volatile_e)); s1(o, 0, volatile_e);','u32 p[1]; p[0] = (u32)&t->e[0]; s5(o, 0, p[0]);','const E* p[1]; p[0] = &t->e[0]; s1(o, 0, p[0]);','const E* p[1] = { &t->e[0] }; for (int i = 0; i < 1; i++) s1(o, i, p[i]);']
for s in SL:
  for hh in ('he(o, (char*)t + t->m_16, t->m_48, t->m_32, t->m_36);','char* b = (char*)t + t->m_16; o->m_12 = t->m_36; o->m_4 = b + t->m_48; o->m_8 = b + t->m_32; o->m_0 = b;'):
   for od in (0,1):
    V.append(h.replace('UA','u32')+'void f(const Tm* t, Vo<1>* o) { '+(hh+' '+s if od else s+' '+hh)+' }\n// as ._Z1fPK2TmP2VoILi1EE 00b5b10c\n'); N.append(s[:60])
for fl in (['-O2'],['-O3']):
  r,D=bat.score('00b5b10c',V,fl=fl); print(fl,r); k=r.index(min(r)); print(N[k]); bat.show('00b5b10c',D[k],500)
