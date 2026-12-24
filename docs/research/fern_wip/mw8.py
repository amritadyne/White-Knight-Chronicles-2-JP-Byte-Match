import mw7; from mw7 import *
G7b={k:list(v) for k,v in F.items()}
F.clear()
from mam import main
import itertools as it
P={}
def vol(d,m):
    if m&1: d=d.replace('u32 cur;','volatile u32 cur;')
    if m&2: d=d.replace('u32 last;','volatile u32 last;')
    return d
for a,t,nn,s,x,sig in (('00b0516c',26,0,16,'','P1C'),('00b069a8',27,0,16,'','P1C'),('00b05714',34,16,32,'p->d = v;','P1Cj')):
  L=[]
  for gr in GR[:1]+GR[2:]:
   for m in (0,1,3):
    for pk in PKS:
     for z in range(3):
      p2=pk.replace('b->','c->b->').replace('q = b','q = c->b').replace('T;','%d;'%t).replace('N;','%d;'%nn).replace(' + S',' + %d'%s).replace('(S)','(%d)'%s).replace('X',x)
      if z==1: p2=p2.replace('p->a = 0;','').replace('p->n = %d;'%nn,'p->n = %d; p->a = 0;'%nn)
      if z==2: p2=p2.replace('p->a = 0;','').replace('p->t = %d;'%t,'p->a = 0; p->n = %d; p->t = %d;'%(nn,t),1).replace('p->t = %d; p->n = %d;'%(t,nn),'p->t = %d;'%t)
      L.append(SA+vol(D%gr,m)+'void f(C* c%s) { c->need(256 - 256 + %d); %s }'%(', u32 v' if x else '',s,p2))
  C(a,sig,*L)
C('00c62684','P1Cj',*[SA+vol(D%gr,m).replace('u32 c = cur; char* p = base + c; last = c; cur = c + n; set = true; return p;',b)+'char* f(C* c, u32 n) { c->need(n); return c->b->get(n); }' for gr in GR for m in (0,1,3) for b in ('u32 c = cur; char* p = base + c; last = c; cur = c + n; set = true; return p;','u32 c = cur; char* p = base; p += c; last = c; cur = n + c; set = true; return p;','set = true; u32 c = cur; char* p = base + c; cur = c + n; last = c; return p;','last = cur; char* p = base + cur; cur += n; set = true; return p;')])
for a in ('00b55e88','00b48770'):
  F[a]=[(k+str(i),s.replace('m->f112 != r->f32','r->f32 != m->f112') if i else s) for k,s in ((k,s.replace('r->f32 = m->f112;','m->f112 = r->f32;')) for k,s in G7b[a]) for i in (0,1)]
C('00b82c60','P1T',*['typedef void (*Fn)();\n%s extern char none[] __asm__("lbl_none"); struct G { int x[2]; u32 a; void* t; u32 b; }; extern G g __asm__("lbl_G"); struct T { char x[140]; u32 b; int y; u32 a; };\n%s\nvoid f(T* t) { %s %s }'%(' '.join('extern char h%d[] __asm__("lbl_h%d");'%(i,i) for i in range(6)),q,o,' '.join('cb(h%d);'%i for i in range(6))) for q in ('static inline void cb(void* p) { if (p != none) ((Fn)p)(); }','#define cb(p) if (p != none) ((Fn)(void*)p)()') for o in ('g.a = t->a; g.b = t->b; g.t = t;','g.a = t->a; g.t = t; g.b = t->b;')])
C('00b88598','Pij',*['struct E { u32 a, b; bool u; }; extern E g[] __asm__("lbl_G");\nstatic inline int ff(int* o) { %s }\nint f(int* o, u32 z) { %s }'%(b,r) for b in ('for (int i = 0; i < 15; i++) { if (!g[i].u) { g[i].a = 0; g[i].b = 0; g[i].u = true; *o = i; return 0; } } return -1;','for (int i = 0; i < 15; i++) { if (!g[i].u) { g[i].u = true; g[i].a = 0; g[i].b = 0; *o = i; return 0; } } return -1;','for (u32 i = 0; i < 15; i++) { E* e = &g[i]; if (!e->u) { e->a = 0; e->b = 0; e->u = true; *o = i; return 0; } } return -1;') for r in ('return ff(o);','int r = ff(o); return r;')])
import itertools
A=['a','(b << 8)','(d << 12)','(c << 16)','(f << 20)','(e << 28)']
def Ex(): 
  A=['(a & 0xff)','((b & 0xff) << 8)','((d & 0xff) << 12)','((c & 0xff) << 16)','((f & 0xff) << 20)','(e << 28)']
  for x in ('(%s | %s | %s) | (%s | %s | %s)',):
    yield x%(A[0],A[1],A[4],A[2],A[3],A[5]); yield x%(A[2],A[3],A[5],A[0],A[1],A[4]); yield x%(A[0],A[1],A[4],A[3],A[2],A[5]); yield x%(A[3],A[2],A[5],A[0],A[1],A[4])
  for p in itertools.permutations(A[1:]): yield ' | '.join((A[0],)+p)
C('00b826fc','v',*[GC+'struct S { int x[5]; u32 a, b, c, d, e, f; }; struct P { int x[5]; Cx* c; }; struct G { int x[2]; u32 i; S* s; P* p; }; extern G g __asm__("lbl_G");\nstatic inline void tc(Cx* k, u8 i, u32 a, u32 b, u32 c, u32 d, u32 e, u32 f) { if (k->c + 2 > k->e) { if (k->cb(k, 2) != 0) return; } u32* q = k->c; q[0] = (1 << 18) | (0x1a08 + i * 32); q[1] = %s; k->c += 2; }\nvoid f() { u32 i = g.i; S* s = g.s; tc(g.p->c, i, s->a, s->b, s->c, s->d, s->e, s->f); }'%e for e in Ex()])
if __name__=='__main__': main()
