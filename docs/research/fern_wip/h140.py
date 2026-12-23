exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
W='#include "wkc2.h"\n'
P2=lambda n,args,ex:'extern "C" { static __attribute__((noinline%s)) %s stub_%s(%s) { %s r; __asm__ volatile ("" : "=r"(r)%s); return r; }\n'
# 4253fc: index of the largest of n signed bytes, n returned on failure
for a,n in ((0x4253fc,3),(0x42549c,4)):
  B=[]
  for rt in ('int','u8'):
   for loop in ('int best = 0; int at = 3; for (int i = 0; i < N; i++) { if (l[i] > best) { best = l[i]; at = i; } } return at;','s8 best = 0; int at = 3; for (int i = 0; i < N; i++) { if (l[i] > best) { best = l[i]; at = i; } } return at;','s8 best = 0; u8 at = 3; for (int i = 0; i < N; i++) { if (l[i] > best) { best = l[i]; at = i; } } return at;','s8 best = 0; u8 at = 3; for (u8 i = 0; i < N; i++) { if (best < l[i]) { best = l[i]; at = i; } } return at;','int best = 0; u8 at = 3; for (int i = 0; i < N; i++) { if (l[i] > best) { best = l[i]; at = i; } } return at;','s8 best = 0; int at = 3; for (int i = 0; i < N; i++) { if (best < l[i]) { best = l[i]; at = i; } } return at;','s8 best = 0; u8 at = 3; for (u32 i = 0; i < N; i++) { if (best < l[i]) { best = l[i]; at = i; } } return at;'):
    for pre in ('s8 l[SZ]; if (!stub_00425324(a, l)) return 3; ','struct { s8 v[SZ]; } b; s8* l = b.v; if (!stub_00425324(a, l)) return 3; '):
     for st in ('bool','int','u8'):
      for sz in (n,n+1,8,16):
       for ty in ('int','u8'):
        T_=pre.replace('SZ',str(sz))+loop
        B.append((st,f'{ty} fn_{a:08x}(int a) {{ {T_} }}'.replace('N',str(n)).replace('u8 at','u8 at')))
  T={}
  for i,(st,b) in enumerate(B): T[str(i)]=W+f'extern "C" {{ static __attribute__((noinline)) {st} stub_00425324(int a, s8* l) {{ {st} r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(l)); return r; }}\n'+b+' }\n'
  sv(a,T,2)
