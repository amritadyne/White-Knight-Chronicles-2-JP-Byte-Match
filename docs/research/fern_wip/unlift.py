# families of small unmatched functions: group by masked opcode sequence
import struct; from common import *; from collections import defaultdict
o=Original();F=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check_base25.log') if ' MATCH' in l}
pc={int(l[:8],16):l.split()[1] for l in open('/home/user/land/build/check_base25.log') if l[8:9]==' '}
G=defaultdict(list)
for a,n in F.items():
    if a in M or n>1500 or a>=0xbd0000: continue
    k=tuple((w>>26, (w>>21&31), (w>>16&31)) if w>>26 not in(16,18) else w>>26 for w in struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)))
    G[k].append(a)
L=sorted((v for v in G.values() if len(v)>2),key=lambda v:-len(v))
print(len(L),sum(map(len,L)))
for v in L[:30]: print(len(v),F[v[0]],' '.join('%08x'%a for a in v[:4]),pc.get('x',''),pc.get(v[0]))
import pickle,os; pickle.dump(L,open(os.environ['S']+'/fam.pkl','wb'))
