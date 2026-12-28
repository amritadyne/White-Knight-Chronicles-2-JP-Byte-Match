import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
nb=open(S+'/w41.cpp').read(); wb=open(S+'/w42.cpp').read()
for lab,b,x,A in (('n',nb,'_00bafa54',('00baf4d4','_ZN10W_00bafa54C2Ev')),('w',wb,'_00bb41b4',('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  J=[(b,'base')]; B='Lc@) { init(); }'.replace('@',x); F='{ ini(f, 0); }'
  for e in ('igf = &gf;','ipf = &pf;','gf = 0;','sa = &z1;','sa = 0;','z0 = 0;','z1 = 0;','z1 = 0; z3 = 0;','igf = 0;','gc = 0;','*sa = 0; *sb = 0;','z0 = 0; z1 = 0; z3 = 0;'):
    J.append((b.replace(B,B.replace('init(); }','init(); %s }'%e)),'S '+e)); J.append((b.replace(B,B.replace('init(); }','%s init(); }'%e)),'Q '+e))
  for e in ('fi = 0;','cvt = 0;','fi = 0; cvt = 0;','cl = false;','wr = false;','mc = 0;','st.w = 0;'): J.append((b.replace(F,'{ %s ini(f, 0); }'%e),'F '+e))
  R=run(*A,J,['-O2']); print(lab,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
