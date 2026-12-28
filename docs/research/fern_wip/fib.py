# fib.py: model of libiberty's fibheap, to predict GCC 4.1's bbro order for blocks with equal keys
class N:
  def __init__(s,k,d): s.k=k;s.d=d;s.p=s.c=None;s.l=s.r=s;s.g=0
def ia(a,b):
  if a is a.r: a.r=a.l=b; b.r=b.l=a
  else: b.r=a.r; a.r.l=b; a.r=b; b.l=a
def rm(n):
  ret=None if n is n.l else n.l
  if n.p is not None and n.p.c is n: n.p.c=ret
  n.r.l=n.l; n.l.r=n.r; n.p=None; n.l=n.r=n; return ret
class H:
  def __init__(s): s.root=s.min=None; s.n=0; s.m={}
  def ir(s,n):
    if s.root is None: s.root=n; n.l=n.r=n
    else: ia(s.root,n)
  def ins(s,k,d): n=N(k,d); s.m[d]=n; s.ir(n); s.n+=1; s.min=n if s.min is None or n.k<s.min.k else s.min
  def dec(s,d,k): n=s.m[d]; n.k=k; assert n.p is None; s.min=n if n.k<=s.min.k else s.min
  def rr(s,n):
    if n.l is n: s.root=None
    else: s.root=rm(n)
  def ext(s):
    z=s.min; x=z.c; o=None
    while x is not o and x is not None:
      if o is None: o=x
      y=x.r; x.p=None; s.ir(x); x=y
    s.rr(z); s.n-=1
    if s.n==0: s.min=None
    else: s.cons()
    return z.d
  def cons(s):
    a=[None]*70
    while s.root is not None:
      x=s.root; s.rr(x); d=x.g
      while a[d] is not None:
        y=a[d]
        if x.k>y.k: x,y=y,x
        y.l=y.r=y
        if x.c is None: x.c=y
        else: ia(x.c.l,y)
        y.p=x; x.g+=1; a[d]=None; d+=1
      a[d]=x
    s.min=None
    for i in range(70):
      if a[i] is not None:
        s.ir(a[i]); s.min=a[i] if s.min is None or a[i].k<s.min.k else s.min
def order(seq,push,keys):
  """seq: blocks put aside in round 2, in order; keys: their keys (0 cold); push: block -> cold blocks it adds"""
  h=H()
  for b in seq:
    if keys.get(b,0)<0: h.ins(-.5,b); h.dec(b,keys[b])
    else: h.ins(0,b)
  q=H(); 
  while h.n:
    b=h.ext()
    if keys.get(b,0)<0:
      for c in push.get(b,()): q.ins(0,c)
    else: q.ins(0,b)
  o=[]
  while q.n:
    b=q.ext(); o.append(b)
  return o
if __name__=='__main__':
  import itertools
  seq=[8,4,15,11,18,21,28,24,30,33]; push={11:[14],4:[7],24:[27]}
  for ks in itertools.product((-1,-2,-3),repeat=3): print(ks,order(seq,push,dict(zip((4,11,24),ks))))
