from gmk import *
b=open(S+'/near_0102fb0c_4.cpp').read(); init('0102fb0c',b)
I0="for (; p[o] != (E)0 && p[o] != p[0]; ++o) ;"
I1="  for (int o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;"
PD="{ int k_ = nf + 1; k_++; } "
B=re.sub(r'(\{ int k_ = nf \+ 1; k_\+\+; \} )+','@@',b,1)
II={'0':I0,'a':"for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;",'b':"while (p[o] != (E)0 && p[o] != p[0]) ++o;",'c':"for (; p[o] != (E)0 && !(p[o] == p[0]); ++o) ;",'d':"for (; p[o] != (E)0 && !(p[0] == p[o]); ++o) ;",'e':"for (; (E)0 != p[o] && p[0] != p[o]; ++o) ;",'f':"for (; p[o] != (E)0 && *p != p[o]; ++o) ;",'g':"for (; p[o] != (E)0 && !eqe(p[0], p[o]); ++o) ;",'h':"for (; p[o] != (E)0 && !eqe(p[o], p[0]); ++o) ;"}
A2="else if (p[o += col]"; assert A2 in b
AT={'0':rp(),'r':rp(("E& at(","E& at(")) if 0 else rp()}
S2={'0':rp(),'c':rp(("if (s.at(fi) != 0) o += s.at(fi);","if (s.at(fi) != 0) o += (u32)s.at(fi);")),'d':rp(("else if (p[o += col] == p[0]","else if (p[o = o + col] == p[0]"))}
if __name__=='__main__':
  J=[]
  for n in range(0,6):
    for i in II:
      for s in S2: J.append((S2[s](B.replace('@@',PD*n).replace(I0,II[i])),'%d%s%s'%(n,i,s)))
  ev(J,out='fb1')
