import sys; sys.argv=['x','1']
import fv,itertools; from fv import *
T=bat.target('00bf0c84'); s0=open(S+'/fam_00bf0c84_028.cpp').read()
R1='void reset(const resource_ref& none) { key = 0; value = none; next = 0; at = 0; }'
R2='void reset(cache_entry* e) { e->set(0, none); e->next = 0; e->at = 0; }'
OP=re.search(r'resource_ref& operator=\(const resource_ref& o\) \{.*?\}',s0).group(0)
CP=re.search(r'resource_ref\(const resource_ref& o\) :.*?\{\}',s0).group(0)
ST={'k':'key = 0;','v':'value = none;','n':'next = 0;','a':'at = 0;'}
R1S={''.join(p):'void reset(const resource_ref& none) { '+' '.join(ST[c] for c in p)+' }' for p in itertools.permutations('kvna')}
R1S['set']='void reset(const resource_ref& none) { set(0, none); next = 0; at = 0; }'
R1S['byv']='void reset(resource_ref none) { key = 0; value = none; next = 0; at = 0; }'
R2S={''.join(p):'void reset(cache_entry* e) { '+' '.join('e->'+ST[c] for c in p)+' }' for p in itertools.permutations('kvna')}
R2S['s']=R2; R2S['r1']='void reset(cache_entry* e) { e->reset(none); }'
R2S['vs']='void reset(cache_entry* e) { e->set2(0, none); e->next = 0; e->at = 0; }'
OPS={'-':OP}
for p in itertools.permutations('abcd'): OPS[''.join(p)]='resource_ref& operator=(const resource_ref& o) { '+' '.join('%s = o.%s;'%(x,x) for x in p)+' return *this; }'
OPS['2']='resource_ref& operator=(const resource_ref& o) { u32 x = o.a; u32 y = o.b; u16 z = o.c; u16 w = o.d; a = x; b = y; c = z; d = w; return *this; }'
def one(k):
    s=s0.replace(R1,R1S[k[0]]).replace(R2,R2S[k[1]]).replace(OP,OPS[k[2]]); r=compf('00bd4e7c',J.index(k)+100,s,['-O2']); return (9999,0,k) if r=='x' else (bat.sc(T,r[1]),len(r[1]),k)
k=('byv','r1','-'); open(S+'/x84.cpp','w').write(s0.replace(R1,R1S['byv']).replace(R2,R2S['r1']))
SETV={'r':'void set(u32 k, const resource_ref& v) { key = k; value = v; }','v':'void set(u32 k, resource_ref v) { key = k; value = v; }','w':'void set(u32 k, resource_ref v) { value = v; key = k; }'}
R2S['sv']='void reset(cache_entry* e) { resource_ref v = none; e->set(0, v); e->next = 0; e->at = 0; }'
R2S['nv']='void reset(cache_entry* e) { resource_ref v(none); e->key = 0; e->value = v; e->next = 0; e->at = 0; }'
CPS={'-':CP}
for p in itertools.permutations('abcd'): CPS['b'+''.join(p)]='resource_ref(const resource_ref& o) { '+' '.join('%s = o.%s;'%(x,x) for x in p)+' }'
def two(k):
    s=s0
    for a,b in ((R1,R1S[k[0]]),(R2,R2S[k[1]]),(OP,OPS[k[2]]),(SETV['r'],SETV[k[3]]),(CP,CPS[k[4]])):
        assert a in s; s=s.replace(a,b)
    r=compf('00bd4e7c',J.index(k)+500,s,['-O2']); return (9999,0,k) if r=='x' else (bat.sc(T,r[1]),len(r[1]),k)
import random,time
AXS=[R1S,R2S,OPS,SETV,CPS]; rnd=random.Random(3); D={}; t=time.time()
G=set((rnd.choice(list(R1S)),rnd.choice(list(R2S)),rnd.choice(['-']+list(OPS)),rnd.choice(list(SETV)),rnd.choice(['-']+list(CPS))) for _ in range(160))
J=[]
while time.time()-t<95:
    J0=[k for k in G if k not in D]; J+=J0
    if J0:
        with ThreadPoolExecutor(4) as ex:
            for z in ex.map(two,J0): D[z[2]]=z[0]
    B=[k for v,k in sorted((v,k) for k,v in D.items())[:10]]; G=set(); n=0
    if D[B[0]]==0: break
    while len(G)<60 and n<3000:
        n+=1; k=list(rnd.choice(B))
        for _ in range(rnd.choice((1,2,2,3))): x=rnd.randrange(5); k[x]=rnd.choice(list(AXS[x]))
        G.add(tuple(k))
print(len(D),sorted((v,k) for k,v in D.items())[:6])
