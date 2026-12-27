exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import bat
s=open(S+'/keep/hj_00a90388.cpp').read(); H=s[s.index('\n')+1:s.index('typedef unsigned')]; B=s[s.index('void f('):]
A=[]
for es in (44,88,176):
  A.append(('u%d'%es,'union { struct { char z0[80]; short* m_80; int m_84; }; struct E9 { %s char z[40]; int m_40[%d]; } a[%d]; char zz2[280]; };'%('union { char zq[%d]; };'%0 if 0 else '',(es-40)//4,264//es+1),'.a[%d].m_40[g_01537780_.m_292]++'%(176//es)))
  A.append(('s%d'%es,'char z0[80]; short* m_80; int m_84; char z1[88]; struct E9 { char z[40]; int m_40[%d]; } a[1]; char zz2[%d];'%((es-40)//4,104-es),'.a[0].m_40[g_01537780_.m_292]++') if es<=88 else A[-1])
v=[];N=[]
for n,f,e in A:
 for hd in ('char z[40];','union { char z[40]; long long l; };','union { char z[40]; vector float l; };'):
  if 'vector' in hd: hd='union { char z[40]; long long l __attribute__((aligned(16))); };'
  for al in ('',' __attribute__((aligned(128)))'):
   for de in ('extern ',''):
    ff=f+('' if n!='two' else ''); 
    tail=' int m_280, m_284, m_288, m_292; char zz[4000]; }'
    hh='' if 'aligned(16)' not in hd else 'long long l __attribute__((aligned(16))); char z[32];'
    v.append('#include "wkc2.h"\n'+H+'struct Aq2 { '+hh+' '+ff+tail+al+'; '+de+'Aq2 g_01537780_;\n'+B.replace('.m_216[g_01537780_.m_292]++',e)); N.append((n,hd[:30],al[:6],de))
sc,D=bat.score('00a90388',v)
for x in sorted(zip(sc,range(len(sc))))[:12]: print(x[0],N[x[1]])
i=sc.index(min(sc)); print(v[i][:700]); bat.show('00a90388',D[i],300)

if sc[i]==0: open(S+'/gm/u2_00a90388.cpp','w').write(v[i])
t=open(S+'/u2/xa.py').read(); i=t.index("JQ='typedef"); j=t.index("O=[]\nH='struct"); T=t[i:j]
T=T[:T.index("F=LL(")]
for a,b,w in (('Jb jobs[133];','Jb jobs[5][26]; Jb rest[3];','[1][q->m_17024'),('Jb jobs[133];','struct { Jb v[5]; } jobs[26]; Jb rest[3];','[1].v[q->m_17024')):
  T2=T.replace(a,b).replace('jobs[q->m_17024 + 5]','jobs'+w+']').replace('jobs[q->m_17024 + 4]','jobs'+w+' - 1]').replace('jobs[n + 4]','jobs'+w.replace('q->m_17024','n')+' - 1]')
  T2=T2.replace('jobs[5][26]; Jb rest[3];','jobs[26][5]; Jb rest[3];')
  exec(T2)
