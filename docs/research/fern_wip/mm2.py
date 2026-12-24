import mm1; from mm1 import CB,OT,X_,g5
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
F['00b492f4']=[(k,s.replace('u32 h; };','%s h; };'%ty).replace('(u32);','(%s);'%ty)) for k,s in O['00b492f4'] for ty in ('void*','float*')]
F['00b48040']=[(k,s.replace('u32 a, b, c; int y[2]','volatile u32 a, b, c; int y[2]')) for k,s in O['00b48040']]+[(k+'q',s.replace('u32 a, b, c; int y[2]','volatile u32 a, b, c; int y[2]').replace('t->a = a; t->b = b; t->c = c;',' '.join(o))) for k,s in O['00b48040'][:1] for o in it.permutations(('t->a = a;','t->b = b;','t->c = c;'))]
HV='union Hv { int v; u16 s; u8 b[4]; };\n'
P=[]
for o in (0,1):
 for b in ('if (t->v.v == k->v) return; ST c->w(0x4031c, VV); c->w(0x4037c, 0);',):
  for st in ('t->v.v = k->v;','t->v = *k;'):
   for vv in ('k->v','t->v.v'):
    P.append(CB(o,HV+'struct T { int x[15]; Hv v; };')+'void f(T* t, Cb* c, Hv* k) { %s }'%b.replace('ST',st).replace('VV',vv))
C('00b45cb4','P1TP2CbP2Hv',*P)
GT='extern u16 gt[] __asm__("lbl_011be370");\n'+HV
P=[]
idx={'a':'gt[k->b[0]]','b':'gt[k->b[1]]','c':'gt[k->b[2]] << 16','d':'gt[k->b[3]] << 16'}
ex=[]
for x in ('a | c','c | a'):
 for y in ('b | d','d | b'):
  r=lambda z:' | '.join(idx[q] for q in z.split(' | '))
  ex+=['c->w3(0x80314, %s, %s);'%(r(x),r(y)),'u32 Y = %s; u32 X = %s; c->w3(0x80314, X, Y);'%(r(y),r(x)),'u32 X = %s; u32 Y = %s; c->w3(0x80314, X, Y);'%(r(x),r(y))]
for od in it.permutations('abcd'):
 ex.append(' '.join('u32 %s_ = gt[k->b[%d]];'%(z,'abcd'.index(z)) for z in od)+' c->w3(0x80314, a_ | c_ << 16, b_ | d_ << 16);')
for o in (0,1):
 for e in ex: P.append(CB(o,GT+'struct T { int x[14]; Hv v; };')+'void f(T* t, Cb* c, Hv* k) { if (t->v.v == k->v) return; t->v.v = k->v; %s }'%e)
C('00b45bc8','P1TP2CbP2Hv',*P)
P=[]
for o in (0,1):
 for e in ('gg[k->b[0]] | gg[k->b[1]] << 16','gg[k->b[1]] << 16 | gg[k->b[0]]'):
  for g in ('(gt + 15)[','GG['):
   for sv in ('t->v.s == k->s','t->v.s = k->s'):
    P.append(CB(o,GT+'struct H2 { u16 s; }; union Hs { u16 s; u8 b[2]; };\nstruct T { char x[50]; Hs v; };\nstruct Rw { u16 p[15]; u16 v; }; extern u8 gr[] __asm__("lbl_011be370");\n#define GG(i) (((Rw*)(gr + (i) * 2))->v)')+'void f(T* t, Cb* c, Hv* k) { if (t->v.s == k->s) return; t->v.s = k->s; c->w(0x40320, %s); }'%(e.replace('gg[',g) if g!='GG[' else e.replace('gg[k->b[0]]','GG(k->b[0])').replace('gg[k->b[1]]','GG(k->b[1])')))
C('00b45c4c','P1TP2CbP2Hv',*P)
P=[]
for o in (0,1):
 for a in ('k->b[0] | 512',): P.append(CB(o,HV+'union Hs { u16 s; u8 b[2]; }; struct T { char x[48]; Hs v; };')+'void f(T* t, Cb* c, Hv* k) { if (t->v.s == k->s) return; t->v.s = k->s; c->w3(0x80308, %s, k->b[1]); }'%a)
C('00b45b34','P1TP2CbP2Hv',*P)
EF='extern "C" int fn_00bcdc80(const char*, ...); extern "C" void* fn_00bc8580(void*, const void*, u32)%s;\nstruct U { u32 id; u32 sz; void* p; u32 n; };\nstruct Q { char x[6072]; u32 id; int z; char y[7168]; int l; int c, d; };\n'
P=[]
for th in ('',' throw()'):
 for m in ('q->c = 1; q->d = 1; q->z = 0;','q->z = 0; q->c = 1; q->d = 1;','q->d = 1; q->z = 0; q->c = 1;'):
  for b in ('if (q->id == p->id) return; q->id = p->id; %s'%m,'if (q->id != p->id) { q->id = p->id; %s'%m,'if (q->id == p->id) return; %s q->id = p->id;'%m):
   e=b+' if (p->sz > 4096) { fn_00bcdc80("fp ucode size over!"); %s } if (p->n > 1024) { fn_00bcdc80("fp info size over!"); %s } fn_00bc8580(t + 7824, (void*)p->id, p->sz); fn_00bc8580(t + 12944, p->p, p->n); q->l = p->sz;'%(TRAP,TRAP)
   if '{ q->id' in b: e+=' }'
   P.append(EF%th+'void f(char* t, char* a) { Q* q = (Q*)(t + 720); U* p = (U*)(a + 16); %s }'%e)
C('00b41b9c','PcS_',*P)
if __name__=='__main__': main()
