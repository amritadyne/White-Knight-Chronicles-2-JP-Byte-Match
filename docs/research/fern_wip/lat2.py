# chains shared_latches on all loops found by lat.py
import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import pickle,re
S='/tmp/claude-0/s/551377546439/scratchpad/'; L=[]
for i in sys.argv[1].split(','):
    for a,r in pickle.load(open(S+'lat%s.pkl'%i,'rb')).items():
        c={}
        for b in re.findall(r'\n +if \(([^\n]*)\) \{(?:\n +v\d+ = [^\n]*;)*\n +break;\n +\}',r[1]):
            b=re.sub(r'\((int|u32|char\*|void\*)\)|[()]','',b); c[b]=c.get(b,0)+1
        if any(k>1 for k in c.values()): L.append(a)
print(len(L)); open(S+'lat.lst','w').write(''.join('%08x\n'%a for a in L))
