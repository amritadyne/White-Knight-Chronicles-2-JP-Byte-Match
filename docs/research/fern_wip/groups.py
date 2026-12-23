import sys,struct,collections,glob,pickle; sys.path.insert(0,'tools'); from common import *
S='/tmp/claude-0/s/551377546439/scratchpad/'
F=load_functions();o=Original();m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if 'MATCH' in l}
for f in glob.glob(S+'near[0-9]*.pkl')+glob.glob('build/beam/*.pkl'):
    for a,x in pickle.load(open(f,'rb')).items():
        if len(x)==3 or x[0]==0: m.add(a)
m|={int(l[:8],16) for l in open(S+'direct.lst')}
G=collections.defaultdict(list)
def mask(w):
    op=w>>26
    if op==18: return w&0xfc000003
    if op==16: return w&0xffff0003 if 0 else w
    if op in(14,15,24,25,10,11,7) or 32<=op<=62:
        ra=w>>16&31
        if ra==1 and op!=14: return w
        return w&0xffff0000|(w&3 if op in(58,62) else 0)
    return w
for a,z in F.items():
    if a>=0xbd0000 or z%4 or z<20: continue
    G[tuple(map(mask,struct.unpack(f'>{z//4}I',o.read(a,z))))].append(a)
R=[]
for k,v in G.items():
    u=[a for a in v if a not in m]
    if len(u)>3: R.append((len(u)*len(k)*4,len(u),len(v),len(k)*4,u))
R.sort(key=lambda r:-r[1]); print(len(R),sum(r[1] for r in R))
for r in R[:45]: print(r[1],'of',r[2],r[3],'bytes',' '.join('%08x'%a for a in r[4][:4]))
open(S+'grp.lst','w').write(''.join('%08x\n'%r[4][0] for r in R)); pickle.dump(R,open(S+'grp.pkl','wb'))
