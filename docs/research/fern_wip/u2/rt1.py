from rr3 import *
H='#include "wkc2.h"\ntypedef unsigned long long u64;\nextern "C" void* memset(void*, int, unsigned long);\nstruct Vv { u32 a, b; }; struct Ad { u32 t; u8 d[16]; u32 v; }; struct A4 { u32 t; u32 d[4]; u32 v; }; struct A6 { u32 t; union { u8 d[16]; u32 w[4]; } ; union { u32 v; u16 h[2]; }; };\nextern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }\n'
C=lambda n,d,s:'__builtin_memcpy(%s, %s, %d);'%(d,s,n)
def bodies(c1,c2,c3):
    for chk in ('if (!a || !(u32)s) return 3;','if (!a) return 3; if (!s) return 3;','if (!a || !s) return 3;','if (__builtin_expect(!a, 0) || (int)s == 0) return 3;','if (!a || !*&s) return 3;'):
     for init in ('a->t = t; w[3] = 0; w[0] = 0; w[1] = 0; w[2] = 0; a->v = p;','a->t = t; ((A4*)a)->d[3] = 0; ((A4*)a)->d[0] = 0; ((A4*)a)->d[1] = 0; ((A4*)a)->d[2] = 0; a->v = p;','a->t = t; memset(a->d, 0, 16); a->v = p;','a->t = t; ((A4*)a)->d[0] = 0; ((A4*)a)->d[1] = 0; ((A4*)a)->d[2] = 0; ((A4*)a)->d[3] = 0; a->v = p;','a->v = p; a->t = t; ((A4*)a)->d[0] = 0; ((A4*)a)->d[1] = 0; ((A4*)a)->d[2] = 0; ((A4*)a)->d[3] = 0;'):
      ii=init.replace('w[','((u32*)a->d)[') 
      for x in (0,1,2):
       d='a->d' if x==0 else 'd'
       pre='' if x==0 else 'u8* d = a->d; '
       sw='switch (t) { case 1: case 2: case 3: %s return 0; case 4: case 5: %s return 0; case 6: case 7: %s return 0; default: return 3; }'%(c1,c2,c3)
       if x: sw=sw.replace('a->d','d')
       yield chk+' '+(pre+ii if x==1 else ii+' '+pre)+' '+sw
W={'00a2d7e4':[(C(16,'a->d','s'),'{ %s v; fn_00a3cfac(&v, s); '%T+C(8,'a->d','&v')+' }','{ %s v; fn_00a3cfac(&v, s); '%T+C(8,'a->d','&v')+o+' }') for T in ('u64','Vv') for o in (' a->v = p | q << 16;',' a->v |= q << 16;')],
 '00a2da24':[('{ u64 v; '+C(8,'&v','s')+' fn_00a3cf08(a->d, v); }',C(16,'a->d','s'),C(16,'a->d','s')+o) for o in (' a->v = p | q << 16;',' a->v |= q << 16;')]}
import sys
for a,cs in W.items():
    V=[]
    for c in cs:
     for b in bodies(*c):
      for sig in ('Ad* a, u32 t, const u8* s, u16 p, u32 q','Ad* a, u32 t, const u8* s, u16 p, u16 q'):
        V.append(H+'u32 f(%s) { %s }\n// as %s %s\n'%(sig,b,'._Z1fP2AdjPKht'+('j' if 'u32 q' in sig else 't'),a))
    V=list(dict.fromkeys(V)); go2(a,V,['-O2'],'u2',700)
