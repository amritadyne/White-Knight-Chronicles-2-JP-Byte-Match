"""crf.py ADDR FILE [SECS] [FLAGS]: give inline helpers' parameters 'const&' one at a time and in pairs (changes operand order of adds)."""
import sys,itertools,time,re; import gmk; from gmk import *; S=os.environ['S']
def sites(b):
  R=[]
  for m in re.finditer(r'(?<![\w.>])([A-Za-z_~]\w*) ?\(((?:[^()\n]|\(\))*)\)\s*(?:const\s*)?(?::[^{;\n]*)?\{',b):
    if m[1] in('if','for','while','switch','return','sizeof'): continue
    p=m.start(2)
    for q in m[2].split(','):
      w=q.strip()
      mm=re.match(r'^(.*?[\w*>&]) ?\b(\w+)$',w) if w else None
      if mm and '&' not in w and mm[1] not in('const','unsigned','struct'): 
        ty=mm[1].strip(); s=p+q.index(w); R.append((s,s+len(w),(ty+' const& ' if ty.endswith('*') or ' const' in ty else 'const '+ty.replace('const ','')+'& ')+mm[2],m[1]+':'+mm[2]))
      p+=len(q)+1
  return R
def app(b,P):
  for s,e,n,_ in sorted(P,reverse=True): b=b[:s]+n+b[e:]
  return b
if __name__=='__main__':
  a,f=sys.argv[1:3]; sec=float(sys.argv[3]) if len(sys.argv)>3 else 60
  gmk.FL[:]=sys.argv[4:] or ['-O3','-fno-strict-aliasing','-fno-exceptions']
  b=open(f).read(); init(a,b); T=gmk.TG; X=sites(b); E=time.time()+sec
  def g(P):
    if time.time()>E: return (9999,())
    try: O=O_(app(b,P)); return (cnt(T,O) if O else 9999,tuple(p[3] for p in P))
    except Exception: return (9999,())
  J=[[]]+[[x] for x in X]+[list(c) for c in itertools.combinations(X,2)]
  with ThreadPoolExecutor(4) as p: R=list(p.map(g,J))
  o=sorted(range(len(J)),key=lambda k:R[k][0]); print(a,R[0][0],len(X),[R[k] for k in o[:4]],flush=True)
  if R[o[0]][0]<R[0][0]: open(S+'/crf_%s.cpp'%a,'w').write(app(b,J[o[0]])); open(S+'/crf.log','a').write('%s %d -> %d\n'%(a,R[0][0],R[o[0]][0]))
