# coord.py LEAD ADDR SYM [FLAGS..]: coordinate descent over a template's choices, with strlen throw()
import sys,re,itertools,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from thr import thr
S='/tmp/claude-0/s/551377546439/scratchpad'
def parts(t):
  P=[]
  for p in re.split(r'(@\{.*?@\}|//PERM\{.*?//\})',t,flags=re.S):
    if p.startswith('@{'): P.append(p[2:-2].split('@|'))
    elif p.startswith('//PERM{'): L=[x for x in p[7:-3].strip().split('\n') if x.strip()]; P.append(['\n'.join(q) for q in itertools.permutations(L)][:120])
    else: P.append([p])
  return P
if __name__=='__main__':
  f,a,sy=sys.argv[1:4]; fl=sys.argv[4:] or ['-O2']; t=open(f if '/' in f else 'docs/research/hk_leads/%s.cpp'%f).read().replace('@A',a); t=thr(t); P=parts(t); idx=[i for i,p in enumerate(P) if len(p)>1]
  print([len(P[i]) for i in idx]); best=None
  for start in range(3):
    random.seed(start); cur=[0 if start==0 else random.randrange(len(p)) for p in P]; sc=None
    while 1:
      J=[]
      for i in idx:
        for v in range(len(P[i])): c=list(cur); c[i]=v; J.append((''.join(p[k] for p,k in zip(P,c)),c))
      r=run(a,sy,[(x,str(n)) for n,(x,c) in enumerate(J)],fl); z=r[0]
      if sc is not None and z[0]>=sc: break
      sc=z[0]; cur=J[z[2]][1]
      if sc==0: break
    print('BEST',start,sc,[cur[i] for i in idx], z[1][:200] if sc>9000 else '')
    if best is None or sc<best: best=sc; open(S+'/z_%s.cpp'%a,'w').write(''.join(p[k] for p,k in zip(P,cur)))
    if sc==0: break
