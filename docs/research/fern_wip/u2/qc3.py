t=open(__import__('os').environ['S']+'/u2/qc2.py').read().split("go2('00b34024'")[0]
exec(t)
r,D=bat.score('00b33f08',W[48:64],fl=['-O2']); print(r); bat.show('00b33f08',D[10],900)
s=W[58]; V=[];P2=[]
hd='m_16 = o; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n;'; assert hd in s
import itertools
SN=['m_16 = o;','m_0 = n;','m_12 = sz;','m_4 = (u32)mem;','m_8 = (Es*)mem;']
z='in(fn_00b2e4dc(al(m_20, 128), 128), sz, n, m_20, 1);'; assert z in s
for p in itertools.permutations(range(5)):
  for zz in (z,'u32 m = fn_00b2e4dc(al(m_20, 128), 128); in(m, sz, n, m_20, 1);'):
    V.append(s.replace(hd,' '.join(SN[k] for k in p)).replace(z,zz)); P2.append((p,zz))
go2('00b33f08',V,P2)
