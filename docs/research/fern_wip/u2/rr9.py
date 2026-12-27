from rr3 import *
z=open(S+'/u2/last_00a4bd8c.cpp').read(); o='int k = t ? 50 : 2; if (w != 65534) { k = 11; if (w != 65535) k = t ? 51 : 3; }'; assert o in z
V=[]
for x in ('(t ? 48 : 0) + 2|(t ? 48 : 0) + 3','(t ? 48 : 0) | 2|(t ? 48 : 0) | 3','(t != 0 ? 0x30 : 0) + 2|(t != 0 ? 0x30 : 0) + 3','tt + 2|tt + 3','t ? 50 : 2|t ? 51 : 3','(-(t != 0) & 48) + 2|(-(t != 0) & 48) + 3'):
 a,b=x.split('|') if x.count('|')==1 else (x.split('| 2|')[0]+'| 2',x.split('| 2|')[1])
 for f in ('int k; if (w == 65534) k = A; else if (w == 65535) k = 11; else k = B;','int k = A; if (w != 65534) { k = 11; if (w != 65535) k = B; }','int k = w == 65534 ? A : w == 65535 ? 11 : B;','int k; if (w == 65535) k = 11; else if (w == 65534) k = A; else k = B;','int k = A; if (w != 65534) k = w == 65535 ? 11 : B;','int k = 11; if (w == 65534) k = A; else if (w != 65535) k = B;'):
  g=f.replace('A','('+a+')').replace('B','('+b+')')
  if 'tt' in a: g='int tt = t ? 48 : 0; '+g
  for kt in ('int k','u8 k','u32 k'):
   V.append(z.replace(o,g.replace('int k',kt)))
   V.append(V[-1].replace('int t)','bool t)').replace('P2Msi ','P2Msb '))
go2('00a4bd8c',V,['-O2'],'u2',900)
