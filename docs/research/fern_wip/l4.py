import l3; from l3 import *
F.clear()
for li in (1,2):
  for fi in 'abcde':
    F.setdefault('00b0c244',[]).append(('%d%s'%(li,fi),mk('00b0c244',li,fi,'0','C')))
    F['00b0c244'].append(('%d%sr'%(li,fi),mk('00b0c244',li,fi,'0','C').replace('Bf k(s);','const Bf& k = Bf(s);')))
flags(['-O3'])
go('00b0c244',F['00b0c244'],20,2)
