from alt2 import R
import re,os
S=os.environ['S']
Z='m_12 = i.m_0; m_16 = zz(); m_32 = zz(); m_48.in();'
BY='struct BY : BS { virtual void b0(); BY(const In& i, Mg* m) : BS(i, m) {} };'
SB='struct SB : SA { virtual void q0(); SB(const Cd& a, const Cd& b, const In& i, Mg* m) : SA(a, b, i, m) {} };'
SX=SB.replace('SB','SX')+' '+SB.replace('SA','SX'); 
for a in ['00db0590','00db08d4']:
    R(a,[('V4 m_16, m_32;',['hkV m_16, m_32;']),(Z,['m_12 = i.m_0; m_16.zero(); m_32.zero(); m_48.in();']),(BY,[BY.replace('BY','BX')+' '+BY.replace('BS','BX')]),(SB,[SX]),('struct Cd {',['struct hkV { V4 q; void zero() { V4 z = z; z = vec_xor(z, z); q = z; } }; struct Cd {','struct hkV { V4 q; void zero() { q = (V4)vec_xor((V4)q, (V4)q); } }; struct Cd {'])],show=700)
t=open(S+'/keep/hj_00dbd188.cpp').read()
g=re.search(r'struct GL : GA \{.*?virtual void q0\(\);',t).group(0)
R('00dbd188',[(SB,[SX])] if SB in t else [],show=900)
print(re.findall(r'struct SB.*?\{\} [^;]*;',t)[:1], g[:200], re.search(r'\bGL\(const Cd.*?\n',t).group(0)[:500])
