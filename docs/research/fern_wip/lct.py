"""lct.py ADDR1 ADDR2 FILE [MAX]: label-shift scan for a C1/C2 or D1/D2 twin: raw diffs of both for each k"""
import sys; from lcp import *; from hv1 import *; import gmk, bat
a,b_,f=sys.argv[1:4]; mx=int(sys.argv[4]) if len(sys.argv)>4 else 40
m0=int(sys.argv[5]) if len(sys.argv)>5 else 0
s=re.sub(r'extern "C" void stub_lcp.*?\n','',open(f).read()); L=re.findall(r'^// as .*',s,re.M)[-1]; s=s.replace(L,''); y=re.search(r'as \.(\S+)',L)[1]; z=y.replace('C1E','C2E').replace('D1E','D2E')
R={}
for w,(sym,ad) in enumerate(((y,a),(z,b_))):
  init(ad,s+'// as .%s %s\n'%(sym,ad)); T=gmk.TG
  def g(k):
    O=O_(pad(s,k)+'// as .%s %s\n'%(sym,ad)); return cnt(T,O) if O else 9999
  with ThreadPoolExecutor(4) as p: R[w]=list(p.map(g,range(m0,mx)))
print(R[0]); print(R[1]); B=[k for k in range(m0,mx) if R[0][k-m0]==0==R[1][k-m0]]; print('both',B)
k=min(range(m0,mx),key=lambda k:R[0][k-m0]+R[1][k-m0]); print(k,R[0][k-m0],R[1][k-m0]); open(S+'/hp/lct_'+a+'.cpp','w').write(pad(s,k)+L+'\n')
