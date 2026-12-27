import bat,os,itertools,subprocess,re
S=os.environ['S']
g=open(S+'/gm/u2_00b34024.cpp').read(); h=g[:g.index('inline Bq::Bq(u32 mem')]
O=[]
B0='m_16 = o; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n; m_12 = sz;'
assert B0 in h
st=['m_16 = o;','m_4 = (u32)mem;','m_8 = (Es*)mem;','m_0 = n;','m_12 = sz;']
for nt in ('int','u32'):
 for p in itertools.permutations(st):
  if p.index('m_4 = (u32)mem;')>p.index('m_8 = (Es*)mem;'): continue
  hh=h.replace(B0,' '.join(p)).replace('u32 sz, int n, u32 tot, bool o','u32 sz, %s n, u32 tot, bool o'%nt)
  O.append(hh+'inline Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(mem, sz, n, tot, 0); }\nvoid f(Bq* b, u32 mem, u32 sz, u32 n, u32 tot) { b->in(mem, sz, n, tot, 0); }\n// as ._Z1fP2Bqjjjj 00b33d60\n')
  O.append(hh+'Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(mem, sz, n, tot, 0); }\n// as ._ZN2BqC1Ejjjj 00b33d60\n')
r,D=bat.score('00b33d60',O,fl=['-O2']); print(sorted(r)[:8])
for x in sorted(range(len(r)),key=lambda k:r[k])[:10]:
  p='build/try/qx_b33d60.cpp'; open(p,'w').write(O[x]); o=subprocess.run(['python3','tools/try.py',p],capture_output=True,text=True).stdout; print(r[x],o.strip()[:100])
  if '100' in o or 'MATCH' in o: open(S+'/gm/u2_00b33d60.cpp','w').write(O[x]); break
