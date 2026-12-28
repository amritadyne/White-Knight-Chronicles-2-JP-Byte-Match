"""lc2.py ADDR FILE KMAX [KMIN]: scan label shifts for both D1/D2 (C1/C2) symbols of a file against one address"""
import sys; from hv1 import *; import gmk; from lcp import pad
a,f=sys.argv[1:3]; hi=int(sys.argv[3]); lo=int(sys.argv[4]) if len(sys.argv)>4 else 0
b=re.sub(r'extern "C" void stub_lcp.*?\n','',open(f).read()); L=re.findall(r'^// as .*',b,re.M)[-1]; b=b.replace(L,''); y=re.search(r'as \.(\S+)',L)[1]; z=y.replace('C1E','C2E').replace('D1E','D2E')
B=(9999,)
for s in dict.fromkeys((y,z)):
  init(a,b+'// as .%s %s\n'%(s,a)); T=gmk.TG
  def g(k):
    try: O=O_(pad(b,k)+'// as .%s %s\n'%(s,a)); return cnt(T,O) if O else 9999
    except Exception: return 9999
  with ThreadPoolExecutor(4) as p: R=list(p.map(g,range(lo,hi)))
  m=min(R); print(s,m,[lo+i for i,v in enumerate(R) if v==m][:12])
  if m<B[0]: B=(m,lo+R.index(m),s)
open(S+'/hp/lc2_%s.cpp'%a,'w').write(pad(b,B[1])+'// as .%s %s\n'%(B[2],a))
