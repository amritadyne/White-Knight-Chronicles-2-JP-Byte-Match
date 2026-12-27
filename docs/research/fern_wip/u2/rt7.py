from rr3 import *
s=open(S+'/u2/rt2.py').read().split("V={")[0]; exec(s)
def D8(d,s): return ''.join('%s.b[%d] = %s[%d]; '%(d,i,s,i) for i in range(8))
a='00a2da24'; V=[]
SG={'u32 s':'j','int s':'i','u64 s':'y','long s':'l'}
for ps,sy in SG.items():
  for sv in ('(const u8*)s','(const void*)s','(const u8*)(u32)s','(const Un*)s'):
   for st in ('const void* s','const u8* s','u32 s','const Un* s','const Un& s'):
     SV=('*'+sv if '&' in st else '(u32)s' if st=='u32 s' else sv)
     S0='&s' if '&' in st else '(const void*)s'
     if st=='const Un& s' and 'Un' not in sv: SV='*(const Un*)s'
     if st=='const Un* s' and 'Un' not in sv: continue
     if st=='const u8* s' and 'u8' not in sv: continue
     for pre in ('','const u8* k = (const u8*)s; '):
      sv2='k' if pre and st in('const void* s','const u8* s') else SV
      h16='static inline void h16(u8* d, %s) { __builtin_memcpy(d, %s, 16); }\n'%(st,S0)
      h8='static inline void h8(u8* d, %s) { u64 v; __builtin_memcpy(&v, %s, 8); fn_00a3cf08(d, v); }\n'%(st,S0)
      b=sw('h8(a->d, %s);'%sv2,'h16(a->d, %s);'%sv2,'h16(a->d, %s); a->v = p | q << 16;'%sv2)
      for ck in (CK+pre,pre+CK):
       for i in (0,1):
        z='u32 f(Ad* a, u32 t, %s, u16 p, u32 q) { %s }'%(ps,ck+I+b)
        if i: z='static inline u32 g(Ad* a, u32 t, %s, u16 p, u32 q) { %s }\nu32 f(Ad* a, u32 t, const u8* s, u16 p, u32 q) { return g(a, t, (%s)s, p, q); }'%(ps,ck+I+b,ps[:-2] if ps!='int s' else 'int')
        V.append(H+h16+h8+z+'\n// as ._Z1fP2Adj%stj %s\n'%('PKh' if i else sy,a))
V=list(dict.fromkeys(V)); r,D=bat.score(a,V,fl=['-O2']); import collections; print(collections.Counter(r)); m=sorted(range(len(V)),key=lambda i:r[i]); 
for x in sorted(set(r))[:4]: i=r.index(x); print(x,V[i][-850:]); bat.show(a,D[i],700)
