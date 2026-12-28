import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n933 import *
def q(x): return rp(('ene(v) - fd',x))
Y1={'j':q('It(ene(v).p - fd)'),'j1':q('It(ene(v).p + -(int)fd)'),'j2':q('It(v.my() + v.m_n - fd)'),'j3':q('It(ene(v).p - (int)fd)'),
'j4':q('({ It t_ = ene(v); t_ += -(int)fd; t_; })'),'j5':q('({ It t_ = ene(v); t_.p -= fd; t_; })'),'j6':q('({ It t_ = ene(v); t_.p -= (int)fd; t_; })'),'j7':q('({ It t_ = ene(v); t_.p += -(int)fd; t_; })'),
'j8':q('({ It t_ = ene(v); int m_ = -(int)fd; t_.p += m_; t_; })'),
'k1':rp(('d = puc(d, ene(v) - fd, fd)','It t_ = ene(v); t_ += -(int)fd; d = puc(d, t_, fd)'),),
'k2':rp(('It& operator+=(int n) { p += n; return *this; }','It& operator+=(int n) { p = p + n; return *this; }')),
'k3':rp(('int fd() const { return dfd(); }','int fd() const { return dfd(); } int fd2() const { return fd(); } int fd3() const { return fd2(); }'),('u32 fd = p->fd()','u32 fd = p->fd3()')),
}
J=[(tr(W,Y1[k]),k) for k in Y1]
J+=[(tr(W,X['f2'],Y1[k]),'2'+k) for k in Y1 if k!='k3']+[(tr(W,X['a'],Y1[k]),'a'+k) for k in ('k1','k2')]
if __name__=='__main__': ev([j for j in J if j[0]],out='w_34')
