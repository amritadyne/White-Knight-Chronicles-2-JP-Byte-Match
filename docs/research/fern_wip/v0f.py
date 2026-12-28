import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n652; from n652 import *
flags=['-O2']; VAR=[]
for zz in ('const E&','const int&','const E'):
  for t,n,sy in gen(HB,zz):
    if n[-1]=='1' or n[1] not in 'aikl': continue
    for m in '05': VAR.append((t.replace(MK0,'static inline bool ge(const E& a, const E& b) { return b <= a; }\n'+MKX[m]),zz+n+m))
