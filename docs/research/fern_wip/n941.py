import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n940 import *
WL="  n = io.width() <= 0 || "+CP+" ? 0 : (u32)io.width() - n;\n"
ZZ={'0':WL,
'a':"  { const u32 w_ = (u32)io.width(); n = io.width() <= 0 || w_ <= n ? 0 : w_ - n; }\n",
'b':"  if (io.width() <= 0 || "+CP+") n = 0; else n = (u32)io.width() - n;\n",
'c':"  n = io.width() <= 0 || (u32)io.width() <= n ? 0 : (u32)io.width() - n;\n",
'd':"  if (io.width() <= 0 || (u32)io.width() <= n) n = 0; else n = (u32)io.width() - n;\n",
'e':"  n = 0 < io.width() && n < (u32)io.width() ? (u32)io.width() - n : 0;\n",
'f':"  if (0 < io.width() && n < (u32)io.width()) n = (u32)io.width() - n; else n = 0;\n",
'g':"  n = 0 < io.width() && ({ const u32& a_ = n; a_ < (u32)io.width(); }) ? (u32)io.width() - n : 0;\n",
'h':"  n = 0 < io.width() && ({ const u32& a_ = (u32)io.width(); n < a_; }) ? (u32)io.width() - n : 0;\n",
'i':"  n = io.width() <= 0 || ({ const u32& a_ = n; const u32& b_ = (u32)io.width(); b_ <= a_; }) ? 0 : (u32)io.width() - n;\n",
'j':"  n = io.width() <= 0 || ({ const u32& b_ = (u32)io.width(); const u32& a_ = n; b_ <= a_; }) ? 0 : (u32)io.width() - n;\n",
'k':"  { const u32 z_ = n; n = io.width() <= 0 || (u32)io.width() <= z_ ? 0 : (u32)io.width() - z_; }\n",
'l':"  { const u32 z_ = n; n = io.width() <= 0 || ({ const u32& a_ = z_; (u32)io.width() <= a_; }) ? 0 : (u32)io.width() - z_; }\n",
'm':"  { const int w_ = io.width(); n = w_ <= 0 || (u32)w_ <= n ? 0 : (u32)w_ - n; }\n",
}
if __name__=='__main__':
  b0=tr(W,YY['m']); assert WL in b0
  J=[(b0.replace(WL,ZZ[k]),k) for k in ZZ]
  open(S+'/near_wd.cpp','w').write(b0); ev(J,out='w_41')
