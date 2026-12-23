import hy5; from hy5 import *
F.clear()
E2=['s[l - (k + 1)]','(s - k)[l - 1]','(s - 1 - k)[l]','(s - 1)[l - k]','*(s - k + l - 1)','*(s + (l - k) - 1)','(s + l)[-1 - (int)k]','(s + l)[~k]','*(s + l - (k + 1))','(s + l - 1)[-(int)k]','*(&s[l] - 1 - k)','*(&s[l - 1] - k)','*(const u8*)((u32)s + l - 1 - k)','*(const u8*)((u32)s + (l - 1 - k))','*((const u8*)s + (int)(l - 1 - k))','s[(int)l - 1 - (int)k]','s[(int)(l - k) - 1]']
for a,e in enumerate(E2):
  for b,(k0,x) in enumerate((('u32','u32'),('int','int'),('u32','int'))):
    t=z1.replace('s[l - 1 - k]',e).replace('u32 l = z[i]; for (u32 k = 0; k < l; k++)','%s l = z[i]; for (%s k = 0; k < l; k++)'%(k0,x))
    A_('00b16bcc','%d_%d'%(a,b),t)
    A_('00b16bcc','%d_%dq'%(a,b),t.replace('d[k] =','*(d + k) =').replace('d += l;','d = &d[l];'))
if __name__=='__main__': main()
