exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
import itertools
s=open(S+'/keep/hx_00b0d338.cpp').read(); O=[]
for px in ('a = 0; b = 0;','b = 0; a = 0;'):
 for ar in itertools.permutations(('a = 0;','b = 0;','c = 0;')):
  for v2 in ('a = (vector float)(0); b = (vector float)(0);','b = (vector float)(0); a = (vector float)(0);'):
    z=re.sub(r'Ar\(\) \{[^}]*\}','Ar() { %s }'%' '.join(ar),s); z=re.sub(r'V2\(\) \{[^}]*\}','V2() { %s }'%v2,z)
    z=re.sub(r'Px\(\) \{[^}]*\}','Px() { %s }'%px,z)
    O.append(z); O.append(z.replace('Px m_64','Pr m_64')); O.append(z.replace('Pr m_64','Px m_64'))
    O.append(z.replace('V2 m_32;','V1 m_32, m_48;'))
print(T('00b0d338',list(dict.fromkeys(O))))
