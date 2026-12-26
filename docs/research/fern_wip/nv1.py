import re,itertools,os; from ng5 import *
from par import par
F.clear()
HD='#include "wkc2.h"\n#include <altivec.h>\n'
D={}
for mc in ('void* fn_00bc8580(void*, const void*, unsigned long)','int fn_00bc8580(u32, u32, u32)','void* fn_00bc8580(void*, const void*, u32)'):
 for ps in (('void* d','const void* s','u32 n'),('u32 d','u32 s','u32 n')):
  for it in ('u32','int'):
   for k in range(4):
    def lp(ty,sh):
        body={0:'%s* p = (%s*)d; const %s* q = (const %s*)s; for (%s i = 0; i < CNT; i++) p[i] = q[i];'%(ty,ty,ty,ty,it),
              1:'for (%s i = 0; i < CNT; i++) ((%s*)d)[i] = ((const %s*)s)[i];'%(it,ty,ty),
              2:'%s c = CNT; for (%s i = 0; i < c; i++) ((%s*)d)[i] = ((const %s*)s)[i];'%('u32',it,ty,ty),
              3:'%s c = CNT; %s* p = (%s*)d; const %s* q = (const %s*)s; for (%s i = 0; i < c; i++) p[i] = q[i];'%('u32',ty,ty,ty,ty,it)}[k]
        return body.replace('CNT','(n >> %d)'%sh if it=='u32' else '(int)(n >> %d)'%sh)
    al=lambda m:'(((u32)s & %d) == 0 && ((u32)d & %d) == 0 && (n & %d) == 0)'%(m,m,m)
    call='fn_00bc8580((T0)d, (T1)s, n);' if 'u32, u32, u32' not in mc else 'fn_00bc8580((u32)d, (u32)s, n);'
    call=call.replace('T0','void*').replace('T1','const void*')
    sig='Pv'+'PKv'+'j' if 'void' in ps[0] else 'jjj'
    C('00b89410',sig,HD+'extern "C" %s;\nvoid f(%s) { if %s { %s } else if %s { %s } else if %s { %s } else %s }'%(mc,', '.join(ps),al(15),lp('vector unsigned char',4),al(7),lp('u64',3),al(3),lp('u32',2),call))
os.environ['FL']='-O3 -maltivec'
if __name__=='__main__': r=par('00b89410',F['00b89410'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
