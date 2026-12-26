import ns1; from ns1 import *
F.clear()
SP=(sc(2).replace('sc2(u64 a0, u64 a1','sp2(T0 a0, T0 a1').replace('register u64 p0','register T0 p0').replace('register u64 p1','register T0 p1').replace('return p0','return (int)p0')
 +sc(3).replace('sc3(u64 a0, u64 a1, u64 a2','sp3(T0 a0, u32 a1, T0 a2').replace('register u64 p0','register T0 p0').replace('register u64 p1','register u32 p1').replace('register u64 p2','register T0 p2').replace('return p0','return (int)p0'))
M='Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.k = 0; ma.f = 0; ma.n[0] = 0; %s(%s, %s, 100); '
Cc='Ca ca; ca.s = 512; ca.k = 0; ca.f = 0; ca.n[0] = 0; %s(%s, %s, %s, 105); '
LAB=[]
for ty in ('void*','u32','pt'):
 for shp in range(5):
  for G_ in (0,1):
   f2,f3=('sp2','sp3'); cast='(u32)' if ty=='u32' else ''
   x=lambda e:cast+e
   h=H2.replace('DEF','__asm__("lbl_01551208")').replace('struct Ma {',SP.replace('T0','void*' if ty!='u32' else 'u32')+'struct Ma {',1)
   if ty=='pt': f2,f3='sc2','sc3'; x=lambda e:'(u64)(u32)'+e
   a=M%(f2,x('&this->mx'),x('&ma'))+Cc%(f3,x('&this->cv'),'mx',x('&ca'))
   cs=['struct Cs { u32 cv, mx; inline Cs(){} inline void in() { %s } };\n'%a,
       'struct Cs { u32 cv, mx; inline Cs() { %s } };\n'%a,
       'struct Mx { u32 mx; inline void in() { %s } };\nstruct Cs { u32 cv; Mx m; inline void in() { m.in(); %s } };\n'%(M%(f2,x('&this->mx'),x('&ma')),Cc%(f3,x('&this->cv'),'m.mx',x('&ca'))),
       'struct Mx { u32 mx; inline void in() { %s } };\nstruct Cv { u32 cv; inline void in(Mx* m) { %s } };\nstruct Cs { Cv c; Mx m; inline void in() { m.in(); c.in(&m); } };\n'%(M%(f2,x('&this->mx'),x('&ma')),Cc%(f3,x('&this->cv'),'m->mx',x('&ca'))),
       'struct Cs { u32 cv, mx; inline void in() { u32* q = &cv; %s } };\n'%(M%(f2,x('(q + 1)'),x('&ma'))+Cc%(f3,x('q'),'mx',x('&ca')))][shp]
   mem={0:'g.c.cv g.c.mx',1:'g.c.cv g.c.mx',2:'g.c.cv g.c.m.mx',3:'g.c.c.cv g.c.m.mx',4:'g.c.cv g.c.mx'}[shp].split()
   if shp==1: h=h.replace('extern "C" {','inline void* operator new(unsigned long, void* p) { return p; }\nextern "C" {',1); call='new (&g.c) Cs; '
   else: call='g.c.in(); '
   if G_: call=call.replace('g.c','gp->c'); call='{ Gg* gp = &g; %s} '%call
   gs='struct Gg { u32 z0; char cc[8];' if shp==1 else 'struct Gg { u32 z0; Cs c;'
   s=h.replace('struct Gg { u32 z0; u32 cv, mx;',cs+gs)
   if shp==1: call=call.replace('g.c)','g.cc)').replace('gp->c)','gp->cc)'); mem=['((Cs*)g.cc)->cv','((Cs*)g.cc)->mx']
   s+='void f(int a0, int a1) { %s }'%SH[0].replace('CT',CT+call+GU[0]).replace('DT',DT.replace('g.mx',mem[1]).replace('g.cv',mem[0]))
   C('00b7a798','ii',s)
if __name__=='__main__': r=par('00b7a798',F['00b7a798'],50); print([(x[0],x[2][-7:-4]) for x in r])
