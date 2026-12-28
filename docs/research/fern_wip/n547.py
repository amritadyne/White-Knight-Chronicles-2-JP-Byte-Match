import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from hv import *
S='/tmp/claude-0/s/551377546439/scratchpad'
def exp(t):
  p=re.split(r'(@\{.*?@\})',t,flags=re.S); alts=[x[2:-2].split('@|') if x.startswith('@{') else [x] for x in p]
  for c in itertools.product(*[range(len(a)) for a in alts]): yield ''.join(a[i] for a,i in zip(alts,c)),''.join(str(i) for a,i in zip(alts,c) if len(a)>1)
for a,l,E in (('0104ebb4','s_cx','c'),('0102f4b8','s_cxw','t')):
  sy='_Z11fn_%sPK11Co_%sPK%sS3_'%(a,a,E); t=open('docs/research/hk_leads/%s.cpp'%l).read().replace('@A',a)
  V=[v for v in exp(t) if not ('break' in v[0] and 'return c;' in v[0] and 0)]
  J=[(OPT and v.replace(inc,OPT['m'](OPT['l'](OPT['t'](H)))),n) for v,n in V]
  r=run(a,sy,J,['-O2']); print(a,len(J),[(z[0],z[1][:200] if z[0]>9000 else J[z[2]][1]) for z in r][:8])
  if r[0][0]>9000: continue
  v=V[r[0][2]][0]; J=hv(v); r=run(a,sy,J,['-O2']); print([(z[0],J[z[2]][1]) for z in r][:8]); open(S+'/cx_%s.cpp'%a,'w').write(J[r[0][2]][0])
