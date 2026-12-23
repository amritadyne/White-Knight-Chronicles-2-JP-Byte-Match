# groups small unmatched game functions by bytes with registers, immediates and branch targets masked
import sys, json, struct, collections
sys.path.insert(0,'tools')
from common import Original, load_functions
o=Original(); F=load_functions()
rep=json.load(open('progress/report.json'))
done={int(f['metadata']['virtualAddress']) for u in rep['units'] for f in u.get('functions',[]) if f.get('fuzzyMatchPercent',0)>=100}
lim=int(sys.argv[1]); top=int(sys.argv[2])
G=collections.defaultdict(list); M=collections.Counter()
def key(a):
    k=[]
    for w in struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])):
        op=w>>26
        if op==18: k.append(('b',w&1))
        elif op==16: k.append(('bc',(w>>16)&0x3ff))
        elif op in(19,): k.append(w)
        elif op in(31,63,59): k.append((op,(w>>1)&0x3ff,w&1))
        elif op in(30,): k.append((op,(w&0xffff)>>2&7))
        elif op in(58,62): k.append((op,w&3))
        else: k.append(op)
    return tuple(k)
for a,s in F.items():
    if a<0xbd0000 and s<=lim:
        k=key(a)
        if a in done: M[k]+=1
        else: G[k].append(a)
print(len(G),'groups',sum(map(len,G.values())),'functions')
for k,v in sorted(G.items(),key=lambda x:-len(x[1]))[:top]:
    print(len(v),'matched like it:',M[k],'bytes',len(k)*4,' '.join('%08x'%a for a in v[:4]))
