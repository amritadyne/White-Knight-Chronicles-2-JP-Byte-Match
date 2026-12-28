import subprocess,sys,re,os; S=os.environ['S']; import bat
done=set(open(S+'/m_new.txt').read().split())
def st(a):
  T=bat.target(a); m=[x.split()[0] for x in T]
  vm=sum(1 for x in m if x.startswith('v') or x.startswith('lv') or x.startswith('stv')); br=sum(1 for x in m if x[0]=='b' and x not in('bl','blr','bctrl')); bl=sum(x in('bl','bctrl') for x in m); fl=sum(x.startswith(('f','lf','stf')) for x in m); bk=0
  return len(T),vm,fl,br,bl
R=[]
for l in sys.stdin:
  p=l.split()
  if len(p)<5 or not p[1].startswith('n'): continue
  try: n,v,f,b,c=st(p[4])
  except Exception as e: continue
  R.append((b*1.0+f*.4+v*.5+c*.5,p[4],p[5] if len(p)>5 else '',n*4,'vmx%d fp%d br%d bl%d'%(v,f,b,c)))
R.sort()
for r in R: print(*r)
