import np1; from np1 import *
F.clear()
HC2=HC.replace('u64, u64, bool, u32, u32, bool, u16, u32)','u64, u64, u8, u32, u32, u8, u16, u32)').replace('extern "C" u32 fn_00bcdf30','extern "C" void* fn_00bcdf30')
B='''r = fn_010592a8(SE, 0, FE, 0, 1); if (r) return r; r = fn_01059348(FE); if (r) return r;'''
LP=[]
for it in ('int','u32','u64','s64'):
  for fe in ('(u32)q->slots[i]','(u32)q + 512 + i * 128','(u32)((u8*)q + 512 + i * 128)'):
    for fr in ('for (IT i = 0; i < 16; i++) { @ }','IT i = 0; do { @ i++; } while (i != 16);','IT i = 0; do { @ } while (++i < 16);','for (IT i = 0; i != 16; ++i) { @ }'):
      LP.append(fr.replace('IT',it).replace('@',B.replace('FE',fe)))
      LP.append(fr.replace('IT',it).replace('@','u64 fl = %s; '%fe+B.replace('FE','fl')))
Q0=['','u64 se = (u32)s; u64 qe = (u32)q; ','u64 qe = (u32)q; u64 se = (u32)s; ']
A3='fn_00bc80a0(QE, 0, 2688); int r = fn_00b76218((u32)&q->r, n, SE); if (r) return r; q->w2644 = (En*)fn_00bcdf30(16, n * 16); if (!q->w2644) return 0x80410a04; '
P=[]
sg='Q* q, u32 n, u32 cnt, Sp* s, u16 g, const u8* pr, u32 mc, bool ar, u32 t1, u32 t2, u32 rq'
def add(q0,lp):
   b=CK+q0+A3+'At a; r = fn_01059228(3, 0x310000, (u32)&a, (u32)q->r.d, 256, g, (u32)pr, mc, ar, t1, t2, 0, 256, rq); if (r) return r; r = fn_01059208(SE, QE, (u32)&a); if (r) return r; '+lp+' r = fn_010592a8(SE, 0, (u32)(q->z + 384), 0, 0); if (r) return r; q->w2636 = cnt; q->w2640 = (u32)s; __lwsync(); return 0;'
   b=b.replace('SE','se' if q0 else '(u32)s').replace('QE','qe' if q0 else '(u32)q')
   C('00b752a0','P1QjjP2SptPKhjbjjj',HC2+'struct Sp;\nint f(%s) { %s }'%(sg,b))
for lp in LP: add(Q0[0],lp)
for lp in LP[::9]: add(Q0[1],lp); add(Q0[2],lp)
if __name__=='__main__': print(len(F['00b752a0'])); par('00b752a0',F['00b752a0'],80)
