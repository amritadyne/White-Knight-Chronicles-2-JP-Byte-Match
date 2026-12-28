import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import n715
h=open('include/wkc2_xstring.h').read(); AT_='  E& at(u32 i) { return my()[i]; }'; assert AT_ in h
AF={'0':AT_,'1':'  E& at(u32 i) { return *(my() + i); }','2':'  E& at(int i) { return my()[i]; }','3':'  E& at(u32 i) { return i[my()]; }','4':'  E& at(unsigned long i) { return my()[i]; }','5':'  E& at(u32 i) { E* q = my(); return q[i]; }','6':'  E& at(u32 i) { E* q = my(); q += i; return *q; }'}
G1="s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi;"; G2="s.at(fi) = (char)(col < 127 ? col : 127);"
CF={'0':G2,'1':'{ char c_ = (char)(col < 127 ? col : 127); s.at(fi) = c_; }','2':'{ char& r_ = s.at(fi); r_ = (char)(col < 127 ? col : 127); }','3':'s.at(fi) = (char)(127 <= col ? 127 : col);','4':'s.at(fi) = col < 127 ? (char)col : (char)127;'}
J=[]
for l in '70':
 for ak,af in AF.items():
  for ck,c in CF.items():
   for a3 in A3:
    for m in (0,2,3):
     def gf(t):
      q='  int an = -2;\n'; assert t.count(G2)==2; return EQE+t.replace(F1,L1s[l]).replace(q,q+D*m).replace(L3,A3[a3]).replace(G2,c)
     t,sy=mk('0102fb0c','u16',px=1,opt=Bo+'1\n',gf=gf); J.append((t.replace('#include "wkc2_xstring.h"',h.replace(AT_,af)),l+ak+ck+a3+str(m)))
r=run('0102fb0c',sy,J,['-O2']); print(r[:12]); open(S+'/lt_0102fb0c.cpp','w').write(J[r[0][2]][0])
