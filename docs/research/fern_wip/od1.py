import oc7; from oc7 import *
F.clear()
H0='#include <ppu_intrinsics.h>\n'
V=[]
for lp in ('volatile u32*','u32','volatile s32*','void*'):
 C_='(volatile u32*)p' if lp!='volatile u32*' else 'p'
 for ldd in ('u32 v = *PP; __isync(); return v;',):
  for cs_ in ('bool cas(LP p, u32 o, u32 n) { do { if (__lwarx(CP) != o) return false; } while (!__stwcx(CP, n)); return true; }','bool cas(LP p, u32 n, u32 o) { do { if (__lwarx(CP) != o) return false; } while (!__stwcx(CP, n)); return true; }','u32 cas(LP p, u32 o, u32 n) { u32 r; do { r = __lwarx(CP); } while (r == o && !__stwcx(CP, n)); return r; }','u32 cas(LP p, u32 o, u32 n) { u32 r; for (;;) { r = __lwarx(CP); if (r != o) return r; if (__stwcx(CP, n)) return r; } }','bool cas(LP p, u32 o, u32 n) { u32 r; bool k; do { r = __lwarx(CP); if (r != o) return false; k = __stwcx(CP, n); } while (!k); return true; }'):
   for w in range(4):
    val=cs_.startswith('u32')
    call=lambda n:('cas(p, %s, o)'%n if 'u32 n, u32 o' in cs_ else 'cas(p, o, %s)'%n)
    t_=lambda n:('%s != o'%call(n) if val else '!%s'%call(n))
    dec=['{ u32 o; do { o = ld(p); } while (%s); }'%t_('o + d'),'{ u32 o, n; do { o = ld(p); n = o + d; } while (%s); }'%t_('n'),'{ u32 o = ld(p); u32 n = o + d; while (%s) { o = ld(p); n = o + d; } }'%t_('n'),'{ for (;;) { u32 o = ld(p); u32 n = o + d; if (%s) continue; return; } }'%t_('n')][w]
    V.append(H0+('static inline u32 ld(LP p) { %s }\nstatic inline %s\nstatic inline void add(LP p, int d) %s\n'%(ldd,cs_,dec)).replace('LP',lp).replace('CP',C_).replace('PP','(volatile u32*)p' if C_!='p' else 'p')+'#define PC(x) (%s)(x)\n'%lp)
for v in V:
    a='x->mg = 0x66696f53; Al* al = fn_00acf1b0(t); al->v1(x, 0x10400303, 0, 0); '.replace('66696f53','%08x'%((26217<<16)|28499))
    b='fn_00aca3e8(x); x->ow = t; '+'u32 o; do { o = ld(PC(&t->hd)); x->nx = (X*)o; } while (unlikely(casr(&t->hd, o, (u32)x) != o)); '
    C('00ad1628','P1TP1X',z+v+CASR+FE+'struct T; struct X { X* nx; u32 z[6]; u32 fl; u32 z2[31]; T* ow; u32 z3[15]; u32 mg; };\nstruct T { u32 z[130]; volatile u32 hd; u32 z2[5]; u32 n; };\n'+E1+S1b0+'void f(T* t, X* x) { fn_00acaa14(x, 2, 0); add(PC(&t->n), -1); %s }'%'if (unlikely(x->fl & 0x800)) { %s} else { %s}'%(a,b))
if __name__=='__main__':
    r=par('00ad1628',F['00ad1628'],90); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:12]); print(len(V))
