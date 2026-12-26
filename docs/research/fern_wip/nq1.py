import np9; from np9 import *
F.clear()
HV=H
def hv(vh,vd,vs):
    h=H
    if vh: h=h.replace('short h[31]','volatile short h[31]').replace('u8 a, b; volatile','volatile u8 a, b; volatile')
    if vd: h=h.replace('u16 z[5]; u64 d[256]','u16 z[5]; volatile u64 d[256]')
    if vs: h=h.replace('u64 st; u32 w72','volatile u64 st; volatile u32 w72')
    return h
V2=[VV[2],VV[2].replace('vector unsigned int* v = (vector','volatile vector unsigned int* v = (volatile vector'),VV[3]]
for vh in (0,1):
 for vd in (0,1):
  for vs in (0,1):
   for v in V2:
    for nl in LL[:2]:
     for pt in ('R* p','volatile R* p'):
      l=nl.replace('IT','u32').replace('LAST','((u64)(u32)p->d & ~7ULL) | 3')
      pre='static inline void li(%s, u32 c) { %s }\n'%(pt,(l+v+'p->a = 0; p->b = 0; for (int i = 0; i < 31; i++) p->h[i] = -1; ').replace(')t;',')p;'))
      C('00b76218','P1RjP2Sp',hv(vh,vd,vs)+pre+'int f(R* t, u32 n, Sp* s) { %s%s%s%s }'%(CK,SY3,'li(t, n + 1); ',FN2[0]))
if __name__=='__main__': print(len(F['00b76218'])); par('00b76218',F['00b76218'],120)
