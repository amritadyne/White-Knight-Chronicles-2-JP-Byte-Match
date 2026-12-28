import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n549 import *; from sh import shape
F3=['for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (s.size() < c) continue; break; }'%C,
'for (c = l - f; 0 < c; ) { s.resize(c); u32 k = %s; c = k; if (s.size() < k) continue; break; }'%C,
'for (c = l - f; 0 < c; ) { s.resize(c); u32 k = %s; c = k; if (s.size() < c) continue; break; }'%C,
'for (c = l - f; 0 < c; ) { s.resize(c); if (s.size() < (c = %s)) continue; break; }'%C,
'for (c = l - f; 0 < c; ) { s.resize(c); if ((c = %s) > s.size()) continue; break; }'%C,
'c = l - f; while (0 < c) { s.resize(c); c = %s; if (s.size() < c) continue; break; }'%C,
'u32 k = l - f; for (c = k; 0 < c; c = k) { s.resize(c); k = %s; if (s.size() < k) continue; c = k; break; }'%C,
'c = l - f; if (0 < c) do { s.resize(c); c = %s; if (s.size() < c) continue; break; } while (0 < c);'%C,
'c = l - f; if (0 < c) do { s.resize(c); c = %s; if (!(s.size() < c)) break; } while (0 < c);'%C,
'c = l - f; for (;;) { if (!(0 < c)) break; s.resize(c); c = %s; if (s.size() < c) continue; break; }'%C,
'c = l - f; a: if (0 < c) { s.resize(c); c = %s; if (s.size() < c) goto a; }'%C,
'c = l - f; while (0 < c && (s.resize(c), (c = %s) > s.size())) ;'%C,
'c = l - f; while (0 < c && (s.resize(c), c = %s, s.size() < c)) ;'%C,
]
LL=['for (;;) { u32 n = %s + 1; c += n; if (n1 < n) @1 u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @2 f1 += n; f2 += m; n1 -= n; }'%X,
 'for (;;) { u32 n = %s; c += n + 1; if (n1 <= n) @1 n++; u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @2 f1 += n; f2 += m; n1 -= n; }'%X,
 'for (;;) { u32 n = %s + 1; c += n; if (n1 < n) @1 u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) @2 n1 -= n; f1 += n; f2 += m; }'%X]
EE=[('break;','break;',' return c;'),('return c;','break;',' return c;'),('break;','return c;',' return c;'),('return c;','return c;',''),('goto e;','goto e;',' e: return c;'),('break;','break;',' u32 q = c; return q;'),('break;','break;',' return (u32)(int)c;')]
J=[]
for (fi,f),(li,x),(ei,e),(ri,rr) in itertools.product(enumerate(F3),enumerate(LL),enumerate(EE),enumerate(['static inline u32 lxfrm(','static inline const u32 lxfrm('])):
  J.append(((P0%(D[0],x.replace('@1',e[0]).replace('@2',e[1])+e[2],f)).replace('static inline u32 lxfrm(',rr).replace(inc,OPT['l'](H)),'%x%d%d%d'%(fi,li,ei,ri)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(r[:10]); print([x for x in r if x[0]<9000 and int(x[1].split(":")[1])>335][:34]); print(r[-1]); open(S+"/cz.cpp","w").write(J[r[0][2]][0])
