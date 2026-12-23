from h69 import *
import re,os,random
b=open('/home/user/land/src/game/cache_001f1c7c.cpp').read().replace('001f1c7c','001f1e80').replace('pad_0[36]','pad_0[64]'); T={}
def wrap(t,ret,name,ptype,arg,n,const=''):
    """n pass-through levels around a member function"""
    if not n: return t
    m=re.search(rf'^    {re.escape(ret)} {name}\({re.escape(ptype)}\) *\{{',t,re.M); assert m,name
    t=t.replace(m[0],m[0].replace(f' {name}(',f' {name}_0('),1)
    ins=''
    for i in range(n): 
        nm=name if i==n-1 else f'{name}_{i+1}'
        ins+=f'    {ret} {nm}({ptype}) {{ return {name}_{i}({arg}); }}\n'
    j=t.index('struct owner'); j=t.rindex('};',0,j)
    return t[:j]+ins+t[j:]
FN=[('cache_entry*','entry','u16 i','i'),('u16*','indices','',''),('u16*','slot','u32 i','i'),('cache_entry*','at','u32 i','i'),('u32','find','u32 count, u32 key','count, key'),('cache_entry*','lookup','u32 key','key'),('cache_entry*','first','','')]
MA=['cache_entry* e = s->cache.lookup(key); if (e != 0) return e->value; return handle();','return s->cache.get(key);','return s->get(key);']
EX=[('indices()[mid]','*slot(mid)'),('entry(indices()[mid])','at(mid)'),('indices()[mid - 1]','*slot(mid - 1)'),('entry(indices()[mid - 1])','at(mid - 1)'),('mid = lo + ((hi - lo) >> 1);','mid = ((hi - lo) >> 1) + lo;'),('while (lo <= hi)','while (hi >= lo)'),('return indices() + i;','return &indices()[i];'),('return i < used.count ? (at(i)) : 0;','if (i < used.count) return at(i); return 0;'),('key == e->key','e->key == key'),('if (key < e->key)','if (e->key > key)'),('int mid = 0;\n','int mid;\n'),('u32 lo = 0; u32 hi = count - 1;','u32 hi = count - 1; u32 lo = 0;'),('(char*)block->base + table','table + (char*)block->base'),('for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break;','while (mid > 0) { if (entry(indices()[mid - 1])->key != key) break; mid--; }'),('return i != 0 ? &block->base[i - 1] : 0;','return i ? block->base + (i - 1) : 0;')]
IX=['return indices() + i;','return &indices()[i];','return (u16*)((char*)indices() + i * 2);','return (u16*)(i * 2 + (u32)indices());','return (u16*)((u32)indices() + i * 2);','return (u16*)((char*)block->base + table + i * 2);','return (u16*)((char*)block->base + table) + i;','return (u16*)((u32)block->base + table) + i;','u16* p = indices(); return p + i;','u32 o = i * 2; return (u16*)((char*)indices() + o);','u32 o = i * 2; return (u16*)((u32)indices() + o);']
IP=['u32 i','int i','u16 i']
rng=random.Random(int(os.environ.get('SEED','1')))
b=b.replace('struct owner { char pad_0[64]; handle_cache cache; };','struct owner { char pad_0[64]; handle_cache cache; handle get(u32 key) { return cache.get(key); } };')
def one():
    t=b; key=[]
    for x,y in EX:
        if rng.random()<.25 and x in t: t=t.replace(x,y,1); key.append(x[:12])
    q=rng.choice(IX); t=t.replace('return indices() + i;',q).replace('return &indices()[i];',q); key.append('x%d'%IX.index(q))
    if rng.random()<.75:
        for x,y in EX[:4]: t=t.replace(x,y)
    for f in FN:
        n=rng.choice((0,0,0,1,1,2)); t=wrap(t,*f[:3],f[3],n) ; key.append(str(n))
    m=rng.choice(MA); t=t.replace(MA[0],m); key.append(str(MA.index(m)))
    n=rng.choice((0,0,1,2,3,5)); t=t.replace('struct counted',''.join(f'extern int pad_{i};\n' for i in range(n))+'struct counted',1); key.append(f'p{n}')
    return '|'.join(key),t
best=(9e9,)
import time
E_=time.time()+float(os.environ.get('SEC','500'))
seen={}
while time.time()<E_ and best[0]:
    T=dict(one() for _ in range(230)); r=sorted(E3(0x1f1e80,T))[0]
    if r[0]<best[0]: best=(r[0],r[1]); open('build/try/ke/c1e80b.cpp','w').write(T[r[1]]); print(best,flush=True)
