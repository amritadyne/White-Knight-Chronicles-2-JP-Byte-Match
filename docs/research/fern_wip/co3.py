from co2 import *
import itertools
i=PRE.index('static inline u32 lxfrm('); HP=PRE[:i]; X_='xfrm_0104ebb4(f1, f2, n1, h)'
print(PRE[i:][:700])
DC_=['u32 c = 0; u32 n1 = l1 - f1; Bs<E> s;','Bs<E> s; u32 c = 0; u32 n1 = l1 - f1;']
LL=['for (;;) { u32 n = %s + 1; c += n; if (n1 < n) @ u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n; f2 += m; n1 -= n; }'%X_,
'for (u32 n, m; ; f1 += n, f2 += m, n1 -= n) { n = %s + 1; c += n; if (n1 < n) @ m = Tr<E>::len(f2) + 1; if (n1 <= m) @ }'%X_,
'for (;;) { u32 n = %s + 1; c += n; if (n1 < n) @ u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n, n1 -= n; f2 += m; }'%X_,
'while (true) { u32 n = %s; c += ++n; if (n1 < n) @ u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @ f1 += n; f2 += m; n1 -= n; }'%X_]
EX=[('return c;',''),('break;',' return c;')]
RT=[('u32',C,'%s'),]
SIG={'v':('static inline u32 lxfrm(E* f1, E* l1, const E* f2, const E* l2, const u32& h) {',C),'r':('static inline void lxfrm(E* f1, E* l1, const E* f2, const E* l2, const u32& h, u32& c) {',None)}
LV={'a':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (@) @@ }'%C,'k':'for (c = l - f; 0 < c; ) { s.resize(c); const u32 k = %s; c = k; if (@k) @@ }'%C,'n':'for (c = l - f; 0 < c; ) { s.resize(c); const u32& k = %s; c = k; if (@k) @@ }'%C,'w':'c = l - f; while (0 < c) { s.resize(c); c = %s; if (@) @@ }'%C}
CM={'1':('c <= s.size()','break;'),'2':('s.size() >= c','break;'),'3':('s.size() < c','continue; break;'),'4':('c > s.size()','continue; break;'),'5':('({ const u32& z_ = s.size(); z_ >= c; })','break;'),'6':('({ u32 z_ = s.size(); z_ >= c; })','break;'),'7':('({ const u32& z_ = c; s.size() >= z_; })','break;'),'8':('!(s.size() < c)','break;')}
def lv(l,c):
  t=LV[l]; q,b=CM[c]
  return t.replace('@@',b).replace('@k',re.sub(r'\bc\b','k',q)).replace('@',q)
if __name__=='__main__':
  J=[]
  for d,x,e,l,c,r in itertools.product(range(2),range(4),range(2),LV,CM,('0','b')):
    b_=SIG['v'][0]+'\n  '+DC_[d]+'\n  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }\n  '+LL[x].replace('@',EX[e][0])+EX[e][1]+'\n}\n'
    J.append(((HP+b_+FN%('u32',lv(l,c))).replace(RO,RZ[r]),'%d%d%d%s%s%s'%(d,x,e,l,c,r)))
  print(len(J)); ev(J,out='co3',top=8); show(open(S+'/co3.cpp').read(),w=130)
