from alt2 import R
import itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00f6c15c').read(); i=s.index('{ m_16 = *(const'); j=s.index('\n',i)
A=['m_144 = 0;','m_148 = 0;','m_160 = c.m_48;']; L=[]
for x in itertools.permutations(['m_176 = 0;','m_180.m_bool = false;']):
  for pos in range(4):
    for p2 in range(pos,4):
      for z in ('m_192.z(); m_208.z(); m_224.z();',):
        a=A[:]; a.insert(p2,x[1]); a.insert(pos,x[0]); L.append('{ m_16 = *(const Bl*)&c; '+' '.join(a)+' '+z+' }')
R('00f6c15c',[(s[i:j],L),('hkBool m_180;',['hkBool m_180; ']),('virtual void r0(); };',['virtual void r0(); }; ']) ],show=500)
s=open(K%'00f47328').read(); i=s.index('{ m_32 = 0; m_128'); j=s.index('\n',i)
B={'z16':'m_16.zero();','136':'m_136 = k1;','112':'m_112 = k2;','384':'m_384.zero();','124':'m_124 = k0;','128':'m_128 = 0;','132':'m_132 = k3;','400':'m_400 = 0;','96':'m_96 = 0;','100':'m_100 = 0;','104':'m_104 = k0;','108':'m_108 = 0;','116':'m_116 = k0;','120':'m_120 = k0;'}
def mk(o,pre='m_32 = 0; m_48.zero(); '): return '{ '+pre+' '.join(B[k] for k in o)+' }'
T='z16 136 112 384 124 128 132 400 96 100 104 108 116 120'.split()
L=[mk(T)]
import random; random.seed(3)
for pre in ('m_32 = 0; m_48.zero(); ','m_48.zero(); m_32 = 0; '):
  for o in ('z16 96 100 104 108 112 116 120 124 128 132 136 384 400','96 100 104 108 112 116 120 124 128 132 136 z16 384 400','z16 384 96 100 104 108 112 116 120 124 128 132 136 400','z16 96 100 104 108 116 120 112 124 128 132 136 384 400','96 100 104 108 116 120 124 128 112 132 136 400 384 z16','112 136 124 128 132 z16 384 400 96 100 104 108 116 120','136 112 124 128 132 z16 384 400 96 100 104 108 116 120'): L.append(mk(o.split(),pre))
R('00f47328',[(s[i:j],L)],show=700)
