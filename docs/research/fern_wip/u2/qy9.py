import bat,os,itertools
S=os.environ['S']; b=open(S+'/keep/hj_00b5dd18.cpp').read()
L0='for (u32 j = n; j != 0; j--) { bt(m, a->k); a++; }'; assert L0 in b
T=[]
for n in ('u32','int','u16'):
 for lp in ('for (u32 j = 0; j < n; j++, a++) { bt(m, a->k); }','for (int j = 0; j < n; j++, a++) { bt(m, a->k); }','for (u16 j = 0; j < n; j++, a++) { bt(m, a->k); }','for (u32 j = 0; j != n; j++, a++) { bt(m, a->k); }','for (At* e = a + n; a != e; a++) { bt(m, a->k); }','for (u32 j = 0; j < n; j++, a++) { u32 k = a->k; bt(m, k); }','if (n) { u32 j = 0; do { bt(m, a->k); a++; } while (++j < n); }','u32 j = n; while (j--) { bt(m, a->k); a++; }','for (int j = n; j > 0; j--) { bt(m, a->k); a++; }','u32 q = n; if (q) do { bt(m, a->k); a++; } while (--q);','for (u32 j = (u32)(int)n; j != 0; --j, ++a) bt(m, a->k);'):
  T.append((n,lp))
V=[b.replace('u16 n =',n+' n =').replace('u32 n =',n+' n =').replace(L0,lp) for n,lp in T]
r,D=bat.score('00b5dd18',V,fl=['-O2'])
for x,t in sorted(zip(r,T))[:12]: print(x,t)
k=[i for i in range(len(r)) if r[i]>2]; k=min(k,key=lambda i:r[i]); bat.show('00b5dd18',D[k],900)
open(S+'/gm/u2_00b5dd18.cpp','w').write(V[r.index(0)])
for a in ('00b5c6a8','00b5c5f8'):
  import glob
  for p in glob.glob(S+'/keep/*%s*'%a)+glob.glob(S+'/best/%s*'%a): s=open(p).read(); print(p, bat.score(a,[s],fl=['-O2'])[0])
  bat.show(a,bat.score(a,[s],fl=['-O2'])[1][0],500); print(s)
