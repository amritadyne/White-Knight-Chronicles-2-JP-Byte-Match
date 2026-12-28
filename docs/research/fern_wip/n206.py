import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00bb1704'; h=open(S+'/inc/wkc2_gstring.h').read(); J=[]
for u,v in (('fn_00bc2f00','fn_00b93984'),('fn_00bc2ee0','fn_00b90ec8'),('fn_00bd78d8','fn_00bce330'),('fn_01056574','fn_00bada68'),('fn_01056614','fn_00bb34e4'),('fn_00bc3620','fn_00bb3384')): h=h.replace(u,v)
h='#define GS_AI inline __attribute__((always_inline))\n'+h
h=h.replace('sz strlen(const char*) __asm__("fn_00b93984");','sz fn_00b93984(const char*);').replace('strlen(s)','fn_00b93984(s)')
A=lambda s:s.replace('_X','_'+a)
B='\nstruct B0_X { virtual ~B0_X(); }; struct Fc_X { virtual ~Fc_X() %s u32 m_r; Fc_X(u32 r = 0) : m_r(r) {} };\nstruct Li_X : Fc_X { void** m_v; u32 m_n; u32 m_c; BT m_x; Ss m_nm; Li_X(BT x); virtual ~Li_X(); };\n'
for d in ('{}',';'):
 for bt in ('bool','u8'):
  for c in ('Li_X::Li_X(BT x) : Fc_X(1), m_v(0), m_n(0), m_c(0), m_x(x), m_nm("*") {}','Li_X::Li_X(BT x) : Fc_X(1), m_v(0), m_n(0), m_c(0), m_x(x) { m_nm = "*"; }'):
    J.append((A(h+B%d+c+'\n').replace('BT',bt),(d,bt,c[-20:])))
for O in (['-O2'],):
 for t in ('b','h'):
  sy='_ZN11Li_%sC1E%s'%(a,t); JJ=[j for j in J if j[1][1]==('bool' if t=='b' else 'u8')]
  R=run(a,sy,JJ,O); keep(a,sy,'u2',R,JJ)
T0=J[0][0]; K=[]
E='struct E0_X { E0_X() {} ~E0_X() {} };'
for nm,f in (('fbase+dtor body',lambda s:s.replace(': m_r(r) {}','{ m_r = r; }')),
 ('assign after',lambda s:s.replace('m_v(0), m_n(0), m_c(0)','m_n(0), m_c(0)').replace('m_nm("*") {}','m_nm("*") { m_v = 0; }')),
 ('strlen builtin decl',lambda s:s),
 ('B0 base',lambda s:s.replace('struct Fc_00bb1704 {','struct Fc_00bb1704 : B0_00bb1704 {')),
 ('string base2',lambda s:s.replace('Ss m_nm;','struct Yn : Ss { Yn(const char* q) : Ss(q) {} } m_nm;')),
 ('memcpy fn',lambda s:s.replace('(char*)memcpy(d, s, n)','fn_00b90ec8(d, s, n)').replace('extern "C" { sz','extern "C" { char* fn_00b90ec8(char*, const char*, sz); sz')),
 ('strlen nothrow',lambda s:s.replace('sz fn_00b93984(const char*);','sz fn_00b93984(const char*) throw();')),
 ('xstring',lambda s:s)):
  for O in (['-O2'],['-O2','-fno-strict-aliasing'],['-O3']): K.append((f(T0),(nm,O),O))
import swd
for y,l,O in K:
  R=run(a,'_ZN11Li_%sC1Eb'%a,[(y,l)],O); print(l,R)
y=[k[0] for k in K if k[1][0]=='strlen nothrow'][0]
open(S+'/gm/u2_00bb1704.cpp','w').write(y.rstrip()+'\n// as ._ZN11Li_00bb1704C1Eb 00bb1704\n')
