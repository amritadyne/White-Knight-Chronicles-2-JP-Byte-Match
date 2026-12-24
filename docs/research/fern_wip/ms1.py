import mr9; from mr9 import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
P=[]
OLD='((Z*)((char*)t + (h[0] * 4 + 512)))->f = 1; ((Z*)((char*)t + (h[0] * 4 + 576)))->f = 0;'
for a in ('00b40f7c','00b425cc','00b42474'):
  L=[]
  for k,s in O[a]:
    for j,(d,n) in enumerate((('','int i1 = h[0] + 128; t->a[i1] = 1; int i2 = h[0] + 144; t->a[i2] = 0;'),('','t->st(h[0] + 128, 1); t->st(h[0] + 144, 0);'),)):
      L.append((k+'q%d'%j,s.replace(OLD,n).replace('int a[256];','int a[256]; inline void st(int i, int v) { a[i] = v; }')))
  F[a]=L
b1='t->b = false; t->st = E0; t->h = 0; t->f44 = 0;'
P=[]
for ty in ('u32','En'):
  for cl in it.permutations(('t->b = false;','t->st = E0;','t->h = 0;','t->f44 = 0;')):
    if cl.index('t->h = 0;')<cl.index('t->st = E0;'): continue
    c=' '.join(cl)
    X1='if (t->h && !t->b) fn_00bcdc40(t->h);'; X2='if (t->h) { fn_0105ad68(t->h); if (!t->b) fn_00bcdc40(t->h); }'; X3='if (t->p) { fn_00b78b70(g, t->p); fn_00b31fa8(t); }'
    for b in ('if (t->st == E2) { %s } else if (t->st > E2) { %s } else if (t->st == E1) { %s } else %s'%(X2,X3,X1,TRAP),'switch (t->st) { case E1: %s break; case E2: %s break; case E3: %s break; default: %s }'%(X1,X2,X3,TRAP),'switch (t->st) { case E0: %s break; case E1: %s break; case E2: %s break; default: %s }'%(TRAP,X1,X2,X3)):
      P.append(D+'enum En { E0, E1, E2, E3 };\n'+ST.replace('En st','%s st'%ty)+'void f(T* t) { %s %s }'%(b,c))
C('00b2ea18','P1T',*P)
BB='o->a = e->e; got += z; o->c = e->k; k++; o->b = e->b; e->e = p; e->c -= z; e->b = p - l->c + l->b; o->n = p - o->a; o++;'
P=[]
for h in ('N* n = l->h; while (n->n && k < mx && (w == 0 || got < w)) { N* e = n->n; %s n = n->n; }','for (N* n = l->h; n->n && k < mx; n = n->n) { N* e = n->n; if (w != 0 && got >= w) return k; %s }','N* n = l->h; while (n->n) { N* e = n->n; if (k >= mx) break; if (w && got >= w) break; %s n = n->n; }','N* n = l->h; N* e; while ((e = n->n) != 0 && k < mx && (got < w || w == 0)) { %s n = n->n; }','for (N* n = l->h; n->n && k < mx && !(got >= w && w); n = n->n) { N* e = n->n; %s }'):
  for q in ('u32 r = p %% e->al; if (r) p += e->al - r;','if (p %% e->al) p += e->al - p %% e->al;'):
    for u in (0,1):
      in_='u32 z = e->e - p; if (p != e->e) { %s } n->m = p;'%BB
      if u: in_='if (p != e->e) { u32 z = e->e - p; %s } n->m = p;'%BB
      P.append(NN+'u32 f(L* l, O* o, u32 mx, u32 w) { if (!o || !mx || !l->h) return 0; u32 k = 0, got = 0; %s return k; }'%(h%('u32 p = n->c; %s if (n->m > p) { %s }'%(q.replace('%%','%'),in_))))
C('00b31d7c','P1LP1Ojj',*P)
SB='extern "C" { void fn_01058cc8(u32, void*); u32* fn_0105ad88(%s); }\nstruct Q { u32 a, b, c, d; int e; u32* p; int k; u32 l, m, n; void al(int k_) %s };\nvoid f(Q* q, u32 a, u32 n, int e, int k) { q->a = a; fn_01058cc8(a, &q->b); q->d = q->a; q->c = q->a + n; q->e = e; q->k = k; %s }'
P=[]
for t in ('u8',):
  for a,b in (('{ }','u32* p = fn_0105ad88(k); q->p = p; *q->p = q->c; q->l = q->c; q->m = 0; q->n = 0;'),('{ p = fn_0105ad88(k_); *p = c; }','q->al(k); q->l = q->c; q->n = 0; q->m = 0;'),('{ }','q->p = fn_0105ad88(k); u32 c = q->c; *q->p = c; q->l = q->c; q->n = 0; q->m = 0;'),('{ }','q->p = fn_0105ad88(k); *(volatile u32*)q->p = q->c; q->l = q->c; q->n = 0; q->m = 0;')):
    P.append(SB%(t,a,b))
    P.append(P[-1].replace('u32* p; int k','volatile u32* p; int k').replace('u32* fn_','volatile u32* fn_').replace('u32* p =','volatile u32* p ='))
C('00b3f4f0','P1Qjjii',*P)
if __name__=='__main__': main()
