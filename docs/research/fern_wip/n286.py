import os; S=os.environ['S']; from kp import *
s=open(S+'/n284.py').read(); exec(s[:s.index('\nJ=[]\n')])
FL+=['do { if (Is_X::fail()) break; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); } while (0); return *this;',
'if (Is_X::fail()) goto e; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); e: return *this;',
'if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); else return *this; } return *this;',
'if (Is_X::fail()) return *this; else if (Is_X::rdbuf()->pubsync() == -1) { Is_X::setstate(4); return *this; } else return *this;',
'Os_X* t = this; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *t;']
M=['void m1() { %s }'%f.replace('return *this','return') for f in FL if 'return *t;' not in f]
J=[]
for a in range(len(FL)):
 for b in range(len(FL)):
  for g in (0,1):
    if a==b: continue
    h=hd.replace(F,FL[a]).replace('Os_X& flush()','Os_X& f2() { %s } Os_X& flush()'%FL[b])
    x2=X[2].replace('flush','f2')
    b_='W_X::~W_X() { bool l; '+C+' '+('if (l) { %s }'%(A01+x2) if not g else 'if (l) { %s } if (l) { %s }'%(A01,x2))+' }\n'
    J.append(((h+b_).replace('_X','_00bb3d74'),(a,b,g)))
import random; random.seed(3); random.shuffle(J); J=J[:360]
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:20]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
