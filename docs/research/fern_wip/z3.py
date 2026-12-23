import z2; from z2 import *
b2=dict(F['00b5f340'])['a00']; F.clear()
M0=MF['0']; H3=HD.replace('u16 k, b, x;',D3[3]); assert M0 in b2 and H3 in b2
H4='t->cur->cnt = 0; t->cur->pm = t->al(0); bool hs = false; u32 fc = 7; u32 rf = 0; '
ML={'u8':M0.replace('u32 m','u8 m'),'i':M0.replace('u32 m','int m'),'s':M0.replace('u32 m','u16 m'),'c':'u8 m = v & 1 ? 2 : 0; if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; t->put<u8>(5, m);','e':'int m = 0; if (v & 1) m = m | 2; if (v & 2) m = m | 4; if (v & 4) m = m | 1; if (v & 8) m = m | 8; t->put<u8>(5, (u8)m);','p':'u8 m = 0; if (v & 1) m = (u8)(m + 2); if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; t->put(5, m);','2':'u8 m = (v & 1) << 1; if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; t->put(5, m);'}
for mk,mv in ML.items():
  for i,p in enumerate(D3): A_('00b5f340',mk+str(i),b2.replace(M0,mv).replace(H3,H4+p))
  A_('00b5f340',mk+'S',b2.replace(M0,mv).replace(H3,H4+D3[3]).replace('Su s; s.b','s.b').replace(H4,'Su s; '+H4))
  A_('00b5f340',mk+'T',b2.replace(M0,mv).replace(H3,H4+D3[3]).replace('Su s; s.b','s.b').replace(H4,H4+'Su s; '))
if __name__=='__main__': main()
