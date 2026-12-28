from fb1 import *
I2={'0':I0,'n0':"for (; p[o] != (E)0 && ({ const E& a_ = p[0]; p[o] != a_; }); ++o) ;",'no':"for (; p[o] != (E)0 && ({ const E& a_ = p[o]; a_ != p[0]; }); ++o) ;",'v0':"for (; p[o] != (E)0 && ({ const int a_ = p[0]; p[o] != a_; }); ++o) ;",'vo':"for (; p[o] != (E)0 && ({ const int a_ = p[o]; a_ != p[0]; }); ++o) ;",
'nb':"for (; p[o] != (E)0 && ({ const E& a_ = p[o]; const E& b_ = p[0]; a_ != b_; }); ++o) ;",'nr':"for (; p[o] != (E)0 && ({ const E& b_ = p[0]; const E& a_ = p[o]; a_ != b_; }); ++o) ;",'e2':"for (; p[o] != (E)0 && ({ E a_, b_; a_ = p[o]; b_ = p[0]; a_ != b_; }); ++o) ;",'e3':"for (; p[o] != (E)0 && ({ E a_, b_; b_ = p[0]; a_ = p[o]; a_ != b_; }); ++o) ;"}
C1="s.at(fi) = (char)(col < 127 ? col : 127)"
assert B.count(C1)==2
def c1(x,y):
  p=B.split(C1); return p[0]+x+p[1]+y+p[2]
X={'0':C1,'r':"{ char& r_ = s.at(fi); r_ = (char)(col < 127 ? col : 127); }",'v':"{ const char v_ = (char)(col < 127 ? col : 127); s.at(fi) = v_; }",'m':"*(s.my() + fi) = (char)(col < 127 ? col : 127)",'i':"{ const u32& i_ = fi; s.at(i_) = (char)(col < 127 ? col : 127); }",'n':"{ char* const& m_ = s.my(); m_[fi] = (char)(col < 127 ? col : 127); }"}
if __name__=='__main__':
  J=[(c1(X[x],X[y]).replace('@@',PD*n).replace(I0,I2[i]),'%d%s,%s,%s'%(n,i,x,y)) for n in range(4) for i in I2 for x in X for y in X if x=='0' or y=='0' or x==y]
  J=[(re.sub(r'\};( an = )',r'}\1',s),k) for s,k in J]
  ev(J,out='fb2')
