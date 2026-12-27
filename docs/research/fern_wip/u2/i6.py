exec(open(__import__('os').environ['S']+'/u2/i3.py').read().split("go('00a3da6c'")[0])
def FF(t84,t8,ex=''): return ex+'struct Fz { int z[2]; u32 (*m_8)(int*, %s, void*, u32, int*); int zz[2]; u32 (*m_20)(int, %s, void*, void*, void*, int*); int y[15]; u32 (*m_84)(%s); }; extern "C" { extern Fz* g_0153165c_; }\n'%(t8,t8,t84)
inl='struct Sa { u64 v; u64 get() const { return v; } operator u64() const { return v; } };static inline u64 rd(const u64& x) { return x; }\nstatic inline u64 rp(const u64* x) { return *x; }\nstruct Sq { u8 a[8]; };\nunion Su { u64 v; Sq s; };\n'
v=[]
E2=E.replace('u32 r = 3;','u32 n = 3; u32 r = n;').replace('3, &t->m_32','n, &t->m_32')
for ty,m,u in (('volatile u64','Vy','k'),('u64','y','rd(k)'),('u64','y','rp(&k)'),('u64','y','*(Sq*)&k'),('u64','y','((Su*)&k)->v'),('u64','y','*(volatile u64*)&k'),('Sa','2Sa','k.get()'),('Sa','2Sa','k'),('Su','2Su','k.v'),('Su','2Su','k.s')):
  t='Sq' if 'Sq*' in u or u=='k.s' else 'Sa' if ty=='Sa' and u=='k' else 'u64'
  m2='y' if m=='Vy' else m
  o3=[(DV+FF(t,t,inl)+IN+D1,B.replace('(k)','(%s)'%u).replace(', k,',', %s,'%u))]; o2=[(FF(t,t,inl)+W,x.replace(', k,',', %s,'%u)) for x in (E,E2)]
  print(ty,u)
  go('00a3da6c','Dv* d, %s k, void* a, void* b, void* c, int* o'%ty,'P2Dv%sPvS1_S1_Pi'%m2,o3,'u32',160)
  go('00a3e0ac','Tm** h, %s k, void* a, const Ws* w'%ty,'PP2Tm%sPvPK2Ws'%m2,o2,'u32',400 if ty[0]=='v' else 160)
