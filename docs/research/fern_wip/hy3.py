import hy2; from hy2 import *
z0=z; F.clear()
SL='for (u32 i = 0; i < c; i++) t += z[i];'; assert SL in z0
import itertools
for (ct,s1,b,h,lt,sf) in itertools.product(('u32','int'),(SL,SL.replace('i < c','i != c')),(BS[0],BS[1],BS[12],BS[14]),HD[:2],('u32','int'),(0,1,2)):
  x=b.replace('u32 l =',lt+' l =')
  if sf==1: x=x.replace('s += l;','s = &s[l];')
  if sf==2: x=x.replace('s += l; d += l;','d += l; s += l;')
  t=z0.replace(B,h+' { '+x+' }').replace(SL,s1).replace('const u32* z, u32 c)','const u32* z, int c)' if ct=='int' else 'const u32* z, u32 c)').replace('const u32* z, int c)','const u32* z, %s c)'%ct).replace('int c = 0;',ct+' c = 0;')
  A_('00b16bcc','%s%d%d%d%s%d'%(ct[0],'!=' in s1,BS.index(b),'!=' in h,lt[0],sf),t)
if __name__=='__main__': main()
