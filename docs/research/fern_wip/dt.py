import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lift, lab
lab.init()
o=lift.drop_dead_vars
def d(t,v,**k):
    r=o(t,v,**k)
    if k: print('TEXTS',t,'\nALIVE',r)
    return r
lift.drop_dead_vars=d
r=lab.lifted(int(sys.argv[1],16))
