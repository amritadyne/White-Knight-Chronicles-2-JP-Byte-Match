exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
zz=open(__import__('os').environ['S']+'/u2/n3.py').read()
s=zz[zz.index("\nO=[]\nh='struct Sx;"):].replace("go('00a30af4'","O=O[:1]\ngo('00a30af4'").replace("'void',900","'void',4500"); exec(s)
h='struct Cx; struct Q3 { int a, b, c; }; '+U('00a2e4f8','int*, Cx*')+U('00a2e57c','int*, Cx*')+'struct Gw { char z[88]; void (*m_88)(int, int*); }; extern "C" { extern Gw* g_01531664_; } struct Cx { char z[1080]; int m_1080; char y[8]; int m_1092; int m_1096; int m_1100; };\n'
O=[]
for z in ('o->c = 0; o->a = 0; o->b = 0;','o->a = 0; o->b = 0; o->c = 0;'):
 for tt in ('int','u32'):
  hh_=h.replace('(*m_88)(int','(*m_88)('+tt)
  T='if (c->m_1092 == 2) { int t = r; g_01531664_->m_88(c->m_1100, &t); o->c = o->b + t; } else o->c = o->b + c->m_1080;'
  O.append((hh_,'if (!o) return 3; %s if (!c) return 3; u32 r = stub_00a2e4f8(&o->a, c); if (r) return r; u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s return r;'%(z,T)))
  O.append((hh_,'u32 r = 3; if (o) { %s if (c) { r = stub_00a2e4f8(&o->a, c); if (r == 0) { u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s } } } return r;'%(z,T)))
  O.append((hh_,'u32 r = 3; if (!o) return r; %s if (!c) return r; r = stub_00a2e4f8(&o->a, c); if (r) return r; u32 e = stub_00a2e57c(&o->b, c); if (e) { r = e; return r; } %s return r;'%(z,T)))
go('00a3103c','Q3* o, Cx* c','P2Q3P2Cx',O,'u32',900)
s=zz[zz.index("\nO=[]\nh0="):] if 0 else open(__import__('os').environ['S']+'/u2/n2.py').read(); s=s[s.index("\nO=[]\nh0="):s.index("\ngo('00a2ffc4'")].replace("+'struct Nd","+'struct Gv; struct Nd"); exec(s)
O2=[]
for hh_,b in O[:3]:
 for ii in ('int','u32'):
  for v in range(2):
   b2=b.replace('u32 i = 0; i < g','%s i = 0; %si < g'%(ii,'(u32)' if ii=='int' else ''))
   if v: b2=b2.replace('i++)',')').replace('++i)',')').replace('m_36(i)','m_36(i++)')
   O2.append((hh_,b2.replace('(c->','(((Cx*)c)->').replace('= c->','= ((Cx*)c)->').replace('((u32)c','(c')))
   O2.append((hh_.replace('(*m_36)(int)','(*m_36)(u32)') if 0 else hh_,'Cx* d = (Cx*)c; '+b2.replace('c->','d->').replace('((u32)c','(c')))
go('00a2ffc4','u16 id, int on, u32 c','tij',O2,'void',900)
