import mx5; from mx5 import *
F.clear()
from mam import main
import itertools as it
HD=BD.replace('struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };','struct Pk { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd { u32 a, b, c, d; }; struct Df { float a, b, c, d; }; struct Dx { float a; u32 b; };')
APS=['q->last = q->cur; char* z = q->base; z += q->last; Pk* p = (Pk*)z;','q->last = q->cur; Pk* p = (Pk*)(q->base + q->last);']
APS2=['Bf* q = c->b; q->last = q->cur; char* z = q->base; z += q->last; Pk* p = (Pk*)z;']
def E(s): return ('q->set = false; q->cur = q->last + %d;'%s,'q->cur = q->last + %d; q->set = false;'%s)
def pk(a,sig,args,s,stm,pre='',lim=48):
    L=[]
    import random; random.seed(int(a,16))
    perms=list(it.permutations(stm)); 
    if len(perms)>lim: perms=perms[:1]+random.sample(perms,lim-1)
    for p in perms:
        for e in E(s):
            for ap in APS[:1]:
                L.append(SA+HD+'void f(C* c, %s) { if (!c->b->fit(%d)) c->grow(); Bf* q = c->b; %s %s %s %s }'%(args,s,ap,pre,' '.join(p),e))
    C(a,sig,*L)
T=lambda t:'p->t = %d;'%t
N=lambda n:'p->n = %d;'%n
pk('00b05dc8','P1Cj','u32 v',16,[T(22),N(0),'p->u.s.c = 0; p->u.s.d = 48;','p->u.s.e = 0;','p->u.s.g = v;'],lim=70)
pk('00b05f0c','P1Cjjj','u32 x, u32 y, u32 w',16,[T(35),N(0),'p->u.i.v = 0;','p->u.i.e = V;'.replace('V','(y << 4) | x | (w << 8) | (w << 12)')])
pk('00b05294','P1Cjjjj','u32 x, u32 y, u32 w, u32 h',32,[T(24)+' '+N(16)+' p->u.i.v = 0;','Dd* d = (Dd*)(p + 1); d->a = x; d->b = y; d->c = h; d->d = w;'])
pk('00b06554','P1Cjjjj','u32 x, u32 y, u32 w, u32 h',32,[T(30)+' '+N(16)+' p->u.i.v = 0;','Dd* d = (Dd*)(p + 1); d->a = x; d->b = y; d->c = w; d->d = h;'])
pk('00b06858','P1Cfj','float x, u32 y',32,[T(33)+' '+N(16)+' p->u.i.v = 0;','Dx* d = (Dx*)(p + 1); d->a = x; d->b = y;'])
pk('00b05404','P1Cffff','float x, float y, float w, float h',32,[T(32)+' '+N(16)+' p->u.i.v = 0;','Df* d = (Df*)(p + 1); d->a = x; d->b = y; d->c = w; d->d = h;'])
for a in ('00b05294','00b06554','00b06858','00b05404'):
  L=[]
  for k,s in F[a]:
    L.append((k,s)); L.append((k+'r',s.replace('p->t = ','p->u.i.v = 0; p->t = ',1).replace('p->u.i.v = 0; ','',0)))
    L.append((k+'o',__import__('re').sub(r'(p->t = \d+;) (p->n = \d+;) (p->u.i.v = 0;)',r'\3 \1 \2',s)))
    L.append((k+'n',__import__('re').sub(r'(p->t = \d+;) (p->n = \d+;) (p->u.i.v = 0;)',r'\2 \3 \1',s)))
    L.append((k+'m',__import__('re').sub(r'(p->t = \d+;) (p->n = \d+;) (p->u.i.v = 0;)',r'\3 \2 \1',s)))
  F[a]=L
R=HD.replace('struct C { Bf* b;','struct C { Bf* b;')
C('00b04be8','P1Cjj',*[SA+HD+'void* f(C* c, u32 n, u32 m) { %s }'%b for b in ('if (c->b->cap - c->b->cur <= m + 128) c->grow(); if (!c->b->fit(n)) c->grow(); return c->b->get(n);','m += 128; if (c->b->cap - c->b->cur <= m) c->grow(); if (!c->b->fit(n)) c->grow(); return c->b->get(n);','if (!(c->b->cap - c->b->cur > m + 128)) c->grow(); if (!c->b->fit(n)) c->grow(); return c->b->get(n);')])
HD2=HD.replace('bool set;','bool set; int zz[8]; u32 f60;')
SB='extern "C" { static __attribute__((noinline)) void* fn_00b3258c(Bf* b, u32 n); }'
C('00b04db4','P1Cjj',*[SA+HD2+'void* f(C* c, u32 n, u32 m) { %s }'%b for b in ('if (m + c->b->f60 > c->b->cur) { c->grow(); return fn_00b3258c(c->b, n); } if (!c->b->fit(n)) c->grow(); return c->b->get(n);','if (m + c->b->f60 <= c->b->cur) { if (!c->b->fit(n)) c->grow(); return c->b->get(n); } c->grow(); return fn_00b3258c(c->b, n);')])
VT='typedef vector float vf; struct M3 { vf a, b, c; };\nextern "C" void* fn_00b32654(Bf*, u32);\n'
P=[];Q=[]
for ap in ('Pk* p = (Pk*)c->b->get(16); M3* r = (M3*)fn_00b32654(c->b, 48);',):
 for cp in ('*r = *m;','r->a = m->a; r->b = m->b; r->c = m->c;'):
  for st in it.permutations(['p->t = 22;','p->n = 0;','p->u.s.c = 0; p->u.s.d = 48;','p->u.s.e = VV; p->u.s.g = (u32)r;']):
   for e in ('Bf* q = c->b; q->set = false; q->cur = q->last + 16;',):
    b='if (!c->b->fit(16)) c->grow(); %s %s %s %s'%(ap,cp,' '.join(st),e)
    P.append(SA+HD+VT+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(SA+HD+VT+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
if __name__=='__main__': main()
