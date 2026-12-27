exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import bat
s=open(S+'/keep/hj_00a90388.cpp').read(); H=s[s.index('\n')+1:s.index('typedef unsigned')]; B=s[s.index('void f('):]
A=[('m216','int m_40[10]; short* m_80; int m_84; char q[128]; int m_216[16];','.m_216[g_01537780_.m_292]++'),
('m40','int m_40[10]; short* m_80; int m_84; char q[192];','.m_40[g_01537780_.m_292 + 44]++'),
('two','int m_40[10]; short* m_80; int m_84; char q[88]; struct { char z[40]; int v[16]; } m_176; ','.m_176.v[g_01537780_.m_292]++')]
v=[];N=[]
for n,f,e in A:
 for hd in ('char z[40];','union { char z[40]; long long l; };','union { char z[40]; vector float l; };'):
  if 'vector' in hd: hd='union { char z[40]; long long l __attribute__((aligned(16))); };'
  for al in ('',' __attribute__((aligned(128)))'):
   for de in ('extern ',''):
    ff=f+('' if n!='two' else ''); 
    tail=' int m_280, m_284, m_288, m_292; char zz[4000]; }'
    hh=hd if 'aligned(16)' not in hd else 'long long l __attribute__((aligned(16))); char z[32];'
    v.append('#include "wkc2.h"\n'+H+'struct Aq2 { '+hh+' '+ff+tail+al+'; '+de+'Aq2 g_01537780_;\n'+B.replace('.m_216[g_01537780_.m_292]++',e)); N.append((n,hd[:30],al[:6],de))
sc,D=bat.score('00a90388',v)
for x in sorted(zip(sc,range(len(sc))))[:12]: print(x[0],N[x[1]])
i=sc.index(min(sc)); print(v[i][:700]); bat.show('00a90388',D[i],300)
