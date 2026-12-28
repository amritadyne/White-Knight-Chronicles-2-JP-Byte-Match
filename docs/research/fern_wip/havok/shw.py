"""shw.py ADDR [FILE] [CTX]: fixed near source + raw diff"""
import sys,os; from hv1 import *; from ppfix import fix; import gmk
a=sys.argv[1]; c=[p for p in ([sys.argv[2]] if len(sys.argv)>2 and '/' in sys.argv[2] else [])+[S+'/x9_%s.cpp'%a,S+'/dnb_%s.cpp'%a,S+'/best/%s.cpp'%a,S+'/kc_%s.cpp'%a] if os.path.exists(p)]
r=[]
for p in c:
  try:
    b=fix(open(p).read()); init(a,b); O=O_(b); r.append((cnt(gmk.TG,O),p,b))
  except Exception as e: print(p,str(e)[:50])
r.sort(key=lambda x:x[0]); v,p,b=r[0]; print(a,v,p); open(S+'/hp/fx_%s.cpp'%a,'w').write(b); i=b.find('// as'); print(b[max(0,i-1500):i]); raw(b,n=1,m=34)
