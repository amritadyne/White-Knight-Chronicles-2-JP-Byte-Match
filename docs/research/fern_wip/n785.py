import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n781 import *
hd=open('include/wkc2_xstring.h').read(); Q0=re.search(r'u32 q_ = n; .*',hd).group(0)
def W(w): return hd.replace(Q0,'u32 q_ = n; '+''.join('q_ = q_ * %d + 1; '%(i+3) for i in range(w)))
J=[]
for w in range(1,14):
  for n in range(300,430,4): J.append((AI(ch('a','1','0','D',n)).replace('#include "wkc2_xstring.h"',W(w)),'%d/%d'%(w,n)))
r=run(A,SY,J,['-O2']); print([x[:2] for x in r][:20])
b={}
for x in r: w=int(x[1].split('/')[0]); b.setdefault(w,x[:2])
print(b)
