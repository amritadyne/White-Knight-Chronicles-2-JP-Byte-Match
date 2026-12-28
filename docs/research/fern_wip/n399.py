import sys,random,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24b.cpp').read(); wb=open(S+'/w27.cpp').read()
PF=n381.PF; X={}
for lab,b,x,ad,sy in (('nar',nb,'_00bafa54','00baf4d4','_ZN10W_00bafa54C2Ev'),('wide',wb,'_00bb41b4','00bb46bc','_ZN10W_00bb41b4C2Ev')):
  J=[]
  B='Lc@) { init(); }'.replace('@',x); pf=PF.replace('_X',x)
  C={'none':'init();','pg':'init(); setp(0, 0); setg(0, 0, 0);','p':'init(); setp(0, 0);','ip':'init(); ipf = &pf; ipn = &pn; ipc = &pc;','2':'init(); init();','ig':'init(); igf = &gf; ign = &gn; igc = &gc;'}
  body=pf[pf.index('{'):] 
  D={'if':'if (f != 0) '+body,'ifs':'if (f != 0 && sizeof(E) == 1) '+body,'sif':'if (sizeof(E) == 1 && f != 0) '+body,'sif2':'if (sizeof(E) == 1) if (f != 0) '+body,'ife':'if (f != 0) { if (sizeof(E) == 1) '+body+' }','no':''}
  def cast(s): return s.replace('&f->buf','(E**)&f->buf').replace('&f->next','(E**)&f->next').replace('&f->rend','(E**)&f->rend').replace('&f->wend','(E**)&f->wend')
  anchor=pf if pf in b else ' fi = f; st = sti'
  for c in C:
    for d in D:
      if lab=='wide' and d=='if' or lab=='nar' and d=='no': continue
      t=b.replace(B,B.replace('init();',C[c])); assert anchor in t
      t=t.replace(anchor,cast(D[d]) if anchor==pf else ' '+cast(D[d])+anchor); J.append((t,(c,d)))
  R=run(ad,sy,J,['-O2']); print(lab,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R]); open(S+'/w32%s.cpp'%lab[0],'w').write(J[R[0][2]][0])
