from rr3 import *
s=open(S+'/u2/rt2.py').read().split("for a in V: go2")[0]; exec(s)
OUT={}
for a in V:
  W=[]
  for z in V[a]:
    if 'const u8* s, u16 p' not in z and 'void* s, u16 p' not in z and 'u32 s, u16 p' not in z: continue
    for x in ('if (!a) return 3; if ((u32)s == 0) return 3; ','if (!a || (u32)s == 0) return 3; ','if (!a || (int)s == 0) return 3; ','if (a == 0 || (u64)(u32)s == 0) return 3; ','bool ok = a != 0; if (ok) ok = s != 0; if (!ok) return 3; ','if (!a || __builtin_expect(!s, 2)) return 3; ','if (__builtin_expect(!a, 0)) return 3; if (!(u32)s) return 3; '):
      W.append(z.replace(CK,x))
  W=list(dict.fromkeys(W)); OUT[a]=W; print(a,len(W))
  go2(a,W[::3],['-O2'],'u2',500)
