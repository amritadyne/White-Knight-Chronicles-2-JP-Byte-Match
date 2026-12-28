import os; S=os.environ['S']; from kp import *
s=open(S+'/n272.py').read(); exec(s[:s.index('\nJ=[]\n')])
I='Is_X::'
FL=['if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;',
'if (Is_X::fail()) return *this; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;',
'if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); } return *this;',
'if (!Is_X::fail()) { int r = Is_X::rdbuf()->pubsync(); if (r == -1) Is_X::setstate(4); } return *this;',
'int s = 0; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s |= 4; Is_X::setstate(s); return *this;',
'int s = 0; if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) s = 4; } if (s != 0) Is_X::setstate(s); return *this;',
'if (Is_X::fail() || Is_X::rdbuf()->pubsync() != -1) return *this; Is_X::setstate(4); return *this;',
'if (!Is_X::fail() && -1 == Is_X::rdbuf()->pubsync()) this->setstate(4); return *this;',
'Is_X* q = this; if (!q->fail() && q->rdbuf()->pubsync() == -1) q->setstate(4); return *this;',
'Is_X& q = *this; if (!q.fail() && q.rdbuf()->pubsync() == -1) q.setstate(4); return *this;']
W=W.replace('@FL return *this;','@FL')
X=[('',''),('Os_X& flush() {','void flush() {')]
C=['(--g_cnt_X == 0) l = true; else l = false','(--g_cnt_X != 0) l = false; else l = true']
O2=['@O0.flush(); @O1.flush(); @O2.flush();','(&@O0)->flush(); (&@O1)->flush(); (&@O2)->flush();','fl(@O0); fl(@O1); fl(@O2);','fp(&@O0); fp(&@O1); fp(&@O2);']
J=[]
for a in range(len(FL)):
 for v in range(2):
  for o in range(4):
   for d in (0,3):
    t=W.replace('@SET',ST[0]).replace('@FL',FL[a] if not v else FL[a].replace('return *this;','').replace('if (Is_X::fail()) ','if (Is_X::fail()) return;')).replace('@G',G[d][0]); 
    if v: t=t.replace(*X[1])
    t+='static inline void fl(Os_X& o) { o.flush(); }\nstatic inline void fp(Os_X* o) { o->flush(); }\nW_X::~W_X() { bool l; { Lk_X k(2); if '+C[0]+'; } if (l) { '+O2[o]+' } }\n'
    for i in range(3): t=t.replace('@O%d'%i,G[d][1]%i if d<3 else G[d][1]%'abc'[i])
    J.append((t.replace('_X','_00bb3d74'),(a,v,o,d)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2','-fno-guess-branch-probability']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:14]); open(S+'/w3.cpp','w').write(J[R[0][2]][0])
