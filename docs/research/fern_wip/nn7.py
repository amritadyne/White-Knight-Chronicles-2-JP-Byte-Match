import nn6; from nn6 import *
F.clear()
H1=re.sub(r'extern "C" int fn_00b75f94\([^)]*\);','',H).replace('union W4','struct E;\ntypedef E* PE __attribute__((mode(DI)));\nunion W4',1)+st(0,'fn_00b7578c',['u64','u32','PE'])
E1,E2,E3,E4=['0x80410a%s'%x for x in ('11','10','0f','05')]
import itertools
C1=['if (!q || !e) return %s; if (((u32)q & 127) || ((u32)e & 127)) return %s;'%(E1,E2),'if (!q) return %s; if (!e) return %s; if ((u32)q & 127) return %s; if ((u32)e & 127) return %s;'%(E1,E1,E2,E2)]
C2=['if (!e->w256 || !e->w260 || !e->h264 || (e->w256 & 127) || (e->w260 & 127) || e->h264 != LB) return %s;'%E3]
LB=['(1 << (31 - __cntlzw(e->h264)))','(int)(1u << (31 - __cntlzw(e->h264)))']
CK=['if (q->tab[__cntlzw(e->h264) - 16] != e) return 5_; if (!(q->w2632 & e->h264)) return 5_;','if (q->tab[__cntlzw(e->h264) - 16] != e || !(q->w2632 & e->h264)) return 5_;','E* c = q->tab[__cntlzw(e->h264) - 16]; if (c != e || !(q->w2632 & e->h264)) return 5_;','E* c = q->tab[__cntlzw(e->h264) - 16]; if (c != e) return 5_; if (!(q->w2632 & e->h264)) return 5_;']
FL=['int r; if (fl) r = fn_01059248(e->w256, (u32)&e->h264, 1); else r = fn_0105ae88(e->w256, (u32)&%s->h264, 1); if (r) return r;','int r = fl ? fn_01059248(e->w256, (u32)&e->h264, 1) : fn_0105ae88(e->w256, (u32)&%s->h264, 1); if (r) return r;']
TL=['q->tab[__cntlzw(e->h264) - 16] = 0; { volatile u32* p = &q->w2632; while (!__stwcx(p, (u16)__lwarx(p) & ~e->h264)) ; } return 0;','q->tab[__cntlzw(e->h264) - 16] = 0; { volatile u32* p = &q->w2632; u32 v; do { v = (u16)(__lwarx(p) & ~e->h264); } while (!__stwcx(p, v)); } return 0;','q->tab[__cntlzw(e->h264) - 16] = 0; { volatile u32* p = &q->w2632; u16 v; do { v = __lwarx(p); v &= ~e->h264; } while (!__stwcx(p, v)); } return 0;']
P=[]
for a,b,l,c,f,t in itertools.product(C1,C2,LB,CK,FL,TL):
    P.append(H1+'int f(Q* q, E* e, int fl) { %s %s %s fn_0b(q); %s %s }'.replace('fn_0b(q)','fn_00b7578c((u32)q, 0, e_)').replace('e_','(PE)e')%(a,b.replace('LB',l),c.replace('5_',E4),f%('c' if 'E* c' in c else 'e'),t))
C('00b755b4','P1QP1Ei',*P)
if __name__=='__main__':
  from concurrent.futures import ThreadPoolExecutor
  with ThreadPoolExecutor(4) as p: r=sorted(p.map(sweep.one,[('00b755b4',900+i,l,s) for i,(l,s) in enumerate(F['00b755b4'])]),key=lambda x:x[0])
  print([x[0] for x in r[:12]],r[0][2])
  if r[0][0]==0: sweep.keep(r[0][2],'00b755b4'); print('KEPT')
  else: sweep.show('00b755b4',r[0][2],100)
