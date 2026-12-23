# sh.py ADDR..: best near attempt (N.near) as source and diff; writes build/try/s/ADDR.cpp
import sys,pickle,os,subprocess; sys.path.insert(0,'tools')
from beam import file_text
S='/tmp/claude-0/s/551377546439/scratchpad/'; N=pickle.load(open(S+'N.near','rb')); os.makedirs('build/try/s',exist_ok=True)
for x in sys.argv[1:]:
    a=int(x,16); v=N[a]; f,d,c,cs=v[1]; p=f'build/try/s/{x}.cpp'
    open(p,'w').write(file_text([],cs,[(a,d,c)]))
    print('=====',x,v[0]); print('\n'.join(l for l in open(p).read().split('\n') if l and not l.startswith('#include'))[:2500])
    r=subprocess.run(['python3',S+'td.py',x,p],capture_output=True,text=True).stdout.split('\n')
    keep=[i for i,l in enumerate(r) if l.startswith('  *')]; sh={j for i in keep for j in (i-1,i,i+1)}
    print('\n'.join(r[i][:72] for i in sorted(sh) if 0<=i<len(r)))
