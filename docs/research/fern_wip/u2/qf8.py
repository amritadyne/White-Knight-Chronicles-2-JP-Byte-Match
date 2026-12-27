exec(open(__import__('os').environ['S']+'/u2/qf7.py').read().split("H='#inc")[0])
for a in ('00b0d3e8','00b0d338'):
  s=open(S+'/keep/hx_%s.cpp'%a).read(); O=[]
  for b in ('b = 0; a = 0;','a = 0; b = 0;'):
   for ex in ('','Px m_64;'):
    z=s.replace('struct NB','struct Px { u32 a, b; Px() { %s } };\nstruct NB'%b,1).replace('NB : RB { Pr m_8','NB : RB { Px m_8')
    for x in (z,z.replace('Pr m_64','Px m_64')):
     for ar in ('c = 0; a = 0; b = 0;','a = 0; b = 0; c = 0;','b = 0; a = 0; c = 0;','c = 0; b = 0; a = 0;'):
      O.append(re.sub(r'Ar\(\) \{[^}]*\}','Ar() { %s }'%ar,x))
  T(a,list(dict.fromkeys(O)))
