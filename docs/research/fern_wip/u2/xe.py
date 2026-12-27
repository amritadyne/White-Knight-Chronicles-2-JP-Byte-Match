exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import bat
s=open(S+'/keep/hj_00a90388.cpp').read(); H=s[s.index('\n')+1:s.index('typedef unsigned')]; B=s[s.index('void f('):]
A=[('m40a', 'int m_40[10]; short* m_80; int m_84; char q[192];', '.m_40[44 + g_01537780_.m_292]++'), ('ptr', 'int m_40[10]; short* m_80; int m_84; char q[192];', '.m_40[44]; (&g_01537780_.m_40[44])[g_01537780_.m_292]++'), ('ptr2', 'int m_40[10]; short* m_80; int m_84; char q[192];', '.m_84; ++*(g_01537780_.m_40 + 44 + g_01537780_.m_292)'), ('ptr3', 'int m_40[10]; short* m_80; int m_84; char q[192];', '.m_84; ++*(g_01537780_.m_40 + g_01537780_.m_292 + 44)'), ('2d4', 'union { int m_40[60]; int d[15][4]; struct { char w[40]; short* m_80; int m_84; }; };', '.d[11][g_01537780_.m_292]++'), ('2d44', 'union { int m_40[60]; int d[2][44]; struct { char w[40]; short* m_80; int m_84; }; }; char q[-112+0*0+112];', '.d[1][g_01537780_.m_292]++'), ('2d11', 'union { int m_40[60]; int d[5][11]; struct { char w[40]; short* m_80; int m_84; }; };', '.d[4][g_01537780_.m_292]++'), ('2d22', 'union { int m_40[60]; int d[2][22]; struct { char w[40]; short* m_80; int m_84; }; };', '.d[2][g_01537780_.m_292]++')]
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

if sc[i]==0: open(S+'/gm/u2_00a90388.cpp','w').write(v[i])
t=open(S+'/u2/x9.py').read(); i=t.index("JQ='typedef"); j=t.index("F=LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/sgxps3ps3.c',1922"); k=t.index("V8=open"); exec(t[k:t.index("JQ='")]); T=t[i:j].replace('m_20228; };','m_20228; } __attribute__((aligned(128)));'); exec(T)
T=T.replace('u64 fl[2122];','union { u64 fl[2122]; int fi[4244]; };'); 
exec(T)
