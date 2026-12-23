# l2.py ADDR...: the unpeeled lift of each
import sys,struct,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
for x in sys.argv[1:]:
    a=int(x,16); z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); u=lift.unpeeled(w); print('==',x,z,u is not None)
    for ws in (u,u and lift.relayout(u)):
        lift.WHY=collections.Counter(); r=ws and lift.lift(a,ws,W['ar'])
        if r: print(r[1]); break
        print(dict(lift.WHY))
