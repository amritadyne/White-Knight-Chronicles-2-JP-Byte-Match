"wide money_puts: 01042770 (double), 0103fdec (string)"
import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n630; from n630 import *
TD='  ~Bs() { T::tidy(this, true, 0); }'
CC='  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }'; assert CC in H2
HB=H2.replace(CC,CC.replace('assign(s','assigni(s'))
JD=[]
MKS={'v':"static inline u16 mk(char c, void* cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }",'r':"static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }"}
D='bool neg = false; if (v < 0) neg = true, v = -v; u32 x; for (x = 0; 1e35 <= v && x < 5000; x += 10) v /= 1e10; '
for dn,d in {'c':HB,'j':HB.replace(TD,'  ~Bs() { tidy(true); }'),'i':HB.replace(TD,'  __attribute__((always_inline)) ~Bs() { tidy(true); }')}.items():
 for mn,m in MKS.items():
  for n,b in {'0':'Bs<E> s; char b[40]; int n = spf_A(b, "%.0Lf", v);','1':'char b[40]; Bs<E> s; int n = spf_A(b, "%.0Lf", v);'}.items():
   for k,e in {'0':' for (int k = 0; k < n; ++k) s.appendi(1, mk(b[k], cv)); s.appendi(x, mk(\'0\', cv));','1':' for (int k = 0; k < n; ++k) { E w = mk(b[k], cv); s.appendi(1, w); } E z = mk(\'0\', cv); s.appendi(x, z);'}.items():
    t,sy=mk('01042770','u16','01037b64','double v',D+b+e+' return putm(d, i, io, fill, neg, s);',h=d)
    JD.append((t.replace(MKS['r'].replace('_A','_01042770'),m.replace('_A','_01042770')),dn+mn+n+k))
a='01042770'
if __name__=='__main__':
  r=shape(a,sy,JD,['-O2']); print([x[:2] for x in r][:20]); print(run(a,sy,[JD[x[2]] for x in r[:30]],['-O2'])[:2]); open(S+'/mp_%s.cpp'%a,'w').write(JD[r[0][2]][0])
