import mw2; from mw2 import *
G2={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
def pure(s,m=0):
    return s.replace('extern "C" int fn_00bc97a0(const char*, const char*);',['extern "C" int fn_00bc97a0(const char*, const char*) __attribute__((pure));','extern "C" int strcmp(const char*, const char*) throw() __asm__("fn_00bc97a0");\n#define fn_00bc97a0 strcmp'][m])
for a in ('00b20f0c','00b212f8'): F[a]=[(k+'P%d'%m,pure(s,m)) for d in (mv7.F,G7,G8,G9) for k,s in d.get(a,[])[:] for m in (0,)][:170]
F['00b69814']=[(k+'P',pure(s)) for k,s in G2['00b69814']+G1['00b69814']]
F['00b2168c']=[(k+'P',pure(s)) for k,s in G2['00b2168c']+G1['00b2168c']]
P=[]
for b in ('b49','b50','b48'),('b48','b49','b50'),('b48','b50','b49'),('b50','b49','b48'),('b49','b48','b50'),('b50','b48','b49'):
 z=' '.join('t->%s = 0;'%x for x in b)
 for o in ('t->g = g; t->h = h; %s'%z,'%s t->h = h; t->g = g;'%z,'%s t->g = g; t->h = h;'%z,'t->h = h; %s t->g = g;'%z,'t->h = h; t->g = g; %s'%z):
  P.append(o)
b0=G2['00b07594'][0][1]; i=b0.index('t->h = h;'); j=b0.index('At a')
F['00b07594']=[(str(k),b0[:i]+o+' '+b0[j:]) for k,o in enumerate(P)]
F['00b2e4dc']=[(k+str(i),s.replace('g.b++;',b)) for k,s in G2['00b2e4dc'] for i,b in enumerate(('g.b++;','u32 dd = g.d; g.b++;'))]
F['00b2e4dc']=[(k,s.replace('g.d < g.c','dd < g.c').replace('g.c > g.d','g.c > dd').replace('g.c <= g.d','g.c <= dd').replace('g.d < k','dd < k').replace('k > g.d','k > dd') if 'dd' in s else s) for k,s in F['00b2e4dc']]
F['00b63c9c']=[(k+str(i),s.replace('(char*)t + t->s52 + t->o16',r)) for k,s in G1['00b63c9c'][::2] for i,r in enumerate(('&((char*)t)[t->s52] + t->o16','(char*)((u32)t + t->s52 + t->o16)','t->o16 + ((char*)t + t->s52)','(char*)t + (int)t->s52 + t->o16','(char*)t + (t->s52 + t->o16)'))]
D='extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }\n'
C('00b33864','P1Th',*[D+'struct E { int a, b; u8 k; }; struct T { u32 n; int x; E* d; int y[4]; u32 i; int m[6]; int m2[6]; int c[2]; int c2[2]; int k; };\nstatic inline void up(T* t) { int r = fn_0105af08(t->m2, 0); if (r) fn_00bcc1d0("a", r); %s r = fn_0105b268(t->c); if (r) fn_00bcc1d0("b", r); r = fn_0105af28(t->m2); if (r) fn_00bcc1d0("c", r); }\nstatic inline void nx(T* t, u8 v) { fn_0105af08(t->m, 0); %s fn_0105af28(t->m); }\nvoid f(T* t, u8 v) { nx(t, v); up(t); }'%(u,b) for u in ('t->k++;','++t->k;') for b in ('t->d[t->i].k = v; t->i = (t->i + 1) % t->n;','E* e = &t->d[t->i]; t->i = (t->i + 1) % t->n; e->k = v;','u32 i = t->i; t->i = (i + 1) % t->n; t->d[i].k = v;')])
if __name__=='__main__': main()
