import re; from clm import *
s=open(S+'/keep/hj_00b1bdb4.cpp').read()
s=re.sub(r'struct Ar \{.*\n','struct Ar { u32 a, b, c; void i(u32 k) { if (k == 0) a = 0; else if (k == 1) b = 0; else c = 0; } };\n',s).replace('Tx() : m_40(1) {}','Tx() {}').replace('Tx() {}','Tx() { @@ }')
st=['m_%d.i(%d);'%(m,k) for m in (16,28,40) for k in (0,1,2)]
open(S+'/t.cpp','w').write(s.replace('@@',' '.join(st)))
b,z=climb('00b1bdb4',s,st,24,w=900,seed=5)
open(S+('/keep/hw_%s.cpp' if b else '/gm/u2_%s.cpp')%'00b1bdb4','w').write(z)
s=open(S+'/keep/hx_00b0d338.cpp').read()
s=re.sub(r'struct Ar \{.*\n','struct Ar { u32 a, b, c; void i(u32 k) { if (k == 0) a = 0; else if (k == 1) b = 0; else c = 0; } };\n',s)
s=re.sub(r'struct Pr \{.*\n','',s); s=s.replace('Pr m_64','Px m_64')
s=re.sub(r'struct V2 \{.*\n','struct V2 { vector float a; vector float b; void i(u32 k) { if (k) b = (vector float)(0); else a = (vector float)(0); } };\n',s).replace('Px m_64;','Ar2 m_64;').replace('struct NB','struct Ar2 { u32 a, b; void i(u32 k) { if (k == 0) a = 0; else b = 0; } };\nstruct NB',1)
s=re.sub(r'Tx::Tx\(\).*','Tx::Tx() { @@ }',s)
st=['m_16 = -1;','m_32.i(0);','m_32.i(1);','m_64.i(0);','m_64.i(1);','m_72.i(0);','m_72.i(1);','m_72.i(2);']
open(S+'/t2.cpp','w').write(s.replace('@@',' '.join(st)))
b,z=climb('00b0d338',s,st,24,w=900,seed=5)
open(S+('/keep/hw_%s.cpp' if b else '/gm/x2_%s.cpp')%'00b0d338','w').write(z)
