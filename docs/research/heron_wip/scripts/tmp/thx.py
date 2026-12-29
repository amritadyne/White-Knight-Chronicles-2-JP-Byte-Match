# thx.py ADDR: toggle throw() on 1-2 callees, strict check with try.py
import sys,re,subprocess,itertools,os
from concurrent.futures import ThreadPoolExecutor
a=sys.argv[1]; src=open('build/heron/uk/%s.cpp'%a).read(); fl=re.search(r'^// flags: (.*)',src,re.M).group(1).split()
names=sorted(set(re.findall(r'\b((?:fn|stub)_[0-9a-f]{8})\s*\([^;{}()]*\)\s*(?:throw\(\))?\s*(?=[;{])',src)))
decl=[]
for m in re.finditer(r'\b(\w+[\s*&]+)((?:fn|stub)_[0-9a-f]{8})(\([^;{}()]*\))(\s*throw\(\))?(?=\s*[;{])',src):
  if m.group(1).split()[0].strip('*&') in('return','goto','else'): continue
  if not any(d[0]==m.group(2) for d in decl): decl.append((m.group(2),m.end(3),m.group(4)))
extra=[('dtor',m.end()) for m in re.finditer(r'~\w+\(\)(?= __asm__| \{|;)',src)]
sites=[(n,p,t) for n,p,t in decl]+[(n+str(p),p,'throw()' if src[p:p+8]==' throw()' else None) for n,p in extra]
print(len(sites),[s[0] for s in sites])
def mk(c):
  s=src
  for i in sorted(c,key=lambda i:-sites[i][1]):
    n,p,t=sites[i]
    if t: s=s[:p]+s[p:].replace('throw()','',1)
    else: s=s[:p]+' throw() '+s[p:]
  return s
def run(k_c):
  k,c=k_c; f='build/heron/thx_%s_%d.cpp'%(a,k); open(f,'w').write(mk(c))
  r=subprocess.run(['python3','tools/try.py',f]+fl,capture_output=True,text=True).stdout; os.remove(f)
  l=[x for x in r.splitlines() if a in x]; return c,l[-1] if l else 'nc'
S=[()]+[(i,) for i in range(len(sites))]+list(itertools.combinations(range(len(sites)),2))
with ThreadPoolExecutor(3) as e:
  for c,l in e.map(run,enumerate(S)):
    if 'MATCH' in l:
      open('build/heron/uk/%s.cpp'%a,'w').write(mk(c)); print('MATCH',[sites[i][0] for i in c]); os._exit(0)
    if len(c)<2: print([sites[i][0] for i in c],l)
