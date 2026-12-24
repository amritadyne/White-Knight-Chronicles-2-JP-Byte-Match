import mo7; from mo7 import F as F7
from mab import *
A7={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
def pre(*v): return 'extern "C" void fn_00b2dde8(void*);\ntypedef void* __attribute__((may_alias)) vptr_t;\n#define VP(p, x) *(vptr_t*)(p) = (void*)(x)\n'+''.join('extern char v%d[] __asm__("lbl_%s");\n'%(i,x) for i,x in enumerate(v))+'struct Pr { u32 a, b; };\n'
PR=['static inline void pr(Pr* p) { p->a = 0; p->b = 0; }\n','static inline void pr(Pr* p) { p->b = 0; p->a = 0; }\n']
RO='struct Ro { void* v; int rc; };\nstatic inline void ro(Ro* p) { fn_00b2dde8(p); VP(p, v0); }\n'
P=[]
for pr in PR:
 for b in ('struct T { Ro r; Pr p; int f16; };\nvoid f(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); VP(t, v2); t->f16 = 0; }','struct T { Ro r; Pr p; int f16; };\nstatic inline void b(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); }\nvoid f(T* t) { b(t); VP(t, v2); t->f16 = 0; }','struct T { Ro r; Pr p; int f16; };\nstatic inline void b(T* t) { ro(&t->r); VP(t, v1); pr(&t->p); }\nvoid f(T* t) { b(t); VP(t, v2); t->f16 = 0; }','struct T { Ro r; Pr p; int f16; };\nstatic inline void b(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); }\nvoid f(T* t) { b(t); t->f16 = 0; VP(t, v2); }'):
  P.append(pre('01366958','01367c10','01367780')+pr+RO+b)
C('00b69540 00b696b0','P1T',*P)
G8='static inline u32 h(u32 x) { switch (x) { %s } return 6; }\n'%' '.join('case %d: return %d;'%(i,v) for i,v in enumerate((6,1,2,3,4,5,6,7)))
P=[]
for o in it.permutations(('VP(t, v1);','t->c = c;','t->d = d;')):
 o=' '.join(o)
 for b in ('static inline void b(T* t, int c, int d) { ro(&t->r); %s }\nvoid f(T* t, u32 k, int c, int d) { b(t, c, d); VP(t, v2); t->k = h(k); }','static inline void b(T* t, int c, int d) { ro(&t->r); %s VP(t, v2); }\nvoid f(T* t, u32 k, int c, int d) { b(t, c, d); t->k = h(k); }'):
  P.append(pre('01367238','013672b0','01367268')+RO+G8+'struct T { Ro r; int d, c; u32 k; };\n'+b%o)
C('00b4b034 00b4aecc','P1Tjii',*P)
V3='struct V3 { u32 a, b, c; };\n'
VZ=['static inline void vz(V3* p) { p->a = 0; p->b = 0; p->c = 0; }\n','static inline void vz(V3* p) { p->c = 0; p->a = 0; p->b = 0; }\n']
for a,v2,fl in (('00b23b30','01366c38',('f36','f48','f40','f44')),('00b23a90 00b23cfc','01366c78',('f36','f52','f40','f44','f48')),('00b23d9c 00b23e40','01366c00',('f36','f56','f40','f44','f48','f52'))):
 P=[]
 n=len(fl); T='struct T { Ro r; Pr p; u32 f16, f20; V3 v; u32 f36, f40, f44, f48, f52, f56; };\n'
 for pr in PR:
  for vz in VZ:
   for oo in (' '.join('t->%s = 0;'%x for x in fl),' '.join('t->%s = 0;'%x for x in sorted(fl)),' '.join('t->%s = 0;'%x for x in (fl[1],fl[0])+fl[2:])):
    for b in ('static inline void b(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); t->f16 = 0; t->f20 = 0; }\nvoid f(T* t) { b(t); vz(&t->v); VP(t, v2); %s }','static inline void b(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); t->f16 = 0; t->f20 = 0; vz(&t->v); }\nvoid f(T* t) { b(t); VP(t, v2); %s }','static inline void b(T* t) { ro(&t->r); pr(&t->p); VP(t, v1); t->f16 = 0; t->f20 = 0; }\nvoid f(T* t) { b(t); VP(t, v2); vz(&t->v); %s }'):
     P.append(pre('01366948','01366c28',v2)+pr+V3+vz+RO+T+b%oo)
 C(a,'P1T',*P)
C5='struct T { Ro r; int f8, f12, f16, f20, f24, f28, f32, f36, f40; float f44; int f48; Pr p; };\n'
P=[]
for pr in PR:
 for o in ('t->f48 = 0; t->f36 = 6; t->f44 = -1.5f; t->f16 = 1; t->f32 = 0; t->f40 = 2; t->f8 = 1; t->f12 = 1; t->f20 = 0; t->f24 = 0; t->f28 = 0;','t->f8 = 1; t->f12 = 1; t->f16 = 1; t->f20 = 0; t->f24 = 0; t->f28 = 0; t->f32 = 0; t->f36 = 6; t->f40 = 2; t->f44 = -1.5f; t->f48 = 0;','t->f16 = 1; t->f32 = 0; t->f40 = 2; t->f8 = 1; t->f12 = 1; t->f20 = 0; t->f24 = 0; t->f28 = 0; t->f36 = 6; t->f44 = -1.5f; t->f48 = 0;'):
  for b in ('ro(&t->r); VP(t, v1); pr(&t->p); %s','ro(&t->r); pr(&t->p); VP(t, v1); %s'):
   P.append(pre('01366968','01366998')+pr+RO+C5+'void f(T* t) { %s }'%b%o)
C('00b0c440 00b0c4dc','P1T',*P)
F['00b2b1b0']=[(k,s.replace('void f(Pl* p, u32 h) {','void f(Pl** pp, u32 h) { Pl* p = *pp;').replace('00b2aec8','00b2b1b0').replace('P2Plj','PP2Plj')) for k,s in A7['00b2aec8']]
if __name__=='__main__': main()
