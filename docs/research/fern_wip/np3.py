import np2; from np2 import *
z=body(F['00b752a0'][24][1]); print(z[z.index('int f('):])
F.clear()
HS=HC2+'''struct Sp;
static inline int aini(At* a, const u64* jc, u16 sz, u16 g, const u8* pr, u32 mc, bool ar, u32 t1, u32 t2, bool fx, u16 mx, u32 rq) { return fn_01059228(3, 0x310000, (u32)a, (u32)jc, sz, g, (u32)pr, mc, ar, t1, t2, fx, mx, rq); }
static inline int cjc(Sp* s, Q* q, At* a) { return fn_01059208((u32)s, (u32)q, (u32)a); }
static inline int efi(Sp* s, void* f, u32 c, u32 d) { return fn_010592a8((u32)s, 0, (u32)f, c, d); }
static inline int efa(void* f) { return fn_01059348((u32)f); }
'''
IN='r = aini(&a, q->r.d, 256, g, pr, mc, ar, t1, t2, false, 256, rq); if (r) return r; r = cjc(s, q, &a); if (r) return r; '
DI='At* ap = &a; r = fn_01059228(3, 0x310000, (u32)ap, (u32)q->r.d, 256, g, (u32)pr, mc, ar, t1, t2, 0, 256, rq); if (r) return r; r = fn_01059208((u32)s, (u32)q, (u32)ap); if (r) return r; '
EN=['r = efi(s, q->z + 384, 0, 0); if (r) return r; ']
for a in (IN,DI):
 for it in ('int','u32','u64','s64'):
  for sl in ('q->slots[i]','(u8*)q + 512 + i * 128','(u8*)q + (i * 128 + 512)','&q->slots[i]','fp + i'):
   for fr in ('for (IT i = 0; i < 16; i++) { @ }','IT i = 0; do { @ i++; } while (i != 16);'):
    for so in ('q->w2636 = cnt; q->w2640 = (u32)s;','q->w2640 = (u32)s; q->w2636 = cnt;'):
     if so[4]=='4' and it!='u32': continue
     lp=fr.replace('IT',it).replace('@','r = efi(s, %s, 0, 1); if (r) return r; r = efa(%s); if (r) return r;'%(sl,sl))
     if 'fp' in sl: lp='typedef u8 Fl[128]; Fl* fp = q->slots; '+lp
     C('00b752a0','P1QjjP2SptPKhjbjjj',HS+'int f(%s) { %s%s At a; %s %s %s %s __lwsync(); return 0; }'%(sg,CK,A3.replace('SE','(u32)s').replace('QE','(u32)q'),a,lp,EN[0],so))
if __name__=='__main__': print(len(F['00b752a0'])); par('00b752a0',F['00b752a0'],80)
