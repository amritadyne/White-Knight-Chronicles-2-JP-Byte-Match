import sys,struct,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lift, lab; lab.init(); W=lab.W
for s in sys.argv[1:]:
    a=int(s,16); w=struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a])); lift.WHY=collections.Counter()
    r=lift.lift(a,w,W['ar']); print(s,dict(lift.WHY))
    n=lift.relayout(w)
    if n is None: print('no layout'); continue
    for i,x in enumerate(n):
        t=lift._branch_t(i,x); d=lab.mn(x) if hasattr(lab,'mn') else ''
        if '-v' in sys.argv or 1: print(i,f'{x:08x}',d,t if t is not None else '')
    if r: print(r[1])
