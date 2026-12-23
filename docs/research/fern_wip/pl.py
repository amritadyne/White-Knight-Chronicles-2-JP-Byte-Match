import sys,struct,collections,pickle; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
S='/tmp/claude-0/s/551377546439/scratchpad/'
C=collections.Counter(); ok=[]
A=[int(l.split()[0],16) for l in open(S+'why5.txt') if (sys.argv[1] if len(sys.argv)>1 else 'jump into a loop') in l]
for a in A:
    z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); u=lift.unpeeled_tests(w)
    if u is None: C['none']+=1; continue
    r=None; n=0; first=None
    while u is not None and n<4 and not r:
        for ws in (u,lift.relayout(u)):
            if ws is None: continue
            lift.WHY=collections.Counter()
            try: r=lift.lift(a,ws,W['ar'])
            except Exception as e: lift.WHY['EXC '+type(e).__name__]+=1; r=None
            if r: break
            first=first or next(iter(lift.WHY),'?')
        u=lift.unpeeled(u) or lift.unpeeled_tests(u); n+=1
    if r: ok.append((z,'%08x'%a))
    else: C[str(first)[:60]]+=1
print(len(A),len(ok),sum(z for z,_ in ok),sorted(ok)[:14]); print(C.most_common(9))
open(S+'pl.lst','w').write('\n'.join(a for _,a in sorted(ok))+'\n')
