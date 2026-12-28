"""so.py: solve(addr, sym, src, NAME=[options]...): <NAME> in src stands for one of the options (options may hold <OTHER>); random start + coordinate descent.
Adds the constant kinds (KD) and isq forms (IQ) by itself. Env N (random starts), SEED, SEC. Best -> $S/hp/so_ADDR.cpp"""
import os,sys,re,random,time
from hv1 import *; import gmk; from pm import PM,PM2; from pmk import *
if os.environ.get('FL'): gmk.FL[:]=os.environ['FL'].split()
def solve(a,sym,src,T_=None,**L):
  T=T_ or float(os.environ.get('SEC','60')); random.seed(int(os.environ.get('SEED','1')+'_%d'%os.getpid())); t0=time.time()
  L=dict(L); body=src+''.join(''.join(v) for v in L.values()); s=PM2+src+'\n// as .%s %s\n'%(sym,a)
  if re.search(r'half_\(|one_\(|isq\(|inv_\(',body): L['KD_']=KD if 'half_(' in body or 'isq(' in body else KD[:4]
  if 'isq(' in body: L['IQ_']=IQ
  for kv in filter(None,os.environ.get('FIX','').split(',')):
    k,v=kv.split('='); L[k]=[L[k][int(v)]]
  ks=list(L)
  def mk(x):
    d={k:L[k][i] for k,i in zip(ks,x)}; t=s
    for _ in range(8):
      for k in ks: 
        if not k.endswith('_'): t=t.replace('<%s>'%k,d[k])
    for i in '012i': t=re.sub(r'@%s(.*?\})'%i,lambda m:m[1].replace('<I>',i),t)
    return kinds(t,d.get('KD_',KD[0]),d.get('IQ_',iq0))
  sc=lambda r:10*r[0]+r[1]
  try: init(a,mk((0,)*len(ks)))
  except Exception as e: print(a,'init',e); open(S+'/hp/so_%s.cpp'%a,'w').write(mk((0,)*len(ks))); return
  gmk.Y=sym; tot=1
  for k in ks: tot*=len(L[k])
  import itertools; n=int(os.environ.get('N','150'))
  X=list(itertools.product(*[range(len(L[k])) for k in ks])) if tot<=n else [tuple(random.randrange(len(L[k])) for k in ks) for _ in range(n)]
  if os.environ.get('SIGF'):
    g={}; exec(open(os.environ['SIGF']).read(),g)
    for x in X:
      if time.time()-t0>T: break
      try: print(g['sig'](gmk.comp(sym,mk(x),gmk.FL)),{k:i for k,i in zip(ks,x) if len(L[k])>1},flush=True)
      except Exception as e: print('ERR',str(e)[:40],flush=True)
    return
  so=sys.stdout; sys.stdout=open(os.devnull,'w'); R=ev([(mk(x),x) for x in X],out='hp/so_%s_t%s'%(a,os.environ.get('SEED','1')+'_%d'%os.getpid()),top=0); b=min(range(len(X)),key=lambda i:sc(R[i])); cur,cs=X[b],R[b]
  if os.environ.get('GRID'):
    sys.stdout=so
    for x,r in sorted(zip(X,R),key=lambda t:sc(t[1]))[:int(os.environ['GRID'])]: print(r[:2],{k:i for k,i in zip(ks,x) if len(L[k])>1})
    sys.stdout=open(os.devnull,'w')
  while tot>n and cs[0]+cs[1] and time.time()-t0<T:
    Nn=[cur[:i]+(v,)+cur[i+1:] for i,k in enumerate(ks) for v in range(len(L[k])) if v!=cur[i]]
    R=ev([(mk(x),x) for x in Nn],out='hp/so_%s_t%s'%(a,os.environ.get('SEED','1')+'_%d'%os.getpid()),top=0); b=min(range(len(Nn)),key=lambda i:sc(R[i]))
    if sc(R[b])>=sc(cs): break
    cur,cs=Nn[b],R[b]
  sys.stdout=so; sf=S+'/hp/so_%s.sc'%a; old=int(open(sf).read()) if os.path.exists(sf) else 10**9
  if sc(cs)<=old: open(S+'/hp/so_%s.cpp'%a,'w').write(mk(cur)); open(sf,'w').write(str(sc(cs)))
  print('BEST',a,cs[:2],dict(zip(ks,cur)),'of',tot,flush=True)
  if cs[0]>9999: 
    import subprocess; open('build/try/so_%s.cpp'%a,'w').write(mk(cur)); print(subprocess.run('python3 tools/try.py build/try/so_%s.cpp %s 2>&1 | grep -m3 error'%(a,' '.join(gmk.FL)),shell=True,capture_output=True,text=True).stdout[:600])
  elif cs[0]+cs[1]: raw(mk(cur),n=0,m=int(os.environ.get('M','34')))
