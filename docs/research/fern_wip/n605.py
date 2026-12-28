import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n601 import *
UN='union Uo_A { int i; u32 u; };\n'.replace('_A','_'+a)
BB.clear()
UU={'5':'{ Uo_%s o; o.i = getint(@); *st |= o.u; }'%a,'6':'{ Uo_%s o; o.u = getint(@); *st |= o.i; }'%a,'1':ORS['1'],'2':ORS['2']}
ORS.clear(); ORS.update(UU)
for o in '125':
  for o3 in '56':
    for i in '01': BB[o+o3+'1'+i]=bod(o,o3,'1',i)
J=[(mk(p,'1',b).replace('struct Tg_',UN+'struct Tg_',1),p+b) for p in PN for b in BB]
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print(r[:6]); open('build/try/sg_0104e08c.cpp','w').write(J[r[0][2]][0])
