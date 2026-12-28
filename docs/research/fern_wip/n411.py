import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
nb=open(S+'/w41.cpp').read(); wb=open(S+'/w42.cpp').read()
I=' sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }'; I8=' igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }'
S1={'mid':I,'end':' setp(0, 0); setg(0, 0, 0); sa = &z1; sb = &z3; }','endr':' setp(0, 0); setg(0, 0, 0); sb = &z3; sa = &z1; }'}
S2={'end':I8,'beg':' sa = g; sb = h; igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; }','out':' igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; } void init2(u64* g, u64* h) { sa = g; sb = h; }'}
for lab,b,x,A in (('n',nb,'_00bafa54',(('00baf4d4','_ZN10W_00bafa54C2Ev'),('00baffd4','_Z41__static_initialization_and_destruction_0ii'))),('w',wb,'_00bb41b4',(('00bb46bc','_ZN10W_00bb41b4C2Ev'),('00bb4bc4','_Z41__static_initialization_and_destruction_0ii')))):
  assert I in b; J=[]
  for k in S1:
    for j in S2:
      if lab=='w' and j!='end': continue
      t=b.replace(I,S1[k]).replace(I8,S2[j])
      if j=='out': t=t.replace(', &f->a, &f->b); }','); this->init2(&f->a, &f->b); }').replace(', u64* g, u64* h) { igf',') { igf')
      J.append((t,(k,j)))
  if lab=='n':
    for k in S1:
      t=b.replace(I,S1[k]).replace(I8,S2['out']).replace(', &f->a, &f->b); }','); this->sa = &f->a; this->sb = &f->b; }').replace(', u64* g, u64* h) { igf',') { igf'); J.append((t,(k,'dir')))
  for ad,sy in A:
    R=run(ad,sy,J,['-O2']); print(lab,ad,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
