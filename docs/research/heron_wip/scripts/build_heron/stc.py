# stc.py MIN MAX [ADDR...]: assignments of constants through a const reference helper; by-value inline params -> const refs
import sys,re,os,glob,time
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
from concurrent.futures import ThreadPoolExecutor
MIN,MAX=int(sys.argv[1]),int(sys.argv[2])
mt=set(open('/tmp/claude-0/s/mt').read().split())
ads=sys.argv[3:] or sorted(os.path.basename(f)[:-4] for f in glob.glob('build/heron/uk/*.cpp'))
H='template <class T, class U> static inline void stc_(T& d, const U& v) { d = v; }\ntemplate <class T> static inline void stt_(T& d, const T& v) { d = v; }\n'
A=re.compile(r'(?<=[;{}]) ([\w.\->\[\]]+) = (-?[\d.]+f?|\w+);')
P=re.compile(r'(?<=[(,]) ?(u8|s8|u16|s16|u32|s32|int|float|bool|\w+\*) (\w+)(?=[,)])')
def muts(s):
  R=[]
  i0=s.find('#include "wkc2.h"')
  for m in A.finditer(s,i0):
    a,v=m.group(1),m.group(2)
    if a in('*',) or re.match(r'^(int|u32)$',a): continue
    R.append((m.start(),m.end(),' stc_(%s, %s);'%(a,v)))
  for l in re.finditer(r'static inline [^\n{]*\(([^\n{]*)\) \{',s):
    for m in P.finditer(s,l.start(1)-1,l.end(1)+1): R.append((m.start(),m.end(),' const %s& %s'%(m[1],m[2])))
  return R[:70]
def one(ad):
  if ad in mt: return
  fn='build/heron/uk/%s.cpp'%ad; t0=time.time()
  try:
    s0=s=open(fn).read(); b0=best=sc(s)
    if not MIN<=b0<=MAX: return
    if 'stc_(' not in s:
      j=s.index('\n',s.index('#include "wkc2.h"'))+1; s=s[:j]+H+s[j:]
    for r in range(3):
      ch=False
      for a,b,t in sorted(muts(s),reverse=True):
        v=s[:a]+t+s[b:]; x=sc(v)
        if x<best: best=x; s=v; ch=True
        if time.time()-t0>45: break
      if not ch or best==0 or time.time()-t0>45: break
    if best<b0: open(fn,'w').write(s); print(ad,b0,best,flush=True)
  except Exception as e: print(ad,'err',repr(e)[:80],flush=True)
with ThreadPoolExecutor(int(os.environ.get('W','3'))) as ex: list(ex.map(one,ads))
print('done')
