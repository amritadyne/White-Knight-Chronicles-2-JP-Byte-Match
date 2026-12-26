import oc7; from oc7 import *
OF={a:[x[1] for x in v] for a,v in F.items()}; F.clear()
A3=['''#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
''']
A3.append(A3[0].replace('return r == o; }','return r == o; }\nstatic inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }',1).replace('!cas(p, o, o + d)','casr(p, o, o + d) != o').replace('!cas(p, o, o | f)','casr(p, o, o | f) != o'))
A3[0]=A3[0].replace('static inline void add','static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }\nstatic inline void add',1)
for a in ('00ad1628','00ad536c','00ad8024'):
  seen=set()
  for s in OF[a]:
    q=s
    for k in ('#include <ppu_intrinsics.h>','static inline u32 ld(','static inline bool cas(','static inline void add(','static inline u32 add(','static inline u32 casr(','static inline void orf('):
      q=re.sub(r'(?m)^'+re.escape(k)+r'.*\n','',q)
    q=re.sub(r'(?m)^\w* ?(do \{ u32 r = __lwarx.*)\n','',q)
    for h in A3:
      x=q.replace('#define likely','%%H%%\n#define likely',1) if 0 else q
      i=x.index('#define unlikely'); i=x.index('\n',i)+1
      x=x[:i]+h+x[i:]
      if x not in seen: seen.add(x); F.setdefault(a,[]).append(('',x))
U_='struct U { u16 a, b; };\n'; MM='struct M { u32 z[10]; };\n'
for h in A3:
  for w in range(4):
   lk='fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);'
   p1='volatile u32* p = &t->n; ' if w&1 else ''; g='ld(p)' if w&1 else 'ld(&t->n)'; d='add(p, -1); ' if w&1 else 'add(&t->n, -1); '
   C('00ad1770','P1T1U',z+h+FE+U_+MM+'struct T { u32 z[50]; M m; M c; u8 z2[76]; bool fl; u8 z4[99]; u32 n; };\nvoid f(T* t, U u) { if (likely(fn_00c5f334(t))) { %s } }'%(lk%('%sif (%s != 0) { %st->fl = true; fn_00adfcd8(&t->c); }'%(p1,g,d))))
   b=['if (likely(fn_00c5f334(t))) { %sif (%s != 0) { %s } }','if (!likely(fn_00c5f334(t))) return; %sif (%s == 0) return; %s'][w>>1]
   C('00ad5848','P1T1U',z+h+FE+U_+MM+'struct T { u32 z[50]; M m; M c; u32 z2[20]; u32 n; };\nvoid f(T* t, U u) { %s }'%(b%(p1,g,lk%(d+'fn_00adfcd8(&t->c);'))))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
