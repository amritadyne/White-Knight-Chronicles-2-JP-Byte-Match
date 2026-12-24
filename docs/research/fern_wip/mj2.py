import mj1; from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
F['00b4812c']=[(k,s.replace('P1Tt 00b','P1Tj 00b').replace('T* t, u16 k','T* t, u32 k')) for k,s in O['00b4812c']]
F['00b5b728']=[(k,s.replace('00b5b6b0','00b5b728')) for k,s in O['00b5b6b0']]
for a,n in (('00b5ce1c','n2'),('00b5ceb0','n1')):
 C(a,'P1TPvjj',*[mj1.R_.replace('u32 a, b, c; }',ty)%mj1.AL[0]+'void f(T* t, void* s, u32 b, u32 c) { R* r = (R*)t->al(12); %s %s }'%(p,' '.join(o)) for ty in ('u32 a, b, c; }','u32 a; union { u32 b; float f; }; u32 c; }') for p,x in (('','r->a = fn_00b63da8(s);'),('u32 h = fn_00b63da8(s);','r->a = h;')) for o in it.permutations((x,'r->b = b;','r->c = c;','t->%s++;'%n)) if p or o[0]==x])
TS='struct Ts { int x[2]; u32 a[6]; u32 b[7]; u32 c[6]; }; extern Ts ts __asm__("lbl_011be2fc");\n'
C('00b2307c','ii',*[TS+'u32 f(int i, int k) { %s }'%b for b in ('switch (k) { case 1: if (i <= 5) return ts.a[i]; break; case 3: case 10: if (i <= 6) return ts.b[i]; break; case 8: if (i <= 5) return ts.c[i]; break; } return 0;','Ts* p = &ts; switch (k) { case 1: if (i <= 5) return p->a[i]; break; case 3: case 10: if (i <= 6) return p->b[i]; break; case 8: if (i <= 5) return p->c[i]; break; } return 0;','switch (k) { case 1: if (i > 5) return 0; return ts.a[i]; case 3: case 10: if (i > 6) return 0; return ts.b[i]; case 8: if (i > 5) return 0; return ts.c[i]; } return 0;')],*['extern u32 tt[] __asm__("lbl_011be2fc");\nu32 f(int i, int k) { switch (k) { case 1: if (i <= 5) return tt[i + 2]; break; case 3: case 10: if (i <= 6) return tt[i + 8]; break; case 8: if (i <= 5) return tt[i + 15]; break; } return 0; }'])
P=[]
for st in ('t->b = m; t->a = m; t->n = n; t->sz = sz;','t->n = n; t->b = m; t->a = m; t->sz = sz;','t->sz = sz; t->n = n; t->a = m; t->b = m;'):
 for d in ('char* d = m + ((n * 12 + 127) & ~127);',):
  for lp in ('char* q = d; for (u32 i = 0; i < n; i++) { R* r = (R*)(m + i * 12); r->p = q; q += sz; r->b = false; r->z = 0; }','char* q = d; for (u32 i = 0; i < n; i++) { R* r = &((R*)m)[i]; r->p = q; r->b = false; r->z = 0; q += sz; }','for (u32 i = 0; i < n; i++) { R* r = &((R*)m)[i]; r->p = d + i * sz; r->z = 0; r->b = false; }','char* q = d; for (u32 i = 0; i < n; i++) { R* r = &t->a[i]; r->p = q; r->b = false; r->z = 0; q += sz; }'):
   for c in ('if (d + sz + sz * (n - 1) > m + tot) ','if (m + tot < d + sz + sz * (n - 1)) ','if (!(m + tot >= sz + d + (n - 1) * sz)) '):
    tp='R' if 't->a[' in lp else 'char'
    s2=st.replace('= m','= (R*)m') if tp=='R' else st
    P.append('struct R { char* p; int z; bool b; }; struct T { u32 n; %s *a, *b; u32 sz; };\nvoid f(T* t, char* m, u32 sz, u32 n, u32 tot) { %s %s %s %s%s }'%(tp,s2,d,lp,c,TRAP))
C('00b3270c','P1TPcjjj',*P)
AL=['u32 c = cur; if (!c) { c = a16; cur = c; } u32 p = (c + 15) & ~15; cur = p + s; return p;','if (cur == 0) cur = a16; u32 p = (cur + 15) & ~15; cur = p + s; return p;']
C('00b6b9e4','P1T',*['struct Hr { u32 a; u32 d; u32 n; }; struct T { int x[4]; u32 a16; int y[2]; u32 a28; u32 n; Hr* h; u32 cur; u32 al(u32 s) { %s } };\nvoid f(T* t) { %s }'%(al,b) for al in AL for b in ('t->h = (Hr*)t->al(16); t->h->a = t->a28; t->h->n = t->n; t->h->d = t->al(t->n * 4 + 5);','Hr* h = (Hr*)t->al(16); t->h = h; h->n = t->n; h->a = t->a28; h->d = t->al(t->n * 4 + 5);','Hr* h = (Hr*)t->al(16); h->a = t->a28; h->n = t->n; t->h = h; h->d = t->al(t->n * 4 + 5);')])
F['00b6ba78']=[(k,s.replace('u32 c = cur; if (!c) { c = a16; cur = c; } u32 p = (c + 7)','if (cur == 0) cur = a16; u32 p = (cur + 7)')) for k,s in O['00b6ba78']]
F['00b6ba78']+=[(k+'r',s.replace('e[i].a = 0; e[i].b = 0;','e[i].b = 0; e[i].a = 0;')) for k,s in F['00b6ba78']]
if __name__=='__main__': main()
