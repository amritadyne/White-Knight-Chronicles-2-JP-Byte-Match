import nv8; from nv8 import *
F.clear()
z+='struct Gm { u32 x[5]; void* p20; }; extern Gm gm __asm__("lbl_01551b58"); extern void* gv __asm__("lbl_01551ac4");\n'
ini='for (int i = 0; i < 8; i++) a[i].in(c, i); w1288 = 1; fn_00bc80a0(h, 255, 32); '
for o in OR[:3]+OR[4:]:
 for ct in ('gc = 0; i = 0;','i = 0; gc = 0;'):
  for gt in ('gm.p20 = gv; ','void* q = gv; Gm* m = &gm; m->p20 = q; ','G2 ','G3 '):
   for ty in ('void*','u32'):
    zz=z
    if ty=='u32': zz=zz.replace('void* p20','u32 p20').replace('extern void* gv','extern u32 gv')
    if gt=='G3 ': zz=zz.replace('void* p20','void* volatile p20')
    zz+='static inline void sg(Gm* m, %s q) { m->p20 = q; }\n'%ty
    g_=gt.replace('G2','sg(&gm, gv);').replace('G3','gm.p20 = gv;').replace('void* q','%s q'%ty)
    tx='struct Tx { D8 d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; inline Tx() { %s } inline void rs() { fn_00bc80a0(u, 255, 28); %s} inline void in(void* c, u32 k) { %srs(); } };\n'%(ct,CY[0],o)
    for w in range(2):
      K('00b847c4','T','Pv',zz+tx+'struct T { void* c; Tx a[8]; u8 h[68]; u32 w1288; inline void rs() { %s} T(void* p); };\nT::T(void* p) : c(p) { %s}'%((ini,g_+'rs(); ') if not w else (g_+ini,'rs(); ')))
      break
if __name__=='__main__': r=par('00b847c4',F['00b847c4'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
