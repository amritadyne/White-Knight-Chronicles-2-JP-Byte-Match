"""lit.py ADDR FILE [FLAGS]: turn extern vector constants of a draft into literals returned by inline functions (every subset), keep the best."""
from hv1 import *; import itertools
VAL={'pa':'{4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}','pb':'{8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}','sg':'{0x80000000,0x80000000,0x80000000,0x80000000}'}
def main(a,b):
  init(a,b); names=[]
  for m in re.finditer(r'extern (?:const )?(V4|U4|B4|I4) ([^;\[]+);',b):
    for n in m[2].split(','):
      names.append((m[1],n.strip()))
  used=[(t,n) for t,n in names if len(re.findall(r'\b%s\b'%n,b))>1]; print(used)
  def cv(b,sub,mode):
    for t,n in sub:
      k=[x for x in re.finditer(r'extern (?:const )?%s [^;\[]*\b%s\b[^;]*;'%(t,n),b)][0]
      rest=[x.strip() for x in k[0][k[0].index(t)+len(t):-1].split(',') if x.strip()!=n]
      d=('extern const %s %s; '%(t,', '.join(rest)) if rest else '')
      v=VAL.get(n) or {'V4':'{%d.5f,2,3,4}','U4':'{%d,2,3,4}','I4':'{%d,2,3,4}','B4':'{%d,1,2,3,4,5,6,7,8,9,10,11,12,13,14,17}'}[t]%(sum(map(ord,n))%90+3)
      use=n+'_()' if mode==0 else n+'_'
      new='static inline %s %s_() { const %s z = %s; return z; } '%(t,n,t,v) if mode==0 else 'static const %s %s_ = %s; '%(t,n,v)
      b=b[:k.start()]+d+new+re.sub(r'\b%s\b'%n,use,b[k.end():])
    return b
  J=[(b,'0')]
  for r in range(1,len(used)+1):
    for sub in itertools.combinations(used,r):
      for mode in (0,1):
        try: J.append((cv(b,sub,mode),(mode,)+tuple(n for _,n in sub)))
        except Exception as e: pass
  J=J[:400]; ev(J,out='hp/lit_%s'%a,top=4); return J
if __name__=='__main__':
  if len(sys.argv)>3: gmk.FL[:]=sys.argv[3].split()
  main(sys.argv[1],open(sys.argv[2]).read())
