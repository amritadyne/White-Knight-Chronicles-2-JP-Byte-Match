# nearlst.py MAX OUT: unmatched functions whose best saved state scores <= MAX
import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from near import *
S='/tmp/claude-0/s/551377546439/scratchpad/'
b=load(); m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if 'MATCH' in l}
for f in glob.glob(S+'near[0-9]*.pkl')+glob.glob('build/beam/*.pkl'):
    for a,x in pickle.load(open(f,'rb')).items():
        if len(x)==3 or x[0]==0: m.add(a)
m|={int(l[:8],16) for l in open(S+'direct.lst')}
L=sorted((s,a) for a,(s,_) in b.items() if a<0xbd0000 and a not in m and s<=int(sys.argv[1]))
open(sys.argv[2],'w').write(''.join('%08x\n'%a for s,a in L)); print(len(b),len(L))
