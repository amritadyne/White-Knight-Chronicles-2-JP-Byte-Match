# wt.py: W(addr, body, flags='-O2 -fexceptions', alts=[]) scores a hand-written draft (register-blind), tries alternatives (marker '@@x' lists), then throw() toggles
import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *; import thr,os,random
from concurrent.futures import ThreadPoolExecutor
def lst(ad,sig): return ', '.join
def stub(ret,ad,sig,thr_=True):
  ps=[x.strip() for x in sig.split(',')] if sig else []
  a=', '.join('%s a%d'%(x,i) for i,x in enumerate(ps)); r=', '.join('"%s"(%sa%d)'%('f' if x in('float','double') else 'r','&' if x in ('R20','R12','Rh','Rz') or '&' in x else '',i) for i,x in enumerate(ps))
  t='fn_00bc3c80(0); ' if thr_ else ''
  p='extern "C" void fn_00bc3c80(void*);\n' if thr_ else ''
  if ret=='void': return p+'extern "C" __attribute__((noinline)) void stub_%s(%s) { %s__asm__ __volatile__("" : : %s); }\n'%(ad,a,t,r)
  return p+'extern "C" __attribute__((noinline)) %s stub_%s(%s) { %s r; %s__asm__ __volatile__("" : "=%s"(r) : %s); return r; }\n'%(ret,ad,a,ret,t,'f' if ret=='float' else 'r',r)
def err(t):
  open('/tmp/claude-0/cce.cpp','w').write(t); import subprocess
  B='tools/ppu-gcc'; r=subprocess.run([B+'/bin/ppu-lv2-g++','-B'+B+'/libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'/ppu-lv2/bin/','-Iinclude','-maltivec','-O2','-fexceptions','-include','wkc2.h','-S','/tmp/claude-0/cce.cpp','-o','/dev/null'],capture_output=True,text=True); print('\n'.join(l[:220] for l in r.stderr.split('\n') if 'error' in l)[:1200])
def W(ad,body,flags='-O2 -fexceptions',alts=(),mx=200,th=1,show=45):
  body=body.replace('@A',ad); hd='// for: %s\n// flags: %s\n//BODY\n// game\n'%(ad,flags)
  if '#include "wkc2.h"' not in body: body='#include "wkc2.h"\n'+body
  import math; N=math.prod(len(v) for _,v in alts)
  def mkc(c):
    y=body
    for (m,v),i in zip(alts,c): y=y.replace(m,v[i])
    return hd+y
  if N<=mx: CS=list(itertools.product(*[range(len(v)) for _,v in alts])); 
  if N<=mx:
    with ThreadPoolExecutor(4) as ex: R=sorted(zip(ex.map(lambda c:ns(mkc(c)),CS),CS))
  else:
    D={}
    def ev(cs):
      cs=[c for c in dict.fromkeys(cs) if c not in D][:max(0,mx-len(D))]
      with ThreadPoolExecutor(4) as ex:
        for c,v in zip(cs,ex.map(lambda c:ns(mkc(c)),cs)): D[c]=v
    cur=tuple([0]*len(alts)); ev([cur]); K=[k for k in range(len(alts)) if len(alts[k][1])>1]; random.seed(1)
    if D[cur]==999999: ev([tuple(random.randrange(len(v)) for _,v in alts) for _ in range(16)]); cur=min(D,key=lambda c:(D[c],c))
    while len(D)<mx and D[cur]:
      n0=len(D); old=D[cur]
      ev([cur[:k]+(i,)+cur[k+1:] for k in K for i in range(len(alts[k][1]))])
      # combine all single-marker gains
      g=[(min((D.get(cur[:k]+(i,)+cur[k+1:],10**9),i) for i in range(len(alts[k][1]))),k) for k in K]; z=list(cur)
      cc=[]
      for (v,i),k in sorted(g):
        if v<D[cur]: z[k]=i; cc.append(tuple(z))
      ev(cc); cur=min(D,key=lambda c:(D[c],c))
      if D[cur]==old:
        ties=[(k,i) for k in K for i in range(len(alts[k][1])) if D.get(cur[:k]+(i,)+cur[k+1:],10**9)<=old+3000]
        cc=[]
        for _ in range(48):
          z=list(cur)
          for _ in range(random.choice((2,2,3))):
            if ties and random.random()<.7: k,i=random.choice(ties)
            else: k=random.choice(K); i=random.randrange(len(alts[k][1]))
            z[k]=i
          cc.append(tuple(z))
        ev(cc); cur=min(D,key=lambda c:(D[c],c))
        if len(D)==n0: break
    R=sorted((v,c) for c,v in D.items())
  R=[(v,c,mkc(c)) for v,c in R[:4]]
  s,c,y=R[0]; print('==',ad,s,c,[(r[0],r[1]) for r in R[1:4]] if len(R)>1 else '')
  if s==999999: err(y); return
  while th and s and 'fexceptions' in flags:
    T=thr.toks(y)
    if not T: break
    with ThreadPoolExecutor(3) as ex: Z=list(ex.map(lambda i:ns(thr.flip(y,i)),range(len(T))))
    m=min(Z)
    if m>=s: break
    s=m; print('  thr',T[Z.index(m)][2],s); y=thr.flip(y,Z.index(m))
  fn='build/heron/uk/%s.cpp'%ad
  if os.path.exists(fn) and ns(open(fn).read())<s: print('  older draft better, kept'); return
  open(fn,'w').write(y)
  if s: print('\n'.join(l[:95] for l in nl(y)[:show]))
  else: os.system('bash /tmp/claude-0/fx.sh %s'%ad)
