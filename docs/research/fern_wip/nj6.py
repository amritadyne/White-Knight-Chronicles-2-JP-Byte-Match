import sys,os,itertools,re
import nj5; from nj5 import *
from mam import main
F.clear()
CZ=['return f == 134 ? A * B * 8 : f == 135 ? A * B * 16 : f == 136 ? A * B * 16 : 0;','return f == 134 ? A * (B * 8) : f == 135 ? A * (B * 16) : f == 136 ? (B * 16) * A : 0;','u32 a = A; u32 b = B; return f == 134 ? a * b * 8 : f == 135 ? a * b * 16 : f == 136 ? a * b * 16 : 0;','return A * (f == 134 ? B * 8 : f == 135 ? B * 16 : f == 136 ? B * 16 : 0);','return A * B * bs4(f);','u32 r = 0; if (f == 134) r = A * B * 8; else if (f == 135) r = A * B * 16; else if (f == 136) r = A * B * 16; return r;','switch (f) { case 134: return A * B * 8; case 135: return A * B * 16; case 136: return A * B * 16; default: return 0; }','u32 r; switch (f) { case 134: r = A * B * 8; break; case 135: r = A * B * 16; break; case 136: r = A * B * 16; break; default: r = 0; } return r;','u32 r = A * 8; if (f == 135) r = A * 16; else if (f == 136) r = A * 16; else if (f != 134) r = 0; return r * B;','u32 r; if (f == 134) r = A * 8; else if (f == 135) r = A * 16; else if (f == 136) r = A * 16; else r = 0; return r * B;','u32 r; if (f == 134) r = B * 8; else if (f == 135) r = B * 16; else if (f == 136) r = B * 16; else r = 0; return A * r;']
BD=O['bd'][:4]+O['bd'][4:]+['u32 e = BS; t += (CQ ? A * e : w * k) * (CQ ? B : h);','u32 e = BS; u32 x = w * h * k; if (CQ) x = A * B * e; t += x;','if (CQ) { t += cz(w, h, fmt); } else { t += k * (w * h); }','u32 e = BS; u32 a = A, b = B; t += CQ ? a * b * e : w * h * k;','u32 e = BS; u32 a = A, b = B; if (!CQ) { a = w; b = h; e = k; } t += a * b * e;','u32 e = BS; t += !CQ ? w * h * k : A * B * e;','u32 e = BS; if (!CQ) { t += w * h * k; } else { t += A * B * e; }','u32 e = BS; if (!CQ) { t += w * h * k; continue; } t += A * B * e;']
P=[]
d={k:v[0] for k,v in O.items()}
for cz in CZ:
 for bd in BD:
  if 'cz(' not in bd and 'sz(' not in bd and cz!=CZ[0]: continue
  for ex in (['bs4(fmt)','bs(fmt)','bs2(fmt)','bs3(fmt)'] if 'BS' in bd else ['bs4(fmt)']):
   for lp in (O['lp'][0],O['lp'][3]):
    for cq in O['cq']:
     for mx in O['mc'][:2]:
      P.append(build(dict(d,cz=cz,bd=bd,ex=ex,lp=lp,cq=cq,mc=mx)))
print(len(P))
C('00b76f0c','jjhhb',*P)
if __name__=='__main__': main()
