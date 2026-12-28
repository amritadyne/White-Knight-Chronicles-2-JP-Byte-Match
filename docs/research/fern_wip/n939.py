import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n938 import *
CP="({ const u32& a_ = n; (u32)io.width() <= a_; })"
CV={'n':rp(),'w':rp((CP,"(u32)io.width() <= n")),'v':rp((CP,"({ const u32& a_ = (u32)io.width(); a_ <= n; })"))}
Y1.update({'l1':q('({ It t_ = ene(v); const int m_ = -(int)fd; t_ += m_; t_; })'),
'l2':q('({ const E* q_ = ene(v).p; q_ += -(int)fd; It(q_); })'),
'l3':q('({ const E* q_ = ene(v).p; q_ = q_ + -(int)fd; It(q_); })'),
'l4':q('({ It t_ = ene(v); It u_(t_.p + -(int)fd); u_; })'),
'l5':q('({ It t_ = ene(v); t_ = It(t_.p + -(int)fd); t_; })'),
'l6':q('({ int m_ = -(int)fd; ene(v) + m_; })')})
if __name__=='__main__':
  J=[(tr(W,Y1[a],CV[c]),a+c) for a in Y1 if a[0] in 'jl' for c in CV]
  J+=[(tr(W,Y1[a],pad(n)),a+str(n)) for a in ('j7','j2','j3') for n in (30,60,100,150,200,300)]
  ev([j for j in J if j[0]],out='w_39')
