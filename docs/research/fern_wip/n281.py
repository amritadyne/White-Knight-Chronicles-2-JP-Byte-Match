import os,random,re,itertools,sys; S=os.environ['S']; from kp import *
H=open(S+'/w2.cpp').read().split('\n'); H='\n'.join(H[:5]).replace('_00bb3d74','_X')
fail='bool fail() const { return (rdstate() & 6) != 0; }'; assert fail in H
FA=[fail,'bool fail() const { return ((int)rdstate() & 6) != 0; }','bool fail() const { return (st & 6) != 0; }','int fail() const { return rdstate() & 6; }','bool fail() const { return rdstate() & 6; }','bool bad() const { return (rdstate() & 6) == 0; } bool fail() const { return !bad(); }']
PS=['int pubsync() { return sync(); }','int pubsync() { int r = sync(); return r; }','int pubsync() { return sync() == -1 ? -1 : 0; }']
CL=['void clear(int s, bool r = false) { fn_00bae3b8(this, s, r); }','void clear(int s = 0) { fn_00bae3b8(this, s, false); }','void clear(int s, bool r = false) { fn_00bae3b8(this, sb == 0 ? s | 4 : s, r); }']
ST=['void setstate(int s) { if (s != 0) clear((int)rdstate() | s); }','void setstate(int s) { clear((int)rdstate() | s); }','void setstate(int s) { if (s == 0) return; clear((int)rdstate() | s); }']
FL=['if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);','if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); }','int s = 0; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s |= 4; Is_X::setstate(s);','if (Is_X::fail()) ; else if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);',
'if (Is_X::fail() == false && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);','if (!(Is_X::fail() || Is_X::rdbuf()->pubsync() != -1)) Is_X::setstate(4);','bool ok = !Is_X::fail(); if (ok && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);','int s = 0; if (!Is_X::fail()) s = Is_X::rdbuf()->pubsync(); if (s == -1) Is_X::setstate(4);','if (Is_X::fail()) return *this; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);']
LK=['struct Lk_X { int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); } };','struct Lk_X { int k; Lk_X(int n) { k = n; if (k < 8) fn_00b97664(k); } ~Lk_X() { if (k < 8) fn_00b975e8(k); } };']
BD=['bool l = false; { Lk_X k(2); if (--g_cnt_X == 0) l = true; } if (l) { @F }','bool l = false; { Lk_X k(2); --g_cnt_X; if (g_cnt_X == 0) l = true; } if (l) { @F }','bool l = false; { Lk_X k(2); if (0 < --g_cnt_X) ; else l = true; } if (l) { @F }',
'bool l = false; { Lk_X k(2); if (!--g_cnt_X) l = true; } if (!l) return; @F','int l = 0; { Lk_X k(2); if (--g_cnt_X == 0) l = 1; } if (l != 0) { @F }','int l = 0; { Lk_X k(2); if (--g_cnt_X == 0) l = 1; } if (l == 1) { @F }','bool l = true; { Lk_X k(2); if (--g_cnt_X != 0) l = false; } if (l) { @F }',
'bool l = true; { Lk_X k(2); if (--g_cnt_X != 0) l = false; } if (!l) return; @F','bool l = true; { Lk_X k(2); if (--g_cnt_X == 0) l = false; } if (!l) { @F }','int l; { Lk_X k(2); l = --g_cnt_X; } if (l == 0) { @F }','int l; { Lk_X k(2); l = --g_cnt_X; } if (l != 0) return; @F','{ Lk_X k(2); if (--g_cnt_X != 0) return; } @F','bool l; { Lk_X k(2); l = !--g_cnt_X; } if (l) { @F }']
Z='''static inline bool z_X() { Lk_X k(2); if (--g_cnt_X == 0) return true; return false; }
static inline bool y_X() { Lk_X k(2); if (--g_cnt_X == 0) return false; return true; }
static inline int x_X() { Lk_X k(2); if (--g_cnt_X == 0) return 0; return 1; }
static inline int w_X() { Lk_X k(2); if (--g_cnt_X == 0) return -1; return 0; }
static inline Os_X* v_X() { Lk_X k(2); if (--g_cnt_X == 0) return g_om_X; return 0; }
static inline void fl(Os_X& o) { o.flush(); }
'''
FF=['g_om_X[0].flush(); g_om_X[1].flush(); g_om_X[2].flush();','fl(g_om_X[0]); fl(g_om_X[1]); fl(g_om_X[2]);']
random.seed(int(sys.argv[1])); J=[]; seen=set()
D=[FA,PS,CL,ST,FL,LK,BD,FF]
while len(J)<int(sys.argv[2]):
  c=tuple(random.randrange(len(x)) for x in D)
  if c in seen: continue
  seen.add(c); v=[x[i] for x,i in zip(D,c)]
  h=H.split('\n'); 
  t='\n'.join([h[0],h[1],v[5],h[3].replace(PS[0],v[1]),h[4].replace(fail,v[0]),'struct Is_X : Ib_X { Sb_X* sb; void* tie; char f; %s %s Sb_X* rdbuf() const { return sb; } };'%(v[2],v[3]),
   'struct Os_X : virtual Is_X { Os_X(); virtual ~Os_X(); Os_X& flush() { %s return *this; } };'%v[4],'Os_X g_om_X[3];','struct W_X { ~W_X(); };',Z+'W_X::~W_X() { %s }'%v[6].replace('@F',v[7])])+'\n'
  J.append((t.replace('_X','_00bb3d74'),c))
if __name__=='__main__':
  R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:14]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
