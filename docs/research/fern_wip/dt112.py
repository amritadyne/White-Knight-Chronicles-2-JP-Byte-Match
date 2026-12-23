from dt75 import *
import re
H=os.environ['S']+'/hkok/'
if __name__=='__main__':
  flags(HK)
  T=open(H+'00cac4c0.cpp').read(); sweep('00cab5f0',[('p',T.replace('00cac4c0','00cab5f0'))],1)
  ie=lambda s:s.replace('extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));','extern __thread tlsr tls_00bdd1b0_0;')
  t=open(H+'00c91744.cpp').read().replace('00c91744','00c9194c').replace('ZN1DD1Ev','ZN1DD0Ev')
  r=sweep('00c9194c',[('ie',ie(t))],1); show('00c9194c',r[0][2],10)
  t=open(H+'00e87ed8.cpp').read().replace('00e87ed8','00e87c74').replace('ZN1DD1Ev','ZN1DD0Ev')
  r=sweep('00e87c74',[('ie',ie(t)),('le',t)],1); show('00e87c74',r[0][2],10)
