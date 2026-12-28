import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); src=open(S+'/n787.py').read().split('J=[]')[0]; exec(src)
import n780
base=n780.calls(ch('a','1','0','J',0))[0]
def one(q):
  o,w,n=q
  t=AI(ch('a','1','0',o,n)).replace('#include "wkc2_xstring.h"',W2(w,0))
  if o in 'mM': t=t.replace('defined(XS_TIDY_CALL) && !defined(XS_DTK)','defined(XS_TIDY_CALL) && !defined(XS_DTIN) && !defined(XS_DTK)')
  try: c=n780.calls(t)[0]
  except Exception as e: return q,str(e)[:60],''
  return q,dict(c-base),dict(base-c)
from multiprocessing.pool import ThreadPool
for z in ThreadPool(4).imap(one,[(o,w,n) for o in 'JKjm' for w in (12,40,90) for n in range(0,420,60)]): print(z[0][0],*z[0][1:],z[1],z[2])
