import os; S=os.environ['S']; from kp import *
s=open(S+'/w9.cpp').read(); L=s.rstrip().split('\n'); assert '~Ib' in L[-1]; hd='\n'.join(L[:-1])+'\n'
sg='Ib_00bae268::~Ib_00bae268() throw() '
J=[]
for n,b in enumerate(['static inline void dt(Ib_00bae268* t) @{ if (t->sd == 0 || --OP[t->sd] <= 0) { t->tidy(); delete t->loc; } }\n'+sg+'{ dt(this); }',
'static inline void dt(Ib_00bae268* const t) @{ if (t->sd != 0 && 0 < --OP[t->sd]) return; t->tidy(); delete t->loc; }\n'+sg+'{ dt(this); }',
'static inline void dt(Ib_00bae268* t) @{ if (t->sd == 0 || --OP[t->sd] <= 0) { t->tidy(); delete t->loc; } }\nstatic inline void d2(Ib_00bae268* t) @{ dt(t); }\n'+sg+'{ d2(this); }',
'static inline void dt(void* q) @{ Ib_00bae268* t = (Ib_00bae268*)q; if (t->sd == 0 || --OP[t->sd] <= 0) { t->tidy(); delete t->loc; } }\n'+sg+'{ dt(this); }',
'static inline void dt(Ib_00bae268& t) @{ if (t.sd == 0 || --OP[t.sd] <= 0) { t.tidy(); delete t.loc; } }\n'+sg+'{ dt(*this); }',
sg+'{ if (sd == 0 || --OP[sd] <= 0) { Ib_00bae268& t = *this; t.tidy(); delete loc; } }',
sg+'{ if (sd == 0 || --OP[sd] <= 0) { ((Ib_00bae268*)((char*)&sd - 4))->tidy(); delete loc; } }']):
  J.append((hd+b.replace('@',''),(n,0))); J.append((hd+b.replace('@','throw() '),(n,1)))
J+= [(j[0].replace('virtual ~Ib_00bae268() throw(); int sd;','virtual ~Ib_00bae268() throw(); int sd; ').replace('struct Ib_00bae268 {','struct Iv { int q() { return 0; } };\nstruct Ib_00bae268 : Iv {'),j[1]+(9,)) for j in J]
J+= [(j[0].replace('struct Ib_00bae268 {','struct Iv { virtual ~Iv() {} };\nstruct Ib_00bae268 : Iv {'),j[1][:2]+(8,)) for j in J[:14]]
R=run('00bae268','_ZN11Ib_00bae268D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:20]); open(S+'/w10.cpp','w').write(J[R[0][2]][0])
