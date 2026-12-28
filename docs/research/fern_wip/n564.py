import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n563 import *
SA='struct Cv_A { void* a; int b; };'
CV2={'0':(SA,CV['1']),'c':('struct Cv_A { void* a; int b; Cv_A() : a(0), b(0) {} };','static inline Cv_A mcv() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }'),
'd':('struct Cv_A { void* a; int b; Cv_A() { a = 0; b = 0; a = (void*)fn_00b95b68(); b = fn_00b97b68(); } };','static inline Cv_A mcv() { return Cv_A(); }'),
'e':('struct Cv_A { void* a; int b; Cv_A() { a = 0; b = 0; a = (void*)fn_00b95b68(); b = fn_00b97b68(); } };','#define mcv() Cv_A()'),
'f':(SA,'static inline Cv_A mcv1() { Cv_A c = {0, 0}; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }\nstatic inline Cv_A mcv() { return mcv1(); }')}
HB={'0':('m_16 = mk(l.gf(), (u16*)0, @V); m_20 = mk(l.gt(), (u16*)0, @V);',''),'1':('m_16 = mkx(l.gf(), (u16*)0, @V); m_20 = mkx(l.gt(), (u16*)0, @V);','static inline u16* mkx(const char* p, u16* z, const Cv_A& c) { return mk(p, z, c); }\n'),'2':('m_16 = mkx(l.gf(), (u16*)0, @V); m_20 = mkx(l.gt(), (u16*)0, @V);','static inline u16* mkx(const char* p, u16* z, Cv_A c) { return mk(p, z, c); }\n')}
CT={'0':'Np_A(u32 r = 0) : B0_A(r) { Li_A l("C"); init(l); }','1':'Np_A(const Li_A& l, u32 r = 0) : B0_A(r) { init(l); }','2':'Np_A(u32 r = 0) : B0_A(r) { init(Li_A("C")); }'}
VT={'0':'virtual ~Np_A() { tidy(); }','1':'virtual ~Np_A();'}
J=[]
for (cn,(sa,c)),(hn,(h,hx)),(ctn,ct),(vn,v),z in itertools.product(CV2.items(),HB.items(),CT.items(),VT.items(),ZZ[:1]+ZZ[2:3]):
  t=T.replace(SA,sa).replace('@CV',c).replace(HB['0'][0],h).replace('static inline u16 mcw(',hx+'static inline u16 mcw(').replace(CT['0'],ct).replace(VT['0'],v)
  if ctn=='1': t=t.replace('new Np_A;','new Np_A(Li_A("C"));')
  J.append((t.replace('@Z',z).replace('@V','mcv()').replace('@S',sy).replace('_A','_'+a).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a)),cn+hn+ctn+vn+z[2]))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/npc.cpp','w').write(J[r[0][2]][0])
  from sh import shape; print(shape(a,sy,J,['-O2'])[:12])
