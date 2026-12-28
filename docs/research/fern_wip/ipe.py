from hv1 import *; import gmk
s=open(S+'/hp/ip8.cpp').read(); init('00f39048',s)
i=s.index('struct T {'); j=s.index('// as'); r0=re.search(r'static inline int rw\(int n\) \{[^}]*\}',s).group(0)
def tt(nm,inner,xt,dt): 
  L=lambda m,t:'for (int i = 0; i < %s.size(); i++) { %s* p = %s[i]; if (p) delete p; }'%(m,t,m)
  return 'struct %s { Ar<Ct*> m_0; Ar<%s*> m_c; void c1() { %s } void c2() { %s } %s void operator delete(void* p) { %s } };\n'%(nm,inner,L('m_0','Ct'),L('m_c',inner),dt,xt)
J=[]
for r in (r0,'static inline int rw(int n) { return n <= 24 ? 2 : 11; }'):
 for xt in ('dls(p, 24, 13);','TT->fr(2, p, 13);'):
  D='{ if (!m_0.lk()) { c1(); c2(); } }'
  a='struct T0; '+'struct T0 { Ar<Ct*> m_0; Ar<T0*> m_c; ~T0() __asm__("fn_00f38c28"); void operator delete(void* p) { %s } };\n'%xt
  a='struct T0 { Ar<Ct*> m_0; Ar<T0*> m_c; void dt() __asm__("fn_00f38c28"); ~T0() { dt(); } void operator delete(void* p) { %s } };\n'%xt
  # T0's own members must not be destroyed again: keep raw
  a='struct T0 { u32 q[6]; void dt() __asm__("fn_00f38c28"); ~T0() { dt(); } void operator delete(void* p) { %s } };\n'%xt
  t1=tt('T1','T0',xt,'~T1() '+D); t=tt('T','T1',xt,'~T();')+'T::~T() '+D+'\n'
  J.append((s[:i].replace(r0,r)+a+t1+t+'// as ._ZN1TD2Ev 00f39048\n',(r[-20:],xt[:3])))
ev(J,out='hp/ipe',top=4); raw(open(S+'/hp/ipe.cpp').read(),n=0,m=30)
