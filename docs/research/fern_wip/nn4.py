import warnings; warnings.simplefilter('ignore')
import nm3,re; from nm3 import *
from nd6 import SC
F.clear()
H=H.replace('union W4','extern "C" int fn_00b75ba0(u64, u64, u32*, int, u32*, u32*); extern "C" int fn_0105b008(void*); extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16); extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);\nunion W4',1)
P=[]
# 00b76130(q, tq, *out, val, flag)
for r in ('int r = CA; if (r) return r;','int r = CA; if (r != 0) return r;'):
 for st in ('*o = i;  ((u64*)((u32)t + 128))[i] = v;','*o = i; *(u64*)((u32)t + 128 + i * 8) = v;','((R*)(u32)t)->d[i] = v; *o = i;','*o = i; ((R*)(u32)t)->d[i] = v;'):
  for nd in ('if (fl) return fn_01059508(q); return r;','if (fl) r = fn_01059508(q); return r;','if (!fl) return r; return fn_01059508(q);'):
   for dc in ('u64 bk[4]; u32 i, x, y;','u32 y, x, i; u64 bk[4];','u32 x, y, i; u64 bk[4];'):
    for ca in ('fn_00b75ba0(q, t, &i, 0, &x, &y)',):
     for sg in ('u64 q, u64 t, u32* o, u64 v, int fl','Q* q, Q* t, u32* o, u64 v, int fl'):
      b=H+'struct R { u8 z[128]; u64 d[256]; };\nint f(%s) { %s fn_0105b008(bk); %s %s %s }'%(sg,dc.replace('[4]','[2]'),r.replace('CA',ca),st,nd)
      if 'Q* q' in sg: b=b.replace('fn_00b75ba0(q, t','fn_00b75ba0((u32)q, (u32)t').replace('fn_01059508(q)','fn_01059508((u32)q)')
      P.append((sg[0],b))
C('00b76130','yyPjyi',*[b for a,b in P if a=='u']);C('00b76130','P1QS0_Pjyi',*[b for a,b in P if a=='Q'])
if __name__=='__main__': main()
