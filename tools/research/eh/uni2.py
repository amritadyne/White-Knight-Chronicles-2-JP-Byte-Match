# uni2.py MIN MAX [ADDR...]: per-field anonymous unions (greedy)
import sys,re,os,glob,time
sys.path.insert(0,'tools/research/eh'); from nsc import ns as sc
from concurrent.futures import ThreadPoolExecutor
MIN,MAX=int(sys.argv[1]),int(sys.argv[2])
mt=set(l.split()[0] for l in open('build/check.log') if ' MATCH ' in l)
ads=sys.argv[3:] or sorted(os.path.basename(f)[:-4] for f in glob.glob('build/uk/*.cpp'))
F=re.compile(r'(?<=[{;}]) *((?:const )?(?:[A-Za-z_]\w*)\**) (\**\w+(?:\[\w+\])*(?:, *\**\w+(?:\[\w+\])*)*);')
KW={'return','goto','else','typedef','extern','struct','union','class','static','inline','register','volatile','delete','new','case','using','throw'}
def spans(s):
  out=[]
  for m in re.finditer(r'\bstruct \w+(?: : [\w ,]+)? \{',s):
    d=0; i=m.end()-1; st=i
    segs=[]; k=i+1; j=i
    while j<len(s):
      c=s[j]
      if c=='{':
        d+=1
        if d==2: segs.append((k,j))
      elif c=='}':
        d-=1
        if d==1: k=j+1
        if d==0: segs.append((k,j)); break
      j+=1
    out.append((m.start(),segs))
  return out
def fields(s):
  R=[]
  for st,segs in spans(s):
    for a,b in segs:
      for m in F.finditer(s,a-1,b):
        if m.start()<a-1 or m.group(1).split()[-1].strip('*') in KW or 'char' == m.group(1) and '[' in m.group(2): continue
        R.append((m.start(1),m.end(),m.group(1),m.group(2)))
  return sorted(set(R))
def un(s,f):
  a,b,t,n=f
  ns=[x.strip() for x in n.split(',')]
  r=' '.join('union { %s %s; char u%d_%d; };'%(t,x,a,i) for i,x in enumerate(ns))
  return s[:a]+r+s[b:]
def one(ad):
  if ad in mt: return
  fn='build/uk/%s.cpp'%ad; t0=time.time()
  try:
    s=open(fn).read(); b0=best=sc(s)
    if not MIN<=b0<=MAX: return
    for r in range(4):
      ch=False; fs=fields(s)[:60]
      if not fs: break
      for f in reversed(fs):
        v=un(s,f); x=sc(v)
        if x<best: best=x; s=v; ch=True
        if time.time()-t0>60: break
      if not ch or best==0 or time.time()-t0>60: break
    if best<b0: open(fn,'w').write(s); print(ad,b0,best,flush=True)
  except Exception as e: print(ad,'err',repr(e)[:80],flush=True)
with ThreadPoolExecutor(int(os.environ.get('W','3'))) as ex: list(ex.map(one,ads))
print('done')
