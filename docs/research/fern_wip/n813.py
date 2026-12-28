import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n810 import *
def px(c,it=IW,s=0,dg=0):
  t=wide(it,s,dg).replace('  void inc() {','  void incx() __asm__("fn_0102b48c");\n  void inc() {')
  p=[m.start() for m in re.finditer(r'\+\+f\b',t)]
  for i in sorted(c,reverse=True): t=t[:p[i]]+'f.incx()'+t[p[i]+3:]
  return t
if __name__=='__main__':
  J=[(px(c),str(c)) for c in itertools.combinations(range(6),2)]
  sc(J,A=AW,Y=YW)
