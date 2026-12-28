import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w41.cpp').read(); x='_00bafa54'; J=[(b,'base')]
I=' igf = &gf; ipf = &pf;'; I8=' igf = a; ipf = d;'; assert I in b and I8 in b
for e in ('igf = 0;','ipf = 0;','ign = 0;','ipn = 0;','igc = 0;','ipc = 0;','sa = 0;','sb = 0;','loc = loc;','z0 = 0;','z0 = z0;','gc = gc;'):
  J.append((b.replace(I,' '+e+I),'I '+e)); J.append((b.replace(I8,' '+e+I8),'8 '+e)); J.append((b.replace('setg(0, 0, 0); }','setg(0, 0, 0); '+e+' }') ,'E '+e)) if e.startswith('z0') or 'gc = gc' in e or 'loc' in e else 0
  J.append((b.replace('sa = g; sb = h; }','sa = g; sb = h; '+e+' }'),'8e '+e)) if e in('loc = loc;','z0 = 0;','z0 = z0;','gc = gc;') else 0
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
