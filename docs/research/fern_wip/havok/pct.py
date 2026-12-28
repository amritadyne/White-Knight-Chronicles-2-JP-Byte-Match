"""pct.py SECS K/N [ADDR=FILE:FLAGS ...] (default list open.txt): casts pointer arguments (this, &x, p) at calls to another pointer type
(char*, a base class, an unrelated struct) or to const, one at a time and greedily. Improvements: $S/pct_ADDR.cpp"""
import os,re,sys,time; S=os.environ['S']; sys.path.insert(0,S)
from kp import run
import io,contextlib
def cands(t):
  o=[]; e=t.find('// as'); ss=[m.group(1) for m in re.finditer(r'\bstruct (\w+) ?(?::[^{;]*)?\{',t[:e])]
  base=re.findall(r'struct \w+ ?: ?(?:public )?(\w+)',t[:e]); own=re.findall(r'struct (\w+) ?: ',t[:e])
  T=['char','void']+list(dict.fromkeys((base+own)[-14:]))
  for m in re.finditer(r'(?<=[(,])( ?)(this|&\w+(?:(?:->|\.)\w+)*|\w+)(?= ?[,)])',t[:e]):
    x=m.group(2)
    if re.match(r'\d|u?int$|char$|float$|void$|const$|u8$|u16$|u32$|s8$|bool$',x): continue
    pre=t[max(0,m.start()-60):m.start()]
    if re.search(r'(__asm__|if|while|return|sizeof|switch|operator\w*) ?\($',pre): continue
    for c in T:
      o.append((t[:m.start()]+m.group(1)+'((%s*)%s)'%(c,x)+t[m.end():],'%s*:%s@%d'%(c,x,m.start())))
  # member calls: x.f( -> ((T*)&x)->f( with the same type
  for m in re.finditer(r'\b(m_\w+)\.(?=\w+\()',t[:e]):
    x=m.group(1); o.append((t[:m.start()]+'(*&%s).'%x+t[m.end():],'amp:%s@%d'%(x,m.start())))
    o.append((t[:m.start()]+'((__typeof__(%s)*)&%s)->'%(x,x)+t[m.end():],'view:%s@%d'%(x,m.start())))
  return o
def go(a,t,fl,end,cut=500):
  y=re.search(r"// as \.(\S+)",t).group(1); best=st=None; path=[]
  while time.time()<end:
    C=cands(t); st_=max(1,len(C)//cut+(len(C)%cut>0)); J=[(t,'0')]+C[-cut:]
    with contextlib.redirect_stdout(io.StringIO()): r=run(a,y,J,fl)
    z=[x for x in r if x[1]=='0']; z0=z[0][0] if z else 9999
    if st is None: st=best=z0
    if r[0][0]>=z0: break
    best=r[0][0]; t=J[r[0][2]][0]; path.append(r[0][1]); open(S+'/pct_%s.cpp'%a,'w').write(t)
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
