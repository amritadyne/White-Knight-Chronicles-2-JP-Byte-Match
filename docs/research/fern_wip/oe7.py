import od4; from od4 import *
F.clear()
cass=['bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }',
'u32 cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }',
'u32 cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); } while (r == o && !__stwcx(p, n)); return r; }']
ops=['{ u32 o; do { o = ld(p); } while (X); }','{ u32 o, n; do { o = ld(p); n = o | f; } while (XN); }','{ u32 o = ld(p); while (X) o = ld(p); }','{ u32 o; do { o = ld(p); } while (X); return o; }','{ for (;;) { u32 o = ld(p); if (Y) return; } }','{ u32 o; do { o = ld(p); } while (X); return o | f; }']
for ci,c in enumerate(cass):
 for a in ops:
  for ul in (1,0):
   for ty in ('volatile u32 fl;','u32 fl;','At fl;'):
    val=c.startswith('u32')
    t=lambda n:('cas(p, o, %s)'%n)+(' != o' if val else ''); t2=lambda n:(t(n) if val else '!'+t(n))
    u=(lambda s:'unlikely(%s)'%s) if ul else (lambda s:s)
    y=t('o | f').replace('!=','==')
    rt='u32' if 'return o' in a else 'void'
    h_='#include <ppu_intrinsics.h>\nstatic inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }\nstatic inline %s\nstatic inline %s orf(volatile u32* p, u32 f) %s\n'%(c,rt,a.replace('XN',u(t2('n'))).replace('X',u(t2('o | f'))).replace('Y',('likely(%s)'%y) if ul else y))
    h_+='struct At { u32 v; void orr(u32 f) { orf(&v, f); } };\n'
    for w,o1 in enumerate(['orf(&x->fl, 0x300); ','x->setf(0x300); ']):
     if 'At' in ty: o1=o1.replace('orf(&x->fl, 0x300)','x->fl.orr(0x300)')
     for r in (RMs[1],RMs[2]):
      C('00ad536c','P1TP1X',z+h_+FE+'struct T; struct X { X* nx; u32 z[11]; %s void setf(u32 f) { %s } };\n'%(ty,'fl.orr(f);' if 'At' in ty else 'orf(&fl, f);')+M_+r+'struct T { u64 z[15]; M m; u32 z2[95]; X* l; };\n'+S628+'void f(T* t, X* x) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %sfn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); fn_00ad1628(t, x); return; } fn_00adfd88(&t->m); } }'%o1)
if __name__=='__main__':
    r=par('00ad536c',F['00ad536c'],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:16])
