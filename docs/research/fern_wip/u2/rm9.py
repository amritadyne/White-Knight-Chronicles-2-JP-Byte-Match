import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
for c in ('!p || !(q = p->a) || p->b <= 3 || n > 8',):
 for t in ('if (C || A != 0) return -1; return B != 0 ? -1 : 4;','if (C || A != 0) return -1; return B == 0 ? 4 : -1;','if (C || A != 0) return -1; int r = 4; if (B != 0) r = -1; return r;','if (C || A != 0 || B != 0) goto e; return 4; e: return -1;','if (!(C) && A == 0) { if (B == 0) return 4; } return -1;','if (!(C) && A == 0 && B == 0) return 4; else return -1;','int r = -1; if (!(C) && A == 0 && B == 0) r = 4; return r;','if (!(C) && A == 0) { int r = 4; if (B != 0) goto e; return r; } e: return -1;','if (!(C)) { if (A == 0) { if (B != 0) return -1; return 4; } } return -1;','if (C) return -1; if (A == 0) { if (B == 0) return 4; } return -1;','if (C) goto e; if (A == 0) { if (B != 0) goto e; return 4; } e: return -1;'):
  for z in (' != 0','','x'):
   b=t.replace('C',c).replace('A','fn_00a40438(q, n)').replace('B','fn_00a40438(q + 2, 0)')
   if z=='': b=b.replace(' != 0','')
   if z=='x': b=b.replace(' == 0',' <= 0')
   V.append(W+'struct Bu { u8* a; u32 b; };\nextern "C" int fn_00a40438(u8*, u16);\nint f(Bu* p, u32 n) { u8* q; %s }\n// as ._Z1fP2Buj 00a771a0\n'%b)
fl.fl('00a771a0',V)
