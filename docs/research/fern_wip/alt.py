"""alt.py ADDR FILE FLAGS SECS [START]: two or more steps of nmb forms and dead statements, keeping the best distinct outputs"""
import os,sys,re,time,random,io,contextlib; S=os.environ['S']; sys.path.insert(0,S)
from kp import run; import nmb, bat
from dual_c import comp
a,f,fl,secs=sys.argv[1:5]; fl=fl.split(); start=sys.argv[5] if len(sys.argv)>5 else None
t0=open(f).read(); y=os.environ.get('SYM') or re.search(r'// as \.(\S+)',t0).group(1); end=time.time()+float(secs); R=random.Random(1)
def rng(t):
  m=re.search(r'// as \.',t); e=m.start() if m else len(t)
  return (t.index(start) if start else max([x.start() for x in re.finditer(r'\n\S[^\n]*\)\s*(const )?\{',t[:e])] or [0])),e
def cands(t):
  b,e=rng(t); o=[]
  for l,r,A,s,B in nmb.ops(t,b,e):
    if '__typeof__' in A+B: continue
    for i,q in enumerate(nmb.forms(A,s,B)): o.append((t[:l]+q+t[r:],'n%d/%s%s%s'%(i,A[:14],s,B[:14])))
  ids=sorted(set(re.findall(r'\b[a-z]\w{0,3}\b',t[b:e]))-{'int','if','for','else','char','u8','u16','u32','s16','s8','do','void','case','bool','goto','long'}); d=0
  for j in range(b,e):
    c=t[j]
    if c=='(': d+=1
    elif c==')': d-=1
    elif d==0 and c in ';{':
      if '{' not in t[b:j+1] or t[j+1:].lstrip().startswith(('else','//')) or re.search(r'=\s*$',t[b:j]): continue
      for v in R.sample(ids,min(3,len(ids))):
        for q in ('{ int k_ = (int)%s + 1; k_++; }'%v,'{ __typeof__(%s) const& n_ = %s; int k_ = (int)n_ + 1; k_++; }'%(v,v),'if (0) ;'):
          n=R.choice((1,2,3)); o.append((t[:j+1]+' '+(q+' ')*n+t[j+1:],'d%d@%d %s'%(n,j-b,q[:22])))
  return o
def score(J):
  with contextlib.redirect_stdout(io.StringIO()): return run(a,y,J,fl)
B=[(score([(t0,'0')])[0][0],t0,'')]; seen={t0}; print(a,B[0][0]); best=B[0][0]; n=0
while time.time()<end and best:
  J=[]
  for s,t,h in B:
    c=[x for x in cands(t) if x[0] not in seen]; R.shuffle(c)
    for x in c[:260//len(B)+20]: seen.add(x[0]); J.append((x[0],h+' | '+x[1]))
  r=score(J); n+=len(J); P=[(s,J[i][0],J[i][1]) for s,m,i in r if s<=best+4][:40]; N=[]
  for s,t,h in sorted(B+P,key=lambda x:x[0]):
    k=(s,tuple(comp(y,t,fl) or ()))
    if k not in [q for q,_ in N]: N.append((k,(s,t,h)))
    if len(N)==5: break
  B=[z for _,z in N]
  if B[0][0]<best: best=B[0][0]; print(best,n,B[0][2][-200:],flush=True); open(S+'/alt_%s.cpp'%a,'w').write(B[0][1])
print('end',best,n)
