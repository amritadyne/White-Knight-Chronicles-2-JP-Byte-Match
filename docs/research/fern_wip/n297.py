import os; S=os.environ['S']; from kp import *
t=open(S+'/w7.cpp').read().replace('_00bb3d74','_X'); L=t.split('\n'); i=[k for k,l in enumerate(L) if l.startswith('struct Os_X')][0]
I=['Is_X* is() { return (Is_X*)((char*)this + *(int*)(vt - 12)); } Ib_X* ib() { return (Ib_X*)((char*)this + *(int*)(vt - 12)); }',
'Is_X* is() { return (Is_X*)(vt.o()[-3] + (char*)this); } Ib_X* ib() { return (Ib_X*)(vt.o()[-3] + (char*)this); }',
'Is_X* is() { return (Is_X*)((char*)(Is_X*)this + *(int*)(vt - 12)); } Ib_X* ib() { return (Ib_X*)((char*)(Ib_X*)this + *(int*)(vt - 12)); }',
'Is_X* is() { Is_X* q = (Is_X*)this; int o = *(int*)(vt - 12); return (Is_X*)((char*)q + o); } Ib_X* ib() { Ib_X* q = (Ib_X*)this; int o = *(int*)(vt - 12); return (Ib_X*)((char*)q + o); }',
'Is_X* is() { return (Is_X*)(*(int*)(vt - 12) + (char*)(Is_X*)this); } Ib_X* ib() { return (Ib_X*)(*(int*)(vt - 12) + (char*)(Ib_X*)this); }']
F=['if (!ib()->fail() && is()->rdbuf()->pubsync() == -1) is()->setstate(4); return *this;','if (!is()->fail() && is()->rdbuf()->pubsync() == -1) is()->setstate(4); return *this;','Is_X* s = is(); if (!s->fail() && s->rdbuf()->pubsync() == -1) is()->setstate(4); return *this;','if (!ib()->fail()) { Is_X* s = is(); if (s->rdbuf()->pubsync() == -1) is()->setstate(4); } return *this;']
TY=['char* vt;','const char* vt;','unsigned char* vt;']
J=[]
for a in range(len(I)):
 for f in range(len(F)):
  for y in range(2):
   M=L[:]; ty=TY[y]
   if '.o()' in I[a]: ty=['struct V { int* p; int* o() const { return p; } } vt;','struct V { const int* p; const int* o() const { return p; } } vt;'][y]
   M[i]='struct Os_X { %s int m[13]; %s Os_X& flush() { %s } };'%(ty,I[a],F[f])
   J.append(('\n'.join(M).replace('_X','_00bb3d74'),(a,f,y)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:50]); open(S+'/w8.cpp','w').write(J[R[0][2]][0])
