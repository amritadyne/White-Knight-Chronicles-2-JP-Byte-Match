import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n939 import *
CV.update({'a':rp((CP,"({ u32 a_ = (u32)io.width(); a_ <= n; })")),'b':rp((CP,"!(n < (u32)io.width())")),'c':rp((CP,"n >= (u32)io.width()")),'d':rp((CP,"({ const u32& a_ = n; a_ >= (u32)io.width(); })"))})
YY={}
for nm,e in {'m':'({ It t_ = ene(v); int m_ = -(int)fd; It u_(t_.p + m_); u_; })','m2':'({ It t_ = ene(v); It u_(t_.p + -(int)fd); u_; })','m3':'({ It t_ = ene(v); It u_(t_.p - (int)fd); u_; })',
'm4':'({ It t_ = ene(v); const E* q_ = t_.p; q_ += -(int)fd; It u_(q_); u_; })','m5':'({ It t_ = ene(v); int m_ = -(int)fd; const E* q_ = t_.p + m_; It u_(q_); u_; })',
'm6':'({ int m_ = -(int)fd; It t_ = ene(v); It u_(t_.p + m_); u_; })','m7':'({ It t_ = ene(v); int m_; m_ = fd; m_ = -m_; It u_(t_.p + m_); u_; })',
'm8':'({ It t_ = ene(v); const E* q_ = (const E*)((u32)t_.p + (u32)-(int)fd * 2); It u_(q_); u_; })',
'm9':'({ It t_ = ene(v); It u_(&t_.p[-(int)fd]); u_; })'}.items():
  YY[nm]=q(e)
if __name__=='__main__':
  J=[(tr(W,YY[a],CV[c]),a+c) for a in YY for c in ('n','w','v')]+[(tr(W,YY[a],CV[c]),a+c) for a in ('m2',) for c in CV if c not in 'nwv']
  ev([j for j in J if j[0]],out='w_40')
