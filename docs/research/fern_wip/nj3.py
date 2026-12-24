import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
x2='case 130: case 131: case 132: case 139: case 143: case 146: case 147: case 148: case 151: case 152: case 153: case 157:'
x4='case 133: case 144: case 145: case 149: case 156: case 158: case 159: case 173: case 174:'
H='extern "C" u32 fn_0105ab08(u32);\n'
for ft in ('u8','E'):
 for cq in ('fmt >= 134 && fmt <= 136','(u8)(fmt - 134) <= 2','cm(fmt)','cm2(fmt)'):
  for cs in ('switch (fmt) { case 134: r = b * 8; break; case 135: r = b * 16; break; case 136: r = b * 16; break; default: r = 0; }','if (fmt == 134) r = b * 8; else if (fmt == 135) r = b * 16; else if (fmt == 136) r = b * 16; else r = 0;','u32 k = 0; if (fmt == 134) k = 8; else if (fmt == 135) k = 16; else if (fmt == 136) k = 16; r = b * k;'):
   for bw in ('(w + 3) / 4','(w + 3) >> 2'):
    for ord_ in (0,1):
     L=[x2+' r = w * 2; break;',x4+' r = w * 4; break;','case 154: r = w * 8; break;','case 155: r = w * 16; break;','case 129: r = w; break;']
     O_=[L,[L[4],L[0],L[1],L[2],L[3]]][ord_]
     for tl in ('if (t) return fn_0105ab08(r); if (a) return (r + 63) & ~63; return r;','if (t) r = fn_0105ab08(r); else if (a) r = (r + 63) & ~63; return r;','if (t) return fn_0105ab08(r); if (a) r = (r + 63) & ~63; return r;','if (t) return fn_0105ab08(r); return a ? (r + 63) & ~63 : r;'):
      P.append((ft,SA+H+'enum E { E1 = 129, E2 = 174 };\nstatic inline bool cm(%s f) { return f >= 134 && f <= 136; }\nstatic inline bool cm2(%s f) { switch (f) { case 134: case 135: case 136: return true; } return false; }\nu32 f(u32 w, %s fmt, bool t, bool a) { u32 r; if (%s) { u32 b = %s; %s } else { switch (fmt) { %s default: r = 0; } } %s }'%(ft,ft,ft,cq,bw,cs,' '.join(O_),tl)))
C('00b777dc','jhbb',*[s for t,s in P if t=='u8'])
if __name__=='__main__': main()
