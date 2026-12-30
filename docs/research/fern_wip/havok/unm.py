# unmatched and not queued: LO HI MAX
import sys,re,os
from common import load_functions
S=os.environ['S']; lo,hi,mx=[int(x,16) for x in sys.argv[1:4]]
q={int(l.split()[0],16) for l in open(S+'/qsyms.txt') if l.strip()}
m={int(x,16) for x in re.findall(r'^\s*([0-9a-f]{8}) +MATCH|MATCH +([0-9a-f]{8})',open('/home/user/land/build/check.log').read()) for x in x if x} if 0 else set()
for l in open('/home/user/land/build/check.log'):
  if '100.00%' in l or 'MATCH' in l:
    for x in re.findall(r'\b0[01][0-9a-f]{6}\b',l): m.add(int(x,16))
fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs)
o=[]
for a,v in sorted(fs.items()):
  n=v[0] if isinstance(v,(tuple,list)) else v; n=getattr(n,'size',n)
  if lo<=a<hi and n<=mx and a not in m and a not in q:
    d=any(os.path.exists(f'{S}/{p}{a:08x}.cpp') for p in ('hp/so_','pr_','vb_','sw/','sg_'))
    o.append(f'{a:08x}:{n:x}'+('*' if d else ''))
print(len(o)); print(' '.join(o))
