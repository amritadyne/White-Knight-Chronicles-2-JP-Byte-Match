import sys,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from tplx import expand
S='/tmp/claude-0/s/551377546439/scratchpad'; f,a,sy=sys.argv[1:4]
t=open('docs/research/hk_leads/%s.cpp'%f).read(); J=expand(t,a); print(len(J)); J=J[:400]
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/z_%s.cpp'%f,'w').write(J[r[0][2]][0])
