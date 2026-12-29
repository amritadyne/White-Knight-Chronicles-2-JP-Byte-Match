# toggles `const` on the main member function of every open draft and compares the match percentage
import os,re,glob,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; done={l.split()[0] for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
def pct(f):
  o=subprocess.run(['python3','tools/try.py',f]+fl,capture_output=True,text=True).stdout
  m=re.search(r'([\d.]+)%',o); return float(m[1]) if m else -1
def tog(s):
  m=re.search(r'// as \.(_ZNK?\S+) ([0-9a-f]{8})\s*$',s.rstrip()+'\n',re.M)
  if not m: return None
  sy,ad=m[1],m[2]
  mm=re.match(r'_ZN(K?)((?:\d+[A-Za-z_]\w*)+?)E',sy)
  q=re.match(r'_ZN(K?)(\d+)',sy); n=int(q[2]); r=sy[q.end():]; cls=r[:n]; r=r[n:]; q2=re.match(r'\d+',r)
  if not q2: return None
  n2=int(q2[0]); fn=r[len(q2[0]):][:n2]; k=bool(q[1])
  d=re.search(r'\b%s::%s\(([^{};]*)\)\s*(const)?\s*\{'%(cls,fn),s)
  if not d: return None
  t=s[:d.start()]+'%s::%s(%s) %s{'%(cls,fn,d[1],'' if k else 'const ')+s[d.end():]
  c=re.search(r'struct %s\b[^;{]*\{'%cls,t)
  if not c: return None
  e=re.search(r'\b%s\(([^{};]*)\)\s*(const)?\s*;'%fn,t[c.end():])
  if not e: return None
  a,b=c.end()+e.start(),c.end()+e.end()
  t=t[:a]+'%s(%s)%s;'%(fn,e[1],'' if k else ' const')+t[b:]
  return ad,t.replace('// as .'+sy,'// as .'+('_ZN'+sy[4:] if k else '_ZNK'+sy[3:]))
def go(f):
  ad=re.search(r'([0-9a-f]{8})\.cpp',f)
  if not ad or ad[1] in done: return
  s=open(f,errors='ignore').read()
  try: r=tog(s)
  except Exception: return
  if not r: return
  g='build/try/cst_%s'%os.path.basename(f); open(g,'w').write(s); a=pct(g); open(g,'w').write(r[1]); b=pct(g)
  if b<0: b=-1
  return (b-a,b,a,f)
fs=sorted(set(glob.glob(S+'/hp/so_00*.cpp')+[x for x in glob.glob(S+'/best/*00*.cpp') if not os.path.exists(S+'/hp/'+os.path.basename(x))]))
with ThreadPoolExecutor(int(os.environ.get('J','2'))) as p:
  n=0
  for r in p.map(go,fs):
    if r: n+=1
    if r and (r[0]>0.01): print('%+.1f %.2f (%.2f) %s'%(r[0],r[1],r[2],os.path.basename(r[3])),flush=True)
print(n,'tried of',len(fs))
