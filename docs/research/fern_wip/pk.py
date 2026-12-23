import sys,struct; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,S); sys.path.insert(0,'tools')
import lab,lift
lab.init(); W=lab.W; o=lift._same_test
def t(words,blocks,p,q,b,x,y,before=()):
    r=o(words,blocks,p,q,b,x,y,before); print('test',p,q,b,x,y,before,r, blocks); return r
lift._same_test=t
A=int(sys.argv[1],16); w=struct.unpack(f'>{W["F"][A]//4}I',W['o'].read(A,W['F'][A])); lift.relayout(w)
