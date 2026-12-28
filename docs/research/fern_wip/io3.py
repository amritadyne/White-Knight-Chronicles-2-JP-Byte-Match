from io2 import *; import gmk
b=open(S+'/hp/io2.cpp').read(); init('00de0408',b); O=O_(b); 
for k in range(8,42): print('%-26s %s'%(gmk.TG[k],O[k]))
s0=re.search(r'struct Sh : RO \{.*?\n',b).group(0); h0=re.search(r'struct Hf : Sh \{.*?\n',b).group(0); hf=re.search(r'Hf\(\) : Sh\(13\)[^{]*\{[^}]*\}',b).group(0); print(s0,hf)
SH=[s0,'struct Sh : RO { u32 m_8; int m_c; Sh(int t) { m_c = t; m_8 = 0; } virtual ~Sh() {} };\n','struct Sh : RO { u32 m_8; int m_c; Sh(int t) : m_c(t) { m_8 = 0; } virtual ~Sh() {} };\n','struct Sh : RO { u32 m_8; int m_c; Sh(int const& t) : m_8(0), m_c(t) {} virtual ~Sh() {} };\n','struct S0_ : RO { u32 m_8; S0_() : m_8(0) {} virtual ~S0_() {} }; struct Sh : S0_ { int m_c; Sh(int t) : m_c(t) {} virtual ~Sh() {} };\n']
HH=[h0,h0.replace('struct Hf : Sh {','struct Hm : Sh { Hm(int t) : Sh(t) {} virtual ~Hm() {} }; struct Hf : Hm {').replace(': Sh(13)',': Hm(13)')]
HH+=[x.replace('Sh(13)','Sh(ty_())').replace('Hm(13)','Hm(ty_())').replace('virtual void v5()','static int ty_() { return 13; } virtual void v5()') for x in HH]
RO0='RO() : m_ref(1) {}'; RR=[RO0,'RO() { m_ref = 1; }']
CF=re.search(r'Cf::Cf\(const Hf\* o\) \{.*?m_18 = o->m_18;',b).group(0); 
SG=[CF,CF.replace('m_1d = true; ','').replace('m_18 = o->m_18;','m_18 = o->m_18; m_1d = true;'),CF.replace('m_1d = true; ','').replace('{ m_10','{ m_1d = true; m_10'),CF.replace('{ m_10','{ const Hf& O = *o; m_10')]
A0='struct Cf : Hf { Ar<u16> m_60;'
AR='Ar() : d(0), n(0), c(0x80000000) {}'; ARs=[AR,'Ar() { d = 0; n = 0; c = 0x80000000; }','Ar() { c = 0x80000000; d = 0; n = 0; }','Ar() : n(0), c(0x80000000) { d = 0; }']
if __name__=='__main__':
  s=cds('00de0408',b,[('sh',s0,SH[1:]),('hf',h0,HH[1:]),('ro',RO0,RR[1:]),('cf',CF,SG[1:]),('ar',AR,ARs[1:])],secs=80,out='hp/io3'); raw(s,n=0,m=40)
