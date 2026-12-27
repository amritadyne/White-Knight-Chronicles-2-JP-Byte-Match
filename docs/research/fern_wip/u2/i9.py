exec(open(__import__('os').environ['S']+'/u2/i8.py').read().split("for sd in (")[0])
Es=[E,E3]
Z=['*h = 0;','__builtin_memset(h, 0, 4);']
O=[]
for ty,m,ks in (('Sq','2Sq',('*(u64*)&k','((Su&)k).v','*(double*)&k')),('Su','2Su',('k.v',)),('Sq','2Sq',())):
 for u in ks:
  t='double' if 'double' in u else 'u64'
  O=[(FF(t,t,inl)+W,x.replace(', k,',', %s,'%u).replace('*h = 0;',z)) for x in Es for z in Z]
  print(u); go('00a3e0ac','Tm** h, %s k, void* a, const Ws* w'%ty,'PP2Tm%sPvPK2Ws'%m,O,'u32',500)
  for t1,k1 in (('u64',u),(ty,'k')):
   if t!='u64': continue
   go('00a3da6c','Dv* d, %s k, void* a, void* b, void* c, int* o'%ty,'P2Dv%sPvS1_S1_Pi'%m,[(DV+FF(t1,'u64',inl)+IN+D1,B.replace('(k)','(%s)'%k1).replace(', k,',', %s,'%u))],'u32',700)
