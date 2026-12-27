# nb.py: N('ADDR','SIBLING',[[(old,new),...],...]): the sibling's landed source, renamed to ADDR, with each set of edits; try.py scores; a match goes to $S/gm/
import os,re,subprocess,sys,shutil,glob
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; G='/home/user/land/src/game/'
def flags(f): return '-O3 -fno-strict-aliasing -fno-exceptions' if os.path.basename(f)[:3]=='hk3' else '-O3' if os.path.basename(f)[:2]=='o3' else ''
def src(b):
    for f in glob.glob(S+'/gm/*%s.cpp'%b)+subprocess.run(['grep','-rlE','// as .*%s$'%b,G],capture_output=True,text=True).stdout.split()+subprocess.run(['grep','-rlE','fn_%s\\(.*\\{'%b,G],capture_output=True,text=True).stdout.split(): return f,open(f).read()
    raise Exception('no source '+b)
def N(a,b,E,fl=None,show=1200):
    f,s=src(b); fl=fl or flags(f); pre=os.path.basename(f).split('_')[0]; L=s.split('\n')
    s='\n'.join(l for l in L if not (l.startswith('// as ') and not l.endswith(b))); s=s.replace(b,a)
    own=re.search(r'_(00[0-9a-f]{6})\.cpp$',f)
    if own and own[1]!=b: s=s.replace('_'+own[1],'_'+a)
    J=[]
    for i,e in enumerate(E):
        t=s
        for o,n in e:
            if o.replace('$','_'+a) not in t: print(a,i,'NOT FOUND',o[:70]); break
            t=t.replace(o.replace('$','_'+a),n.replace('$','_'+a))
        else: J.append((i,t))
    def go(j):
        i,t=j; p='build/try/nb_%s_%d.cpp'%(a,i); open(p,'w').write(t if t.endswith('\n') else t+'\n')
        o=subprocess.run([sys.executable,'tools/try.py',p,'-d']+fl.split(),capture_output=True,text=True); o=o.stdout+o.stderr; os.remove(p)
        m=[l for l in o.split('\n') if a in l and '%' in l]; q=float(re.search(r'([\d.]+)%',m[0])[1]) if m else -1
        if m and 'MATCH' in m[0]: q=1000
        return q,i,t,o
    with ThreadPoolExecutor(4) as p: R=sorted(p.map(go,J),key=lambda r:-r[0])
    if not R: return
    q,i,t,o=R[0]; print(a,'<-',b,[r[0] for r in sorted(R,key=lambda r:r[1])][:30],'best',i)
    if q==1000: open(S+'/gm/%s_%s.cpp'%('hk3' if pre=='hk3' else pre if pre in('o3','u2','fs') else pre,a),'w').write(t); print('GM',a)
    else:
        open(S+'/gm/best_%s.txt'%a,'w').write(t); print(';'.join(l for l in o.split('\n') if ('REL24' not in l and 'e8410028' not in l) and re.match(r'!|.*rror',l) or (l[:1]=='~' and '<' not in l))[:show] or o[:show])
