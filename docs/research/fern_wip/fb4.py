from fb2 import *
V1="(char)(col < 127 ? col : 127)"
X={'0':C1,'r':"({ char& r_ = s.at(fi); r_ = %s; })"%V1,'v':"({ const char v_ = %s; s.at(fi) = v_; })"%V1,'m':"*(s.my() + fi) = "+V1,'m2':"*(fi + s.my()) = "+V1,'n':"({ char* const& m_ = s.my(); m_[fi] = %s; })"%V1,'nn':"({ char* const m_ = s.my(); m_[fi] = %s; })"%V1,'i':"({ const u32& i_ = fi; s.at(i_) = %s; })"%V1,'j':"({ const u32& i_ = fi; s.my()[i_] = %s; })"%V1,'ii':"({ const int i_ = fi; s.my()[i_] = %s; })"%V1,'p':"({ char* m_ = s.my(); m_ += fi; *m_ = %s; })"%V1,'u':"*(char*)((u32)s.my() + fi) = "+V1}
if __name__=='__main__':
  J=[(c1(X[x],X[y]).replace('@@',PD*n).replace(I0,I2[i]),'%d%s,%s,%s'%(n,i,x,y)) for n in range(4) for i in ('0','n0','nb') for x in ('0','r','v','m') for y in X]
  ev(J,out='fb4',top=12)
