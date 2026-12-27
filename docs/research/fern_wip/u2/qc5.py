t=open(__import__('os').environ['S']+'/u2/qc1.py').read().split("go2('00b34024',V,PR)")[0]
exec(t)
ix=[k for k,p in enumerate(PR) if p[0]=='u32' and p[1]=='u32' and p[2]=='int' and p[6]==0 and 'm_0' not in p[4]]
VV=[X[k] for k in ix]
r,D=bat.score('00b33dfc',VV,fl=['-O2']); print([(x,PR[k][2:6]) for x,k in zip(r,ix)][:8]); bat.show('00b33dfc',D[r.index(min(r))],1300)
