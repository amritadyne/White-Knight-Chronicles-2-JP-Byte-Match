from fb6 import *
s0=c1(X['0'],X['0']); HD=open(S+'/inc/wkc2_xstring.h').read()
AT="E& at(u32 i) { return my()[i]; }"; assert AT in HD
W={'0':AT,'a':"E& at(u32 i) { return *(my() + i); }",'b':"E& at(u32 i) { E* p_ = my(); return p_[i]; }",'c':"E& at(u32 i) { return (BUF <= m_r ? u.p : u.b)[i]; }",'d':"E& at(u32 i) { return (m_r < BUF ? u.b : u.p)[i]; }",'e':"E& at(const u32& i) { return my()[i]; }",'f':"E& at(u32 i) { return i[my()]; }",'g':"E& at(int i) { return my()[i]; }",'h':"typedef E* It; It bg() { return my(); } E& at(u32 i) { return *(bg() + i); }"}
MO=['#define XS_MY2\n','#define XS_MY2 2\n','']
Q2={'0':rp(),'q':rp((C1+";\n      else pre",C1+", (void)0;\n      else pre")),'w':rp(("else if (f.eq(l) || p[o] != *f) "+C1+";\n      else pre = true;","else if (!f.eq(l) && p[o] == *f) pre = true;\n      else "+C1+";")),
'k':rp(("else if (f.eq(l) || p[o] != *f) "+C1+";\n      else pre = true;","else { if (f.eq(l) || p[o] != *f) "+C1+"; else pre = true; }"))}
J=[]
for n in (0,1,2,3):
  for w in W:
    for m in range(3):
      for q in Q2:
        t2=Q2[q](s0.replace('@@',PD*n)).replace('#define XS_MY2\n',MO[m]).replace('#include "wkc2_xstring.h"',HD.replace(AT,W[w]))
        J.append((t2,(n,w,m,q)))
with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
d=defaultdict(list)
for a,k in R: d[a].append(k[1])
for a in sorted(d,key=len)[:12]: print(a,'|',len(d[a]),d[a][:4])
z=[a for a in d if '223-224' not in a and a!='x']; print('no223',[(a[:80],d[a][:3]) for a in sorted(z,key=len)[:6]])
