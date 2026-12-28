import os,itertools; S=os.environ['S']; from kp import *
s=open(S+'/n286.py').read(); exec(s[:s.index('\nM=[')])
FF=['if (@a !Is_X::fail() @b && @c Is_X::rdbuf()->pubsync() == -1 @d) Is_X::setstate(4); return *this;']
def mk(p,q):
  e=lambda k,a,b,s: s.replace(a,'__builtin_expect(').replace(b,', %d)'%k) if k is not None else s.replace(a,'').replace(b,'')
  return e(q,'@c','@d',e(p,'@a','@b',FF[0]))
O=[None,0,1]; J=[]
for a in itertools.product(O,O):
 for b in itertools.product(O,O):
  for g in (0,1):
    h=hd.replace(F,mk(*a)).replace('Os_X& flush()','Os_X& f2() { %s } Os_X& flush()'%mk(*b))
    x2=X[2].replace('flush','f2')
    b_='W_X::~W_X() { bool l; '+C+' '+('if (l) { %s }'%(A01+x2) if not g else 'if (l) { %s } if (l) { %s }'%(A01,x2))+' }\n'
    J.append(((h+b_).replace('_X','_00bb3d74'),(a,b,g)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:20]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
