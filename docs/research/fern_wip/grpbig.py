import sys,re,os,collections,subprocess
S=os.environ['S']
A=[l.split()[0] for l in open(S+'/big.t')]
done=set(f[:-4] for f in os.listdir(S+'/hkok'))
import struct
d=open('orig/EBOOT.elf','rb').read()
# program headers
ph=struct.unpack('>Q',d[32:40])[0]; n=struct.unpack('>H',d[56:58])[0]
seg=[struct.unpack('>IIQQQQQQ',d[ph+i*56:ph+i*56+56]) for i in range(n)]
def rd(a,s):
    for t,f,o,v,p,fs,ms,al in seg:
        if t==1 and v<=a<v+fs: return d[o+a-v:o+a-v+s]
size={}
for l in open('config/functions.txt') if os.path.exists('config/functions.txt') else []:
    pass
for l in open(S+'/big.t'):
    f=l.split(); size[f[0]]=int(f[1]) if len(f)>1 and f[1].isdigit() else None
def sh(a):
    s=size[a] or 400
    b=rd(int(a,16),s); w=struct.unpack('>%dI'%(len(b)//4),b)
    r=[]
    for x in w:
        op=x>>26
        if x==0x60000000: continue
        if op==31: r.append((op,(x>>1)&0x3ff))
        elif op in(4,59,63): r.append((op,x&0x3f))
        elif op in (18,16): r.append((op,x&1))
        else: r.append((op,))
    return tuple(r)
G=collections.defaultdict(list)
for a in A:
    if a in done: continue
    G[hash(sh(a))].append(a)
L=[a for a in A if a not in done]
g=sorted((v for v in G.values() if len(v)>1),key=lambda v:-len(v)*1000+(size[v[0]] or 0))
print(len(L),sum(len(v) for v in g))
for v in g[:70]: print(size[v[0]],len(v),*v[:9])
