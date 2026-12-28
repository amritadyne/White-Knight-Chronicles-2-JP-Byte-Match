import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *
G1="s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi;"
AN={'0':G1,'1':'char* q_ = s.my(); q_[fi] = (char)(col < 127 ? col : 127); an = (int)fi;','2':'char* q_ = &s.at(fi); *q_ = (char)(col < 127 ? col : 127); an = (int)fi;','3':'an = (int)fi; s.at(an) = (char)(col < 127 ? col : 127);','4':'int k_ = fi; s.at(k_) = (char)(col < 127 ? col : 127); an = k_;','5':'an = (int)fi; s.at(fi) = (char)(col < 127 ? col : 127);','6':'char v_ = (char)(col < 127 ? col : 127); s.at(fi) = v_; an = (int)fi;','7':'s.at(an = (int)fi) = (char)(col < 127 ? col : 127);','8':'{ u32 k_ = fi + 1; k_++; } '+G1}
LP={'0':L2,'1':'for (E c_; (c_ = p[o]) != (E)0 && c_ != p[0]; ++o) ;','2':'for (; p[o] != (E)0; ++o) { E c_ = p[o]; E d_ = p[0]; if (c_ == d_) break; }','3':'E z_; for (; p[o] != (E)0 && (z_ = p[0], p[o] != z_); ++o) ;','4':'E y_, z_; for (; p[o] != (E)0 && (y_ = p[o], z_ = p[0], y_ != z_); ++o) ;','5':'E z_ = p[0]; for (; p[o] != (E)0 && p[o] != z_; ++o) ;','6':'while (p[o] != (E)0) { if (p[o] == p[0]) break; o++; }','7':'for (const E* q = p + o; *q != (E)0 && *q != p[0]; ++q) ++o;','8':'for (; p[o] != (E)0 && !eqe(p[o], p[0]); ++o) ;','9':'for (; p[o] != (E)0 && p[o] - p[0] != 0; ++o) ;'}
J=[]
for l in '70':
 for ak,x in AN.items():
  for k,y in LP.items():
   for m in (0,1,2,3,4):
    def gf(t):
     q='  int an = -2;\n'; assert G1 in t; return EQE+t.replace(F1,L1s[l]).replace(q,q+D*m).replace(G1,x).replace(L2,y)
    t,sy=mk('0102fb0c','u16',px=1,opt=Bo+'1\n',gf=gf); J.append((t,l+ak+k+str(m)))
r=run('0102fb0c',sy,J,['-O2']); print([x[:2] for x in r[:14]]); b={};c={}
for s,n,i in r: b.setdefault(n[1],s); c.setdefault(n[2],s)
print(b,c); open(S+'/lt_0102fb0c.cpp','w').write(J[r[0][2]][0])
