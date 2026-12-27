import pz7
from pz7 import *
L=[];T=[]
base=g5(dict(c0,SV=o1['SV'][2],T=o1['T'][1]))
hd='int f(const u8* s, Bf* d) { const char* q = (const char*)s; char* p = d->a; char* e = p + 256;'
assert hd in base
for sg,pp,dc in (('u8* d','(char*)d','(u8*)p @ d'),('u32 d','(char*)d','(u32)p @ d'),('Bf* d','d->a','(Bf*)p @ d'),('Bf* d','(char*)d','(Bf*)p @ d'),('Bf* d','&d->a[0]','p @ &d->a[0]'),('u8* d','(char*)d','p @ (char*)d'),('s8* d','(char*)d','(s8*)p @ d'),('void* d','(char*)d','(void*)p @ d'),('Bf& d','d.a','p @ d.a'),('Bf& d','d.a','(Bf*)p @ &d'),('char* d','d','p @ d')):
  for ee in ('p + 256','(char*)d + 256','(char*)(d + 256)','(char*)(d + 1)'):
    for od in (0,1):
      x=base.replace(hd,'int f(const u8* s, %s) { '%sg+('const char* q = (const char*)s; char* p = %s; '%pp if od==0 else 'char* p = %s; const char* q = (const char*)s; '%pp)+'char* e = %s;'%(ee if 'Bf& d' not in sg else ee.replace('d +','&d +')))
      x=x.replace('p == d->a',dc.replace('@','==')).replace('p > d->a',dc.replace('@','>'))
      x=x.replace('--(u8*)p','(u8*)--p').replace('--(u32)p','(u32)--p').replace('--(Bf*)p','(Bf*)--p').replace('--(s8*)p','(s8*)--p').replace('--(void*)p','(void*)--p')
      L.append(x);T.append((sg,pp,dc,ee,od))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print('RR',[(r[i],T[i]) for i in o][:12]); bat.show(a,O[o[0]],2000); open(S+'/keep/f85a8.cpp','w').write(L[o[0]]); print(L[o[0]][-1300:])
