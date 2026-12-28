from hv1 import *; from cds import *; from lcp import pad
b=open(S+'/hp/iie.cpp').read(); b=re.sub(r'extern "C" void stub_lcp.*?\n','',b)
w=re.search(r'W::~W\(\) \{.*?\n',b).group(0); b=b.replace(w,'').replace('// as ._ZN1WD1Ev 00d191a0\n','')
AI='__attribute__((always_inline)) '
b=b.replace(' ~W(); };',' %s~W() { %s } };'%(AI,'lp_(m_0);'),1)
i=b.index('struct W {'); ws=b[i:b.index('\n',i)+1]; b=b.replace(ws,'')
lp='static inline %svoid lp_(Ar<El>& a) { for (int i = 0; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); } }\n'%AI
b+=lp+ws+'struct Sm { u32 p[4]; ~Sm() __asm__("fn_01056ae4"); }; struct S3 { u32 p[3]; ~S3() __asm__("fn_01056ae4"); };\nstruct RB { virtual ~RB() __asm__("fn_00ceedb0"); u32 p[7]; };\nstruct R : RB { W m_32; Sm m_44; S3 m_60; virtual ~R(); };\nR::~R() { }\n// as ._ZN1RD1Ev 00d1c410\n'
if __name__=='__main__':
  init('00d1c410',b); ev([(pad(b,k),k) for k in range(0,42)],out='hp/in1',top=5); s=open(S+'/hp/in1.cpp').read(); show(s,w=150); raw(s,n=0,m=40)
