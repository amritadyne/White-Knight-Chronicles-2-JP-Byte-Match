# pl2.py N : size, address of functions whose unpeeled_tests gives None / still fail
import sys,struct; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
S='/tmp/claude-0/s/551377546439/scratchpad/'; ok=set(open(S+'pl1.lst').read().split()); n=[];f=[]
for l in open(S+'why5.txt'):
    if 'jump into a loop' in l and l.split()[0] not in ok:
        a=int(l.split()[0],16); z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); (n if lift.unpeeled_tests(w) is None else f).append((z,'%08x'%a))
n.sort();f.sort();print('none',n[:14]);print('fail',f[:14])
