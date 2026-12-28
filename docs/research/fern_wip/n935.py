import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n934 import *
if __name__=='__main__':
  show(tr(W,Y1['j4']))
  Z={}
  NF="int fd() const { return dfd(); }"
  Z['w1']=rp((NF,"u32 fd() const { return dfd(); }"))
  Z['w2']=rp(('  virtual E ddp() const;','  int fd() const __attribute__((always_inline)) { return dfd(); }\n  virtual E ddp() const;'),(NF,''))
  Z['o1']=rp(('It operator-(int n) const { It t(*this); t += -n; return t; }','It operator-(int n) const __attribute__((always_inline)) { It t(*this); t += -n; return t; }'))
  Z['o2']=rp(('It& operator+=(int n) { p += n; return *this; }','It& operator+=(int n) __attribute__((always_inline)) { p += n; return *this; }'))
  Z['e1']=q('mne(v, fd)'); 
  Z={k:v for k,v in Z.items() if k!='e1'}
  HM=lambda b:rp(('static inline It ene(','static inline It mne(Bs<E>& b, u32 n);\nstatic inline It ene('),('struct Mw_%s {'%A,'static inline It mne(Bs<E>& b, u32 n) { %s }\nstruct Mw_%s {'%(b,A)),('ene(v) - fd','mne(v, fd)'))
  Z['m1']=HM('return ene(b) - n;'); Z['m2']=HM('It t = ene(b); t += -(int)n; return t;'); Z['m3']=HM('return It(b.my() + b.m_n) - n;')
  Z['pu']=rp(('  Oi_%s putm('%A,'  static Oi_%s pue(Oi_%s d, const It& p, u32 n) { return puc(d, p, n); }\n  Oi_%s putm('%(A,A,A)),('d = puc(d, ene(v) - fd, fd)','d = pue(d, ene(v) - fd, fd)'))
  Z['n1']=rp(('It operator-(int n) const','It operator-(u32 n) const'),('t += -n','t += -(int)n'))
  Z['n2']=rp(('It operator-(int n) const','It operator-(u32 n) const'))
  Z['sz']=rp(('return It(b.my() + b.m_n)','E* e = b.my(); return It(e + b.m_n)'))
  Z['s2']=rp(('return It(b.my() + b.m_n)','const Bs<E>& c = b; return It(c.my() + c.m_n)'))
  Z['s3']=rp(('return It(b.my() + b.m_n)','return beg(b) + b.m_n'),('static inline It ene(','static inline It beg(Bs<E>& b);\nstatic inline It ene('))
  Z['s4']=rp(('return It(b.my() + b.m_n)','It t(b.my()); t += b.m_n; return t'))
  for a in ('b','d'): 
    for b in ('n1','n2','m1'): Z[a+b]=ap(X[a],Z[b]) if b=='m1' else None
  J=[(tr(W,Z[k]),k) for k in Z if Z[k]]; ev([j for j in J if j[0]],out='w_35')
