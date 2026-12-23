import z1; from z1 import *
F.clear()
TY['k']='struct Su { u16 a : 8, b : 8; };\n'; TY['l']='struct Su { u8 a, b; };\n'
MF={'0':'u32 m = 0; if (v & 1) m |= 2; if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; t->put<u8>(5, m);','1':'t->put<u8>(5, cv(v));'}
CV='static inline u32 cv(u32 v) { u32 m = 0; if (v & 1) m |= 2; if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; return m; }\nvoid f('
assert MF['0'] in b1
for k in 'abcdkl':
  ty=TY[k]
  for vk in range(2):
   for mk,mv in MF.items():
    u='s.b = rf; s.a = mp(fc); t->put<Su>(12, s);'; h=HD.replace('u16 k, b, x;',D3[3])
    d='Su s; '+h if vk else h; u=u if vk else 'Su s; '+u
    t=b1.replace(TB,u).replace('struct Hd {',ty+'struct Hd {',1).replace(MF['0'],mv).replace('void f(',CV)
    A_('00b5f340',k+str(vk)+mk,t.replace(HD,d))
if __name__=='__main__': main()
