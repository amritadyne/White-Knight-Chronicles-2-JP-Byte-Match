# l1.py ADDR...: lift each and print the code or the reason
import sys,struct,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
for x in sys.argv[1:]:
    a=int(x,16); z=W['F'][a]; lift.WHY=collections.Counter(); r=lift.lift(a,struct.unpack(f'>{z//4}I',W['o'].read(a,z)),W['ar'])
    print('==',x,z); print(r[1] if r else dict(lift.WHY))
