# cst.py SECS [ADDR...]: make extern globals const (GCC then moves their loads across stores)
import sys,re,os,time
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
from concurrent.futures import ThreadPoolExecutor
SEC=int(sys.argv[1]); mt=set(open('/tmp/claude-0/s/mt').read().split())
ads=sys.argv[2:] or open('/tmp/claude-0/ord.txt').read().split()
D=re.compile(r'(?:extern|(?<=[;{])) ?((?:volatile )?(?:struct |unsigned |signed )*[\w:]+(?: long| int)?)( ?\*+ ?| )((?:g_[0-9a-f]{8}\w*)(?:\[\w*\])*(?:, \*?g_[0-9a-f]{8}\w*(?:\[\w*\])*)*);')
def muts(s):
  R=[]
  for m in D.finditer(s):
    if 'const' in s[max(0,m.start()-1):m.end()] or 'return' in m[0]: continue
    t,p,n=m[1],m[2],m[3]
    if '*' in p:
      R.append((m.start(2),m.end(2),p.rstrip()+' const '))
      if ',' in n: R.pop()
    else: R.append((m.start(1),m.end(1),'const '+t))
  return R
def one(ad):
  if ad in mt: return
  fn='build/heron/uk/%s.cpp'%ad; t0=time.time()
  try:
    s=open(fn).read(); M=muts(s)
    if not M: return
    b0=best=sc(s)
    if b0>1e5: return
    for a,b,t in sorted(M,reverse=True):
      v=s[:a]+t+s[b:]; x=sc(v)
      if x<best: best=x; s=v
      if time.time()-t0>SEC: break
    if best<b0: open(fn,'w').write(s); print(ad,b0,best,flush=True)
  except Exception as e: print(ad,'err',repr(e)[:80],flush=True)
with ThreadPoolExecutor(int(os.environ.get('W','3'))) as ex: list(ex.map(one,ads))
print('done')
