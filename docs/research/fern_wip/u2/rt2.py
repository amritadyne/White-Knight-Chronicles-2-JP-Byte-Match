from rr3 import *
H='#include "wkc2.h"\ntypedef unsigned long long u64;\nstruct B4 { u8 b[4]; }; struct Un { u8 d[16]; }; struct Ad { u32 t; union { u8 d[16]; u32 w[4]; Un u; }; u32 v; };\nextern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }\n'
I='a->t = t; a->w[0] = 0; a->w[1] = 0; a->w[2] = 0; a->w[3] = 0; a->v = p; '
CK='if (!a || !s) return 3; '
def sw(c1,c2,c3): return 'switch (t) { case 1: case 2: case 3: %s return 0; case 4: case 5: %s return 0; case 6: case 7: %s return 0; default: return 3; }'%(c1,c2,c3)
V={'00a2d7e4':[],'00a2da24':[]}
for a in V:
  for DT in ('u8* d','void* d','Un* d','Un& d','Ad* a'):
   for ST in ('const u8* s','const void* s','u32 s'):
    for K in (0,1,2):
     for ps in ('const u8* s','const void* s','u32 s','int s'):
      D='&d' if '&' in DT else 'a->d' if 'Ad' in DT else 'd'
      A='a' if 'Ad' in DT else 'a->u' if '&' in DT else '&a->u' if 'Un' in DT else 'a->d'
      sv='(const void*)s' if ST=='u32 s' else 's'
      pv=('(const u8*)s' if ST=='const u8* s' else '(const void*)s' if 'void' in ST else '(u32)s')
      h16='static inline void h16(%s, %s) { __builtin_memcpy(%s, %s, 16); }\n'%(DT,ST,D,sv)
      if a=='00a2d7e4': h8='static inline void h8(%s, %s) { u64 v; fn_00a3cfac(&v, %s); __builtin_memcpy(%s, &v, 8); }\n'%(DT,ST,sv,D); c1,c2,c3='h16','h8','h8'
      else: h8='static inline void h8(%s, %s) { u64 v; __builtin_memcpy(&v, %s, 8); fn_00a3cf08(%s, v); }\n'%(DT,ST,sv,D); c1,c2,c3='h8','h16','h16'
      cc=lambda h:'%s(%s, %s);'%(h,A,pv)
      b=sw(cc(c1),cc(c2),cc(c3)+' a->v = p | q << 16;')
      sg='Ad* a, u32 t, %s, u16 p, u32 q'%ps; sy='._Z1fP2Adj%stj'%{'const u8* s':'PKh','const void* s':'PKv','u32 s':'j','int s':'i'}[ps]
      if K==0: z=h16+h8+'u32 f(%s) { %s }'%(sg,CK+I+b)
      if K==1: z=h16+h8+'static inline u32 g(%s) { %s }\nu32 f(%s) { %s return g(a, t, s, p, q); }'%(sg,I+b,sg,CK)
      if K==2: z=h16+h8+'static inline u32 g(%s) { %s }\nu32 f(%s) { return g(a, t, s, p, q); }'%(sg,CK+I+b,sg)
      V[a].append(H+z+'\n// as %s %s\n'%(sy,a))
for a in V: go2(a,V[a],['-O2'],'u2',900)
