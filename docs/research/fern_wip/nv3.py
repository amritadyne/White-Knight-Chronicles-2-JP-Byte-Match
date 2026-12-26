import nv1; from nv1 import *
F.clear()
import re
# split: bad cases return through a shared memcpy; address tests on locals
def lp(ty,sh): return 'for (u32 i = 0; i < (n >> %d); i++) ((%s*)d)[i] = ((const %s*)s)[i];'%(sh,ty,ty)
PRE=['','u32 a = (u32)s, b = (u32)d; ','u32 b = (u32)d, a = (u32)s; ','const u8* a = (const u8*)s; u8* b = (u8*)d; ','u8* b = (u8*)d; const u8* a = (const u8*)s; ']
for pre in PRE:
 for lpv in range(3):
  for mc in ('void* fn_00bc8580(void*, const void*, unsigned long)','int fn_00bc8580(u32, u32, u32)'):
   for al_ in range(3):
    A,B=('s','d') if not pre else ('a','b')
    x=lambda m:['(((u32)%s & %d) == 0 && ((u32)%s & %d) == 0 && (n & %d) == 0)'%(A,m,B,m,m),'(!((u32)%s & %d) && !((u32)%s & %d) && !(n & %d))'%(A,m,B,m,m),'((u32)%s %% %d == 0 && (u32)%s %% %d == 0 && n %% %d == 0)'%(A,m+1,B,m+1,m+1)][al_]
    def l(ty,sh):
        s_=lp(ty,sh)
        if lpv==1 and pre: s_=s_.replace('((%s*)d)'%ty,'((%s*)b)'%ty).replace('((const %s*)s)'%ty,'((const %s*)a)'%ty)
        if lpv==2 and pre: s_=s_.replace('((const %s*)s)'%ty,'((const %s*)a)'%ty)
        return s_
    if lpv and not pre: continue
    call='fn_00bc8580(d, s, n);' if 'void*' in mc else 'fn_00bc8580((u32)d, (u32)s, n);'
    C('00b89410','PvPKvj',HD+'extern "C" %s;\nvoid f(void* d, const void* s, u32 n) { %sif %s { %s } else if %s { %s } else if %s { %s } else %s }'%(mc,pre,x(15),l('vector unsigned char',4),x(7),l('u64',3),x(3),l('u32',2),call))
if __name__=='__main__': r=par('00b89410',F['00b89410'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
