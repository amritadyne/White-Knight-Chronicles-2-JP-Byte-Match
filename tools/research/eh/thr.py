# thr.py ADDR...: greedy toggling of throw() on extern declarations (register-blind score)
import sys,re; sys.path.insert(0,'tools/research/eh'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
def toks(s):
  R=[]
  for m in re.finditer(r'\b(\w+)\((?:[^(){};]|\([^()]*\))*\)( throw\(\))?(?=;| __asm__)',s):
    pre=s[:m.start()]; k=max(pre.rfind(c) for c in ';{}\n')
    hd=pre[k+1:].strip()
    if (m[1].startswith('fn_') or '__asm__' in s[m.end():m.end()+12]) and re.search(r'\w[\w\s*&<>:]*$',hd or ' ') and not re.search(r'return|=|\(|new',hd): R.append((m.end(),m[2],m[1]))
    elif '__asm__' in s[m.end():m.end()+12] and not hd: R.append((m.end(),m[2],m[1]))
  return R
def flip(s,i):
  e,t,n=toks(s)[i]
  return s[:e-len(t)]+s[e:] if t else s[:e]+' throw()'+s[e:]
if __name__=='__main__':
  for a in sys.argv[1:]:
    fn='build/uk/%s.cpp'%a; s=open(fn).read(); b=b0=ns(s)
    T=toks(s)
    if not T or b in (0,999999): print(a,b,"skip",flush=True); continue
    while 1:
      with ThreadPoolExecutor(3) as ex: R=list(ex.map(lambda i:ns(flip(s,i)),range(len(T))))
      m=min(R)

      if m>=b: break
      s=flip(s,R.index(m)); b=m; open(fn,'w').write(s)
    print(a,b0,b,flush=True)
