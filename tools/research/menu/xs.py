import subprocess,itertools,os,concurrent.futures as cf
def XS(ad,s,groups,show=6,save=True):
  """full-diff scoring: like Q but counts differing lines (finer than the score)"""
  comb=list(itertools.product(*[range(len(a)) for _,a in groups]))
  o_=open('build/heron/uk/%s.cpp'%ad).read(); HD_=o_[:o_.index(s)] if s in o_ else '// for: %s\n// flags: -O2\n//BODY\n// game\n#include "wkc2.h"\n'%ad
  def one(c):
    x=s
    for (m,a),k in zip(groups,c):
      x=x.replace(m,a[k])
    d='/tmp/claude-0/xs/%d_%s'%(os.getpid(),'_'.join(map(str,c)) or 'z'); os.makedirs(d,exist_ok=True)
    f=d+'/f_%s.cpp'%ad; open(f,'w').write(HD_+x)
    r=subprocess.run(['python3','/tmp/claude-0/fd.py',f,'9000'],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout
    n=sum(l.startswith('*') for l in r.split('\n'))
    if n==0 and 'EXACT' not in r and '100%' not in r and ' 1/1' not in r: n=999
    return n,c,x
  with cf.ThreadPoolExecutor(3) as ex: res=sorted(ex.map(one,comb),key=lambda z:(z[0],z[1]))
  for n,c,_ in res[:show]: print(ad,n,c)
  if save:
    p='build/heron/uk/%s.cpp'%ad; old=open(p).read(); i=old.index(s) if s in old else None
    if i is not None and res[0][0]<999: open(p,'w').write(old.replace(s,res[0][2]))
  return res
