from rr3 import *
z=open(S+'/u2/last_00a4bd8c.cpp').read(); o='u32 k = ((t ? 48 : 0) + 2); if (w != 65534) { k = 11; if (w != 65535) k = ((t ? 48 : 0) + 3); }'; assert o in z
V=[]
A='{ u32 q1 = t ? 48 : 0; k = q1 + 2; }'; B='{ u32 q1 = t ? 48 : 0; k = q1 + 3; }'; A2='{ k = t ? 48 : 0; k += 2; }'; B2='{ k = t ? 48 : 0; k += 3; }'; A3='k = (t ? 48u : 0u) + 2;'; B3='k = (t ? 48u : 0u) + 3;'; A4='k = op(2, t);'; B4='k = op(3, t);'; A5='k = 2; k |= fg(t);'; B5='k = 3; k |= fg(t);'; A6='k = 2; k += fg(t);'; B6='k = 3; k += fg(t);'
for a,b in ((A,B),(A2,B2),(A3,B3),(A4,B4),(A5,B5),(A6,B6),(A,B2),(A3,B)):
 for f in ('u32 k; if (w == 65534) X else if (w == 65535) k = 11; else Y','u32 k; X if (w != 65534) { k = 11; if (w != 65535) Y }','u32 k; switch (w) { case 65534: X break; case 65535: k = 11; break; default: Y break; }','u32 k; X if (w != 65534) { if (w == 65535) k = 11; else Y }','u32 k; if (w == 65534) goto xx; k = 11; if (w == 65535) goto yy; Y goto yy; xx: X yy:'):
  for op in ('static inline u32 op(u32 b, int t) { return t ? b + 48 : b; }','static inline u32 op(u32 b, int t) { if (t) b += 48; return b; }','static inline u32 op(u32 b, int t) { return b + (t ? 48 : 0); }'):
   if 'op(' not in a and op[-14:]!='? 48 : 0); }': continue
   V.append(z.replace(o,f.replace('X',a).replace('Y',b)).replace('u32 f(u32 h',op+' static inline u32 fg(int t) { return t ? 48 : 0; }\nu32 f(u32 h'))
   V.append(V[-1].replace('int t','bool t').replace('P2Msi ','P2Msb '))
go2('00a4bd8c',V,['-O2'],'u2',900)
