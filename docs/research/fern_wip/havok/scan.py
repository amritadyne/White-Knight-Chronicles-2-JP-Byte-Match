# tries every saved draft of an open function once; prints those at 100 %
import os,re,glob,subprocess
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; done={l.split()[0] for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
done|={l.split()[0] for l in open('/home/user/land/build/check.log') if ' MATCH' in l}
fs=[]
for d in ('keep','best','hp'):
  for f in glob.glob(S+'/%s/*.cpp'%d):
    s=open(f,errors='ignore').read(); m=re.findall(r'// as \.\S+ ([0-9a-f]{8})',s)
    if m and any(a not in done for a in m) : fs.append((f,s,m))
def go(x):
  f,s,m=x; b='scan_%s_%s'%(f.split('/')[-2],os.path.basename(f)); g='build/try/'+b
  if 'wkc2.h' not in s: s='#include "wkc2.h"\n#include <altivec.h>\n'+s
  open(g,'w').write(s)
  lo=int(m[0],16); fl=['-O3','-fno-strict-aliasing','-fno-exceptions'] if lo>=0xc80000 else ['-O2']
  o=subprocess.run(['python3','tools/try.py',g]+fl,capture_output=True,text=True).stdout; os.remove(g)
  return [(a,f) for a in re.findall(r'([0-9a-f]{8}) +100\.00% MATCH',o) if a not in done]
print(len(fs),'files',flush=True)
with ThreadPoolExecutor(2) as p:
  for r in p.map(go,fs):
    for a,f in r: print(a,f,flush=True)
print('end')
