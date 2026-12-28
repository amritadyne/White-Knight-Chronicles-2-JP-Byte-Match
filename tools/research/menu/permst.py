import sys,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
f=sys.argv[1]; s=open(f).read(); best=(vary.score(s)[0],s); print(best[0])
for blk in sys.argv[2:]:
    st=[x.strip()+';' for x in blk.split(';') if x.strip()]; assert blk in best[1],blk
    b0=best[1]
    for p in itertools.permutations(st):
        t=b0.replace(blk,' '.join(p),1); z=vary.score(t)[0]
        if z<best[0]: best=(z,t); print(z,' '.join(p)[:200],flush=True)
        if z==0: break
open(f+'.pp','w').write(best[1])
