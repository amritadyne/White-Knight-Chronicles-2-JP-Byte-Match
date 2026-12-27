from alt2 import R
import re,os
S=os.environ['S']
for a in ['00db0590','00db08d4']:
    R(a,[('{ return (V4)vec_splat_u32(0); }',['{ const V4 z = {0,0,0,0}; return z; }']),('m_16 = zz(); m_32 = zz();',['const V4 z = {0,0,0,0}; m_16 = z; m_32 = z;'])],show=700)
SB='struct SB : SA { virtual void q0(); SB(const Cd& a, const Cd& b, const In& i, Mg* m) : SA(a, b, i, m) {} };'
SX=SB.replace('SB','SX')+' '+SB.replace('SA','SX')
t=open(S+'/keep/hj_00dbd188.cpp').read(); p=S+'/keep/hj_00dbd188.cpp'
if 'struct SX' not in t: t=t.replace(SB,SX)
t=t.replace('struct Ca { u32 z[14];','struct Ca { u32 z[3]; float a; u32 z1[4]; float b; u32 z2[5];')
a='GL(const Cd& a, const Cd& b, const In& i, Mg* m, Ty t) : GA(a, b, m) { m_116 = i.m_0; m_120 = true; m_121 = t; { Tf r(*a.m_8, *b.m_8); m_12.in(a.m_0, b.m_0, r); } m_12.z[3] = 0xbf800000; m_12.z[8] = 0xbf800000; }'
assert a in t
b='void ini(const Cd& a, const Cd& b, const Sh* s, const Sh* q) { Tf r(*a.m_8, *b.m_8); m_12.in(s, q, r); } '
T=[]
for ff in ['m_12.a = -1.0f; m_12.b = -1.0f;','m_12.b = -1.0f; m_12.a = -1.0f;','m_12.a = m_12.b = -1.0f;','m_12.b = m_12.a = -1.0f;']:
  for ty in ['Ty t','int t','u32 t']:
    for tt in ['m_121 = t;','m_121 = (u8)t;']:
      T.append(b+a.replace('{ Tf r(*a.m_8, *b.m_8); m_12.in(a.m_0, b.m_0, r); }','ini(a, b, a.m_0, b.m_0);').replace('m_12.z[3] = 0xbf800000; m_12.z[8] = 0xbf800000;',ff).replace('Ty t',ty).replace('m_121 = t;',tt))
G2=lambda x: x+' }; struct GM : GL { virtual void q0(); GM(const Cd& a, const Cd& b, const In& i, Mg* m, Ty t) : GL(a, b, i, m, t) {}'
T+=[G2(x) for x in T]
W=[t.replace(a,x) for x in T]; W=[w.replace('new GL(','new GM(') if 'struct GM' in w else w for w in W]
import bat
r,D=bat.score('00dbd188',W); print(r); k=min(range(len(W)),key=lambda i:r[i]); open(p,'w').write(W[k]); bat.show('00dbd188',D[k],1200); print(T[k][-300:])
