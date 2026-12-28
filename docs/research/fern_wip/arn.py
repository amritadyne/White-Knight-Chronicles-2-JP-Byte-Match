"""arn.py SECS K/N (default list open.txt): array members of N<=8 elements become named members reached through (&name_0)[i]
(all of them, each alone, each class's); also the constant-index form name_0/name_1. Improvements: $S/arn_ADDR.cpp"""
import os,re,sys,time,itertools; S=os.environ['S']; sys.path.insert(0,S)
from kp import run
import io,contextlib
def arrs(t):
  e=t.find('// as'); o=[]
  for m in re.finditer(r'(?<=[{;}]) ?(?:mutable )?(\w+(?:<[\w ,*]*>)?)(\*?) (\w+)\[([2-8])\];',t[:e]):
    # inside a struct (not a local): the nearest unclosed brace belongs to struct/union
    d=0;k=m.start()
    while k>=0:
      if t[k]=='}': d+=1
      elif t[k]=='{':
        if d==0: break
        d-=1
      k-=1
    h=t[max(0,k-120):k]; h=h[max(h.rfind(';'),h.rfind('}'),h.rfind('{'))+1:]
    if re.search(r'\bstruct\b',h) and ')' not in h: o.append((m.group(3),m.group(0),m.group(1)+m.group(2),int(m.group(4))))
  return o
def tr(t,x,cst):
  n,full,ty,k=x; i=t.find(full)
  if i<0: return t
  t=t[:i]+' %s %s;'%(ty,', '.join(('*' if ty.endswith('*') and j else '')+'%s_%d'%(n,j) for j in range(k)))+t[i+len(full):]
  if cst: t=re.sub(r'(?<!\w)%s\[(\d)\]'%n,lambda m:'%s_%s'%(n,m.group(1)),t)
  return re.sub(r'(?<![\w])((?:\w+(?:\.|->))*)%s\b(?!_)'%n,lambda m:'(&%s%s_0)'%(m.group(1),n),t)
def go(a,t,fl):
  if 'wkc2.h' not in t: t='#include "wkc2.h"\n'+t
  y=re.search(r"// as \.(\S+)",t).group(1); A=arrs(t)
  if not A: return
  J=[(t,'0')]; A=A[:7]
  for r in range(1,min(len(A),3)+1):
    for c in itertools.combinations(A,r):
      for cst in (0,1):
        u=t
        for x in c: u=tr(u,x,cst)
        J.append((u,'%s/%d'%('+'.join(x[0] for x in c),cst)))
  if len(A)>3:
    for cst in (0,1):
      u=t
      for x in A: u=tr(u,x,cst)
      J.append((u,'all/%d'%cst))
  with contextlib.redirect_stdout(io.StringIO()): r=run(a,y,J,fl)
  z=[x for x in r if x[1]=='0']; z0=z[0][0] if z else 9999
  if r[0][0]<z0: print(a,z0,'->',r[0][0],r[0][1],flush=True); open(S+'/arn_%s.cpp'%a,'w').write(J[r[0][2]][0])
  return sum(1 for x in r if x[0]<9000),len(J)
if __name__=='__main__':
  end=time.time()+float(sys.argv[1]); k,n=map(int,sys.argv[2].split('/')); c=0; ok=0
  for l in open(os.environ.get('LST',S+'/open.txt')).read().strip().split('\n')[k::n]:
    f=l.split()
    if time.time()>end: break
    try:
      r=go(f[0],open(S+'/best/%s.cpp'%f[0]).read(),f[3:]); c+=1
      if r and r[0]>1: ok+=1
    except Exception as e: print(f[0],'ERR',str(e)[:80],flush=True)
  print('done',c,'with variants',ok)
