from fb6 import *
YF={'a':"s.my()[(int)fi] = "+V1,'b':"({ char* const m_ = s.my(); m_[(int)fi] = %s; })"%V1,'c':"*(s.my() + (int)fi) = "+V1,'d':"s.my()[(s64)fi] = "+V1,'e':"({ char* m_ = s.my(); m_ += (int)fi; *m_ = %s; })"%V1,'f':"(&s.at(0))[(int)fi] = "+V1,'g':"({ char* const m_ = s.my(); const int i_ = fi; m_[i_] = %s; })"%V1}
J=[(c1(X[x],YF[y]).replace('@@',PD*n).replace(I0,I2[i]),'%d%s,%s,%s'%(n,i,x,y)) for n in range(5) for i in I2 for x in ('0','r') for y in YF]
def one2(j):
  O=O_(j[0]); return (df(O) if O else 'x',j[1])
with ThreadPoolExecutor(4) as p: R=list(p.map(one2,J))
d=defaultdict(list)
for a,k in R: d[a].append(k)
for a in sorted(d,key=len)[:12]: print(a,'|',len(d[a]),d[a][:6])
