from hv1 import *; import gmk
s=open(S+'/hp/ipe.cpp').read(); init('00f39048',s)
a='struct T0 { u32 q[6]; void dt() __asm__("fn_00f38c28"); ~T0() { dt(); }'; assert a in s
J=[(s.replace(a,'extern "C" __attribute__((noinline)) void stub_00f38c28(void* p) { *(volatile int*)p = 0; }\nstruct T0 { u32 q[6]; ~T0() { stub_00f38c28(this); }'),'stub')]
# non-inline ~T: automatic inlining
t=open(S+'/hp/ip8.cpp').read(); r0=re.search(r'static inline int rw\(int n\) \{[^}]*\}',t).group(0); U0='struct U : T { ~U(); }; U::~U() {} void mk_(void* p) { ((T*)p)->~T(); }'
D='~T() { if (!m_0.lk()) { c1(); c2(); } }'; assert D in t and U0 in t
for r in (r0,'static inline int rw(int n) { return n <= 24 ? 2 : 11; }'):
  J.append((t.replace(r0,r).replace(D,'~T();').replace(U0,'T::'+D),('auto',r[-9:])))
ev(J,out='hp/ipf',top=4)
