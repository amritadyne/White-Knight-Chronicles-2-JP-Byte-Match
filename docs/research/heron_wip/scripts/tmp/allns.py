import sys,os,glob; sys.path.insert(0,'build/heron'); from nsc import ns
from concurrent.futures import ThreadPoolExecutor
mt=set(open('/tmp/claude-0/s/mt').read().split())
L=[a for a in (os.path.basename(p)[:8] for p in glob.glob('build/heron/uk/*.cpp')) if a not in mt and not os.path.exists('build/try/ti/done/%s.cpp'%a)]
def f(a):
  try: return ns(open('build/heron/uk/%s.cpp'%a).read()),a
  except Exception: return 999999,a
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(f,L))
open('/tmp/claude-0/allns.txt','w').write(''.join('%d %s\n'%r for r in R))
print(len(R))
