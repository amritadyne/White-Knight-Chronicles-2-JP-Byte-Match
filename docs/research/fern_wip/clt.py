"""clt.py SECS K/N [ADDR=FILE:FLAGS ...] (default list: $LST or open.txt): gives single members/locals/references their own copy of
their class (the same class text under another name): GCC keys memory expressions by the field's declaration, so two arrays of
different element types schedule and allocate differently from two of the same. Improvements: $S/clt_ADDR.cpp (greedy, repeated)"""
import os,re,sys,time; S=os.environ['S']; sys.path.insert(0,S)
from kp import run
import io,contextlib
def brace(t,i):
  d=0
  for j in range(i,len(t)):
    if t[j]=='{': d+=1
    elif t[j]=='}':
      d-=1
      if d==0: return j
  return -1
def split(t):
  def f(m):
    v=[x.strip() for x in m.group(3).split(',')]
    return m.group(1)+' '.join('%s %s;'%(m.group(2),x) for x in v)
  return re.sub(r'([;{}] *|\n)((?:[A-Z]\w*)(?:<[^<>;{}()]*>)?) ((?:\w+(?:\[\d+\])?, *)+\w+(?:\[\d+\])?);',f,t)
def defs(t):
  D={}
  for m in re.finditer(r'(template ?<[^<>]*> ?)?\b(struct|class|union) (\w+)( ?: ?[^{};()]*)? ?\{',t):
    e=brace(t,m.end()-1)
    if e<0: continue
    k=t.find(';',e)
    if k<0 or k-e>60: continue
    D.setdefault(m.group(3),(m.start(),k+1))
  return D
def cands(t,seq):
  D=defs(t); o=[]
  for n,(b,e) in D.items():
    body=t[b:e]
    if 'virtual' in body or len(body)>4000: continue
    for m in re.finditer(r'(?<![\w>~.])%s(?=(?:<[^<>;{}()]*>)? ?[&*]? ?(?:const )?\w+ ?(?:[;=\[(,]))'%n,t):
      if b<=m.start()<e or m.start()<b: continue
      if t[max(0,m.start()-7):m.start()] in('struct ',' class '): continue
      nn='%s_k%d'%(n,seq); c=re.sub(r'\b%s\b'%n,nn,body)
      o.append((t[:e]+' '+c+t[e:m.start()]+nn+t[m.end():],'%s@%s'%(n,t[m.start():m.start()+40].split(';')[0].replace('\n',' '))))
      # with every following use of the same declared name line unchanged
  return o
def go(a,t,fl,end,cut=300):
  t=split(t); m=re.search(r"// as \.(\S+)",t); y=m.group(1); best=None; seq=0; path=[]
  while time.time()<end:
    seq+=1; J=[(t,'0')]+cands(t,seq)[:cut]
    with contextlib.redirect_stdout(io.StringIO()): r=run(a,y,J,fl)
    z=[x for x in r if x[1]=='0']; z0=z[0][0] if z else 9999
    if best is None: best=z0; st=z0
    if r[0][0]>=z0 or r[0][1]=='0': break
    best=r[0][0]; t=J[r[0][2]][0]; path.append(r[0][1]); open(S+'/clt_%s.cpp'%a,'w').write(t)
    if best==0: break
  if path: print(a,st,'->',best,path,flush=True)
  return best,len(J)
if __name__=='__main__':
  end=time.time()+float(sys.argv[1]); k,n=map(int,sys.argv[2].split('/')); L=[]
  if len(sys.argv)>3:
    for x in sys.argv[3:]: a,f=x.split('='); f,fl=f.split(':'); L.append((a,f,fl.split()))
  else:
    for l in open(os.environ.get('LST',S+'/open.txt')):
      f=l.split(); L.append((f[0],S+'/best/%s.cpp'%f[0],f[3:]))
  c=0
  for a,f,fl in L[k::n]:
    if time.time()>end: break
    try:
      r=go(a,open(f).read(),fl,min(end,time.time()+400)); c+=1
      if len(sys.argv)>3: print(a,r)
    except Exception as e: print(a,'ERR',str(e)[:80],flush=True)
  print('done',c)
