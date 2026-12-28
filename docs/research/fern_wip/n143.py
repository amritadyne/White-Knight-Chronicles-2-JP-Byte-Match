import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
LE=' __attribute__((tls_model("local-exec")));'
a='00cc2e68'; x=open(S+'/ty/00cc2e68_035.cpp').read().split('\n',1)[1].replace('extern __thread void* tls_a;','extern __thread void* tls_a'+LE); i=x.index('void f_'); J=[]
x2=x
for d in ('if (tls_a) TM->fe(5, tls_a, 28); tls_a = 0;','void* q = tls_a; if (q) { TM->fe(5, q, 28); } tls_a = 0;','rl(tls_a);','rl2();'):
  for c in ('if (s->m_0 && s->m_64) TM->fs(s->m_0);','if (s->m_0) { if (s->m_64) TM->fs(s->m_0); }'):
   for both in (0,1):
    y=x[:i]+'void f_%s(S* s) { %s %s }\n'%(a,c,d)
    if both: y=y.replace('extern __thread Tk* tls_00bdd1b0_0;','extern __thread Tk* tls_00bdd1b0_0'+LE)
    J.append((y,(c,d,both)))
sy='_Z10f_%sP1S'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c8e940'; sy='_Z10f_%sP2Rf'%a; x=open(S+'/x9_%s.cpp'%a).read(); J=[(x,0)]; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
