import warnings; warnings.simplefilter('ignore')
import nm3,re; from nm3 import *
F.clear()
H=H.replace('union W4','extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);\nunion W4',1)
P=[]
CALLS=['fn_00b75f94((u32)q, (u32)q->w2688, (u32)q->tab[__cntlzw((u16)(a | b)) - 16], (u32)(q->z + 384), a, b);']
TK={'ab':'a = w.s.b; b = w.s.a; w.s.b = 0; w.s.a = 0; w.s.c = 0;','ba':'b = w.s.a; a = w.s.b; w.s.b = 0; w.s.a = 0; w.s.c = 0;'}
X=['w.s.c += n; a = 0; b = 0;','a = 0; b = 0; w.s.c += n;','w.s.c = w.s.c + n; a = b = 0;']
for call in CALLS:
 for k,tk in TK.items():
  for x in X:
   for ty in ('u16 a = 0, b = 0;','u16 b = 0, a = 0;','u32 a = 0, b = 0;'):
    for el in ('else if (a | b)','else if (a || b)','else if ((u16)(a | b))'):
     for p in ('volatile u64* p = &q->st;',''):
      for wr in (0,1):
       pp='p' if p else '&q->st'
       L='do { w.v = __ldarx(%s); if (COND) { %s } %s { %s } } while (!__stdcx(%s, w.v));'%(pp,tk,el,x,pp)
       L1=L.replace('COND','n + w.s.c >= q->w2636'); L2=L.replace('COND','e->h264 & w.s.b')
       body_='%s if (!e) { %s W4 w; %s } else { %s W4 w; %s } if (a | b) %s'%(ty,p,L1,p,L2,call)
       if wr: body_='%s if (e) { %s W4 w; %s } else { %s W4 w; %s } if (a | b) %s'%(ty,p,L2,p,L1,call)
       P.append(H+'void f(Q* q, u32 n, u64 e_) { %s }'%body_.replace('(!e)','(!e_)').replace('if (e)','if (e_)').replace('e->','((E*)(u32)e_)->'))
C('00b7578c','P1Qjy',*P)
if __name__=='__main__': main()
