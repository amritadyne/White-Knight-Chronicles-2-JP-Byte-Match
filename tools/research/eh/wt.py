# wt.py: W(addr, body, flags='-O2 -fexceptions', alts=[]) scores a hand-written draft (register-blind), tries alternatives (marker '@@x' lists), then throw() toggles
import sys,re,itertools; sys.path.insert(0,'tools/research/eh'); from nsc import *; import thr,os,random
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
  open('build/uk/err.cc','w').write(t); import subprocess
  B='tools/ppu-gcc'; r=subprocess.run([B+'/bin/ppu-lv2-g++','-B'+B+'/libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'/ppu-lv2/bin/','-Iinclude','-maltivec','-O2','-fexceptions','-include','wkc2.h','-S','build/uk/err.cc','-o','/dev/null'],capture_output=True,text=True); print('\n'.join(l[:220] for l in r.stderr.split('\n') if 'error' in l)[:1200])
def W(ad,body,flags='-O2 -fexceptions',alts=(),mx=200,th=1,show=45):
  body=body.replace('@A',ad); hd='// for: %s\n// flags: %s\n//BODY\n// game\n'%(ad,flags)
  if '#include "wkc2.h"' not in body: body='#include "wkc2.h"\n'+body
  P=[]
  for c in itertools.product(*[range(len(v)) for _,v in alts]):
    y=body
    for (m,v),i in zip(alts,c): y=y.replace(m,v[i])
    P.append((c,hd+y))
  if len(P)>mx: random.seed(1); P=[P[0]]+random.sample(P,mx)
  with ThreadPoolExecutor(3) as ex: R=sorted(((s,c,y) for s,(c,y) in zip(ex.map(lambda p:ns(p[1]),P),P)),key=lambda z:(z[0],z[1]))
  s,c,y=R[0]; print('==',ad,s,c,[(r[0],r[1]) for r in R[1:4]] if len(R)>1 else '')
  if s==999999: err(y); return
  while th and s and 'fexceptions' in flags:
    T=thr.toks(y)
    if not T: break
    with ThreadPoolExecutor(3) as ex: Z=list(ex.map(lambda i:ns(thr.flip(y,i)),range(len(T))))
    m=min(Z)
    if m>=s: break
    s=m; print('  thr',T[Z.index(m)][2],s); y=thr.flip(y,Z.index(m))
  fn='build/uk/%s.cpp'%ad
  if os.path.exists(fn) and ns(open(fn).read())<s: print('  older draft better, kept'); return
  open(fn,'w').write(y)
  if s: print('\n'.join(l[:95] for l in nl(y)[:show]))
  else: print('exact by lines; confirm: python3 tools/try.py',fn,flags)
