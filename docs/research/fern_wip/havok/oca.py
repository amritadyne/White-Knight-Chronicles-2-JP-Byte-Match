"""oca.py SECS_EACH K/N TOTAL [ADDR=FILE:FLAGS ...] (default list open.txt): statement-order hill climbing over the top-level statements
of the matched function's body (constructors above all). Improvements: $S/oca_ADDR.cpp"""
import os,sys,re,time,io,contextlib; S=os.environ['S']; sys.path.insert(0,S)
import gmk; from oclimb import climb
def body(t):
  e=t.find('\n// as'); e=len(t) if e<0 else e
  j=t.rfind('}',0,e)
  while j>0 and t[j+1:j+2]==';': j=t.rfind('}',0,j)
  d=0
  for i in range(j,-1,-1):
    if t[i]=='}': d+=1
    elif t[i]=='{':
      d-=1
      if d==0: return i,j
  return None
def stm(b):
  o=[]; d=0; k=0; i=0
  while i<len(b):
    c=b[i]
    if c in '({[': d+=1
    elif c in ')}]':
      d-=1
      if c=='}' and d==0:
        r=b[i+1:].lstrip()
        if not r.startswith(('else','while',';',',',')')) : o.append(b[k:i+1].strip()); k=i+1
    elif c==';' and d==0: o.append(b[k:i+1].strip()); k=i+1
    i+=1
  if b[k:].strip(): return None
  return [x for x in o if x]
def go(a,t,fl,secs):
  if 'wkc2.h' not in t: t='#include "wkc2.h"\n'+t
  gmk.FL[:]=fl; b=body(t)
  if not b: return
  st=stm(t[b[0]+1:b[1]])
  if not st or len(st)<4 or len(st)>60: return
  gmk.init(a,t); f=io.StringIO()
  with contextlib.redirect_stdout(f): r=climb(lambda q:t[:b[0]+1]+' '+' '.join(q)+' '+t[b[1]:],st,secs,1,'oca_'+a)
  L=f.getvalue().split('\n'); s=L[0]; e=[x for x in L if x.startswith('end')][0]
  m1=eval(s[6:]); m2=eval(e[4:e.index(')')+1])
  if m2<m1: print(a,len(st),m1,'->',m2,flush=True)
  else: os.remove(S+'/oca_%s.cpp'%a)
if __name__=='__main__':
  sec=float(sys.argv[1]); k,n=map(int,sys.argv[2].split('/')); end=time.time()+float(sys.argv[3]); L=[]
  if len(sys.argv)>4:
    for x in sys.argv[4:]: a,f=x.split('='); f,fl=f.split(':'); L.append((a,f,fl.split()))
  else:
    for l in open(os.environ.get('LST',S+'/open.txt')):
      f=l.split(); L.append((f[0],S+'/best/%s.cpp'%f[0],f[3:]))
  c=0
  for a,f,fl in L[k::n]:
    if time.time()>end: break
    try: go(a,open(f).read(),fl,sec); c+=1
    except Exception as e: print(a,'ERR',str(e)[:80],flush=True)
  print('done',c)
