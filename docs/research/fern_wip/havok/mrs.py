# every open draft: which extension instructions are too many or missing (ops of target against ours)
import os,re,glob,subprocess,collections
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; done={l.split()[0] for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
done|={l.split()[0] for l in open('/home/user/land/build/check.log') if ' MATCH' in l}
fs={}
for d in ('keep','best','hp'):
  for f in glob.glob(S+'/%s/*.cpp'%d):
    s=open(f,errors='ignore').read(); m=re.findall(r'// as \.(\S+) ([0-9a-f]{8})',s)
    if len(m)!=1 or m[0][1] in done or len(s)>150000: continue
    fs[m[0][1],d]=(f,s,m[0][0])
def go(x):
  (a,d),(f,s,y)=x; g='build/try/mrs_%s_%s.cpp'%(d,a)
  if 'wkc2.h' not in s: s='#include "wkc2.h"\n#include <altivec.h>\n'+s
  open(g,'w').write(s)
  try: o=subprocess.run(['python3',S+'/sbo.py',a,y,g],capture_output=True,text=True,timeout=60).stdout
  except Exception: o=''
  os.remove(g); m=re.search(r'only target (\{.*?\}) only ours (\{.*?\})',o)
  if not m: return
  return a,d,sum(eval(m[1]).values())+sum(eval(m[2]).values()),m[1],m[2]
with ThreadPoolExecutor(3) as p:
  print(len(fs),flush=True); R=[r for r in p.map(go,sorted(fs.items())) if r]
R.sort(key=lambda r:r[2])
for r in R: print(*r)
