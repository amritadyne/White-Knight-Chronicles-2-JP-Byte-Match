exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
import itertools
s=open(S+'/keep/hx_00b0d5a0.cpp').read(); print(s[s.index('struct M4'):])
R=['r[0] = (vector float){1, 0, 0, 0};','r[1] = (vector float){0, 1, 0, 0};','r[2] = (vector float){0, 0, 1, 0};','r[3] = (vector float){0, 0, 0, 1};']
O=[]
for p in itertools.permutations(R):
  z=re.sub(r'void i\(\) \{[^}]*\}[^}]*\}[^}]*\}[^}]*\};? ?[^}]*\}','void i() { %s }'%' '.join(p),s,1)
  for pr in ('Px m_16;','Pq m_16;','struct Pt { u32 a, b; } m_16;'):
    y=re.sub(r'P[qx] m_16;',pr,z)
    if 'Pt' in pr:
      O.append(y.replace(' }\n// as',' m_16.a = 0; m_16.b = 0; }\n// as')); O.append(y.replace(' }\n// as',' m_16.b = 0; m_16.a = 0; }\n// as'))
      y=y.replace('Tx::Tx() {','Tx::Tx() { m_16.a = 0; m_16.b = 0;')
    O.append(y)
print(O[0][-900:])
T('00b0d5a0',list(dict.fromkeys(O)),1300)
