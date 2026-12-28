import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n650; from n650 import *
AA='_0103fdec'
MK0="static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }".replace('_A',AA)
MKX={'0':MK0,'1':MK0.replace('void* const& cv','void* cv'),'2':MK0.replace('u16 w = 0; Mb s;','u16 w; Mb s; w = 0;'),'3':MK0.replace('return w;','u16 r = w; return r;'),'4':MK0.replace('u16 mk','int mk'),'5':MK0.replace('u16 mk','u32 mk'),'6':MK0.replace('u16 mk','E mk').replace('return w;','return (E)(u32)w;')}
LP.clear(); LP.update({'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'i':"for (n = 0; ge(p[n], Z) && ge(Q, p[n]); ++n) ;",'j':"for (n = 0; Z <= p[n]; ++n) if (Q < p[n]) break;",'k':"for (n = 0; (int)Z <= (int)p[n] && (int)p[n] <= Q; ++n) ;",'l':"n = 0; while (Z <= p[n] && p[n] <= Q) ++n;",'m':"for (n = 0; (u32)p[n] >= (u32)Z && p[n] <= Q; ++n) ;",'n':"for (n = 0; ; ++n) { E c = p[n]; if (c < Z || Q < c) break; }",'o':"for (n = 0; ; ++n) { E c = p[n]; if (Z > c || Q < c) break; }",'p':"for (n = 0; ; ++n) { if (Z > p[n] || Q < p[n]) break; }"})
for k in '25': PTT.pop(k)
J=[]
for zz in ('E','const E','int','u32','const int','const E&'):
 for t,n,sy in gen(HB,zz):
  if n[-1]=='1': continue
  for m,mm in MKX.items(): J.append((t.replace(MK0,'static inline bool ge(const E& a, const E& b) { return b <= a; }\n'+mm),zz[-4:]+n[1:]+m))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:14]); 
  b=[(d,n) for d,n,i in r if any(x.startswith('cmplw cr7,r10,r0') or x.startswith('cmplw cr7,r11,r0') for x in [])]
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
