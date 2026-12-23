"""sib.py: for each solved class file in dtok, try its other destructor variants on the unmatched neighbours"""
import os,re,sys,subprocess,glob
S=os.environ['S']
now=set(open(S+'/m_now.txt').read().split())
for _p in glob.glob(S+'/dtok/*.cpp'): now|=set(re.findall(r'// as \S+ ([0-9a-f]{8})',open(_p).read()))
sys.path.insert(0,'tools'); sys.path.insert(0,'tools/research')
arg=sys.argv[1:]; sys.argv=['x']
from shape_scan import fs
A=sorted(fs); un=[a for a in A if '%08x'%a not in now]
def mt(p):
    r=subprocess.run(['python3','tools/try.py',p],capture_output=True,text=True).stdout
    return re.findall(r'([0-9a-f]{8}) +100\.00% MATCH',r)
for p in sorted(glob.glob(S+'/dtok/*.cpp')):
    a=os.path.basename(p)[:8]
    if arg and a not in arg: continue
    s=open(p).read(); m=re.search(r'// as (\S+)D([012])Ev ([0-9a-f]{8})',s)
    if not m: continue
    x=int(a,16); body=s[:s.index('// as')]
    have={h[1]:h[0] for h in re.findall(r'// as \S+D([012])Ev ([0-9a-f]{8})',s)and[(h[1],h[0]) for h in re.findall(r'// as \S+D([012])Ev ([0-9a-f]{8})',s)]}
    got=set(re.findall(r'// as .* ([0-9a-f]{8})',s)); lines=re.findall(r'// as .*\n',s); new=[]
    for n in un:
        if abs(n-x)>0x500 or '%08x'%n in got: continue
        t=f'build/try/dt/sib_{a}.cpp'; q='%08x'%n
        for k in '120':
            if any(f'D{k}Ev' in l for l in lines+new): continue
            open(t,'w').write(body+f'// as {m[1]}D{k}Ev {q}\n')
            if q in mt(t): new.append(f'// as {m[1]}D{k}Ev {q}\n'); break
    if new:
        open(p,'w').write(body+''.join(lines+new)); 
    print(a,[l.split()[-2][-4:]+' '+l.split()[-1] for l in new])
