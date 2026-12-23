from dt75 import *
if __name__=='__main__':
  a='00246d04'; it=[]
  for r1 in ('u8','bool','int'):
   for r2 in ('u8','bool','int'):
    for t1 in ('u8','bool','int','u32'):
     for ty in ('bool','int'):
      for e in ('r = q & S;','r = S & q;','r = (S & q) != 0;','bool s = S; r = q & s;','bool s = S; r = s & q;'):
       it.append((f'{r1} {r2} {t1} {ty} {e}',R+X+lx('u8','0023a980','void*, u32, u32*, X*')+lx(r1,'0023f0b0','void*, void*, u32, X*, void*, float, int')+lx(r2,'002468d8','void*, void*, u32, X*, u8, u8')+'struct P { int a; u32 b; };\nextern void* G;\nextern "C" int fn_00246d04(P* p, u8 a, u8 b, void* c, float f) { if (!p) return 0; void* g = G; if (!g) return 0; u32 k = 0; X x; '+ty+' r = 0; if (stub_0023a980(g, p->b, &k, &x)) { '+t1+' q = stub_0023f0b0(g, p, k, &x, c, f, 1); '+e.replace('S','stub_002468d8(g, p, k, &x, a, b)')+' } return r; }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],50)
  a='00294cf8'; it=[]
  src=open('build/try/sw/00294cf8_0.cpp').read().replace('extern "C" void stub_any();\n','',1)
  for i,(o,n) in enumerate((('',''),('u8 d;','u8 d0 : 7, d1 : 1;'),('u8 d;','int d;'))):
   s0=src.replace(o,n) if o else src
   for st in (('t->c = 0; t->d |= 1;',) if i!=1 else ('t->c = 0; t->d1 = 1;','t->d1 = 1; t->c = 0;')):
    s1=s0.replace('t->c = 0; t->d |= 1;',st)
    for tw in (0,1,2):
     s2=s1
     if tw==1: s2=s1.replace('struct T {','struct T; static inline void fin(T* t);\nstruct T {').replace(st+' ','fin(t); ').replace('extern "C" void fn_00294cf8','static inline void fin(T* t) { '+st+' }\nextern "C" void fn_00294cf8')
     if tw==2: s2=s1.replace('stub_00292da4(t, r, 0, 0, &x, 1)','X* px = &x; stub_00292da4(t, r, 0, 0, px, 1)')
     for th in (0,1):
      s3=s2.replace('stub_00292da4(void*, void*, int, int, X*, int) { stub_any();','stub_00292da4(void*, void*, int, int, X*, int) { __asm__("");') if th else s2
      it.append((f'{i}{st[:9]}{tw}{th}',s3))
  r=sweep(a,it,2); show(a,r[0][2],50)
  a='003779e8'
  src=open('build/try/sw/003779e8_3.cpp').read().replace('extern "C" void stub_any();\n','',1); it=[('0',src)]
  d='void* w = *G2->p; void* t = G1->q->a->v; void** q;'
  assert d in src
  for i,n in enumerate(('G2t* z = G2; void* t = G1->q->a->v; void* w = *z->p; void** q;','void** z = G2->p; void* t = G1->q->a->v; void* w = *z; void** q;','G1t* y = G1; void** z = G2->p; void* t = y->q->a->v; void* w = *z; void** q;','G1t* y = G1; G2t* z = G2; void* w = *z->p; void* t = y->q->a->v; void** q;','G1b* y = G1->q; void* w = *G2->p; void* t = y->a->v; void** q;','G1a* y = G1->q->a; void* w = *G2->p; void* t = y->v; void** q;')):
   it.append((n,src.replace(d,n)))
   it.append((n+'x',src.replace(d,n).replace('G2t* G2','G2t G2[1]')))
  r=sweep(a,it,2); show(a,r[0][2],50)
