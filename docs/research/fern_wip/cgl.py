# copyg.py: groups of unmatched functions that are copies (registers/targets kept masked by reloc-ish), with the best score known
import sys,re,struct,glob,pickle,collections; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check.log') if re.search(r'\bMATCH\b',l)}
def sh(x):
    op=x>>26
    if op==18: return op<<26|x&3
    if op in(32,14) and x>>16&31==2: return x&0xffff0000
    if op in(14,32,36,34,40,44,38,48,52,50,54,58,62) and x>>16&31!=1: return x&0xffff0000
    return x
G=collections.defaultdict(list)
for a,z in F.items():
    if a in m or z%4 or z<40 or a>=0xbd0000: continue
    G[tuple(sh(x) for x in struct.unpack(f'>{z//4}I',o.read(a,z)))].append(a)
best={}
for l in open('/tmp/claude-0/s/551377546439/scratchpad/rk1'):
    a,z,s=l.split()[:3]; best[int(a,16)]=int(s)
L=sorted((( -len(v)*4*len(k),4*len(k),len(v),v) for k,v in G.items() if len(v)>=2))

sv={int(l.split()[0],16) for f in glob.glob('/tmp/claude-0/s/551377546439/scratchpad/nr.o?') for l in open(f) if l.rstrip().endswith('-> 0')}
L=[x for x in L if x[1]<=1100 and not set(x[3])&sv and best.get(x[3][0],0)>=0]
L.sort(key=lambda x:-x[2]/(x[1]+60))
open('/tmp/claude-0/s/551377546439/scratchpad/cg.lst','w').write(''.join('%08x\n'%x[3][0] for x in L)); print(len(L),sum(x[2] for x in L))
