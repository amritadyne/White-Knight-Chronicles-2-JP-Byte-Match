import y2; from y2 import *
o=dict(F['00b5fd84'])['20w0']; F.clear()
a0='u16 k, b, x; while' if 'u16 k, b, x; while' in o else None
a1=D2[1]; b1='u16 x, k, b;'; assert a1 in o and b1 in o
for i,p in enumerate(D2):
  for j,q in enumerate(D2):
    A_('00b5fd84','%d%d'%(i,j),o.replace(b1,'@B').replace(a1,'@A').replace('@A',p).replace('@B',q))
z0=C0['2']; assert z0 in o
for k,v in {'x':'void z() { f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; next = 0; }','y':'void z() { f0 = 0; next = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; }','w':'void z() { f0 = f4 = f8 = 0; f12 = f16 = 0; next = 0; }','v':'void z() { f16 = 0; f12 = 0; f8 = 0; f4 = 0; f0 = 0; next = 0; }','u':'void z() { f12 = 0; f16 = 0; next = 0; f0 = 0; f4 = 0; f8 = 0; }','t':'void z() { f0 = 0; f4 = 0; f8 = 0; next = 0; f12 = 0; f16 = 0; }'}.items(): A_('00b5fd84',k,o.replace(z0,v))
if __name__=='__main__': main()
