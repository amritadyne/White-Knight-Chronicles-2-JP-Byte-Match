import nl1; from nl1 import *
A=[body(s) for l,s in F['00b850ac'][32:33]]; B=[body(s) for l,s in F['00b78d88']]
F.clear()
from mam import main
z=A[0]
P=[]
for v in (z.replace('{  for (int x','{ const u8* q_ = s; for (int x'),):
  i=v.index('const u8* q_ = s; '); h,tl=v[:i+18],v[i+18:]
  k=re.sub(r'\bs\[x \* 4 \+ k\]','q_[k]',tl); k=re.sub(r'\bs\[x \* 4 \+ ([0-3])\]',r'q_[\1]',k)
  P+= [h+k, (h+tl.replace('s[x','q_[x'))]
  P.append((h+k).replace('q_[k]; ','q_[k]; q_ += 4; ')); P.append((h+k).replace('q_[k];','*q_++;'))
  P.append((h+k).replace('for (int k = 0; k < 4; k++) *','{ for (int k = 0; k < 4; k++) *').replace('q_[k];','q_[k]; q_ += 4; }'))
P+=[p.replace('s += 64; d += 64;','d += 64; s += 64;') for p in P]
C('00b850ac','PKhPh',*P); C('00b850ac','PKhj',*P)
C('00b78d88','P1TP2Tg',*[b.replace('u32 z2[102]','u32 z2[174]') for b in B])
P=[]
for i in ('int r = fn_01057a28(67); if (r == E) return X; if (r != 0) return r; fn_0105a008(&tv); return r;','int r = fn_01057a28(67); if (r == E) r = X; else { if (r != 0) return r; fn_0105a008(&tv); } return r;','int r = fn_01057a28(67); if (r == E) return X; if (__builtin_expect(r == 0, 1)) fn_0105a008(&tv); return r;','int r = fn_01057a28(67); if (r == E) return X; if (r >= 0 && r <= 0) fn_0105a008(&tv); return r;','int r = fn_01057a28(67); switch (r) { case E: return X; case 0: fn_0105a008(&tv); } return r;','int r = fn_01057a28(67); switch (r) { case 0: fn_0105a008(&tv); break; case E: r = X; break; } return r;','int r = fn_01057a28(67); if (!r) { fn_0105a008(&tv); return r; } if (r == E) return X; return r;','int r = fn_01057a28(67); if (r == E) return X; else if (r == 0) { fn_0105a008(&tv); return 0; } return r;'):
 for w in ('int','void'):
  P.append(SA+'extern "C" { int fn_01057a28(int); %s fn_0105a008(int*); }\nstatic __thread int tp[2]; static __thread int tv;\nint f() { %s }'%(w,i.replace('E','(int)0x80012003',1).replace('X','0x8076000f')))
C('00b8b2c8','v',*P)
if __name__=='__main__': main()
