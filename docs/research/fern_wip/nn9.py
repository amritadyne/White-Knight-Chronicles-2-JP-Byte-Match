import nn8; from nn8 import *
F.clear()
for rt in ('bool','u32','int'):
 for pt in ('volatile u32*','u32*'):
  for mt in ('u16','int','u32'):
   for vb in ('u16 v = __lwarx(p); return RET(p, v & ~m);','u32 v = __lwarx(p); return RET(p, (u16)v & ~(u32)(u16)m);','u16 v = __lwarx(p); u16 k = m; return RET(p, v & ~k);','u16 v = __lwarx(p); u32 w = v & ~m; return RET(p, w);','u32 v = __lwarx(p) & 0xffff; return RET(p, v & ~(m & 0xffff));'):
    if rt=='int' and pt=='u32*': continue
    fn='static inline %s an(%s p, %s m) { %s }\n'%(rt,pt,mt,vb.replace('RET(p,','__stwcx(p,')+'')
    fn=fn.replace('); }',') != 0; }') if rt=='bool' else fn
    for hd in ('q->tab[__cntlzw(e->h264) - 16] = 0;',):
     for lp in ('while (!an(&q->w2632, e->h264)) ;','for (;;) { if (an(&q->w2632, e->h264)) break; }','do {} while (!an(&q->w2632, e->h264));'):
      C('00b755b4','P1QP1Ei',z[:i].replace('int f(',fn+'int f(')+hd+' '+lp+' return 0; }')
if __name__=='__main__':
    L=F['00b755b4']; print(len(L)); par('00b755b4',L[:225])
