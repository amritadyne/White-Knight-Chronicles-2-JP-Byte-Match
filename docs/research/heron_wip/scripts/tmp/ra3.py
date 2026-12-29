import sys,itertools
sys.path.insert(0,'build/heron')
from nsc import *
R=[('u8* y = e + 2; if (end >= y)',['u8* y = (u8*)((u32)e + 2); if (end >= y)','u32 y_ = (u32)e + 2; u8* y = (u8*)y_; if ((u32)end >= y_)']),
('u8* end = buf + size; u8* d = p + 8; if (end < d)',['u8* end = buf + size; u8* d = (u8*)((u32)p + 8); if (end < d)','u8* end = (u8*)((u32)buf + size); u8* d = p + 8; if (end < d)','u8* end = (u8*)((u32)buf + size); u8* d = (u8*)((u32)p + 8); if (end < d)']),
('u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z)',['u8* z = (u8*)((u32)d + len); if (end >= z)','u8* z = d + len; if (end >= z)','u32 z = (u32)d + len; if ((u32)end >= z)','u32 g = (u32)end; u32 z = len + (u32)d; if (g >= z)']),
('return a > b ? b : a;',['return a < b ? a : b;','return a <= b ? a : b;']),
]
for ad in sys.argv[1:]:
  s=open('build/heron/uk/%s.cpp'%ad).read(); b0=b=ns(s); bs=s; w=''
  for c in itertools.product(*[range(len(a)+1) for f,a in R]):
    t=s
    for (f,a),i in zip(R,c):
      if i:
        if f not in t: break
        t=t.replace(f,a[i-1])
    else:
      v=ns(t)
      if v<b: b=v;bs=t;w=c
      if v==0: break
  print(ad,b0,b,w,flush=True)
  if b<b0: open('build/heron/uk/%s.cpp'%ad,'w').write(bs)
