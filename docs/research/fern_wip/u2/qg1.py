exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
s=open(S+'/keep/hx_00b0d338.cpp').read(); O=[]
for px in ('a = 0; b = 0;','b = 0; a = 0;'):
 for ar in ('a = 0; b = 0; c = 0;','c = 0; a = 0; b = 0;','c = 0; b = 0; a = 0;'):
  for mid in (0,1,2,3):
    z=re.sub(r'Ar\(\) \{[^}]*\}','Ar() { %s }'%ar,s); 
    if mid==1: z=z.replace('Ar m_72;','Px m_72; u32 m_80;').replace(': m_16(-1) {}',': m_16(-1), m_80(0) {}')
    if mid==2: z=z.replace('Ar m_72;','u32 m_72, m_76, m_80;').replace(': m_16(-1) {}',': m_16(-1) { m_80 = 0; m_72 = 0; m_76 = 0; }')
    if mid==3: z=z.replace('Px m_64; Ar m_72;','struct Cc { Px a; Ar b; Cc() { } } m_64;')
    O.append(z.replace('Px m_64','Pq m_64').replace('struct Px','struct Pq { u32 a, b; Pq() { %s } };\nstruct Px'%px))
    if mid==1: O.append(O[-1].replace('Px m_72;','Pq m_72;'))
    O.append(O[-1].replace('Tx() : m_16(-1)','Tx()').replace('{}\n// as','{ m_16 = -1; }\n// as'))
T('00b0d338',list(dict.fromkeys(O)))
