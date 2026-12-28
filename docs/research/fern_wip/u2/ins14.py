from ins13 import *
X.clear()
PL={'fn':'    if (s->free.count == 0 && s->grows)','find':'        u32 lo = 0;','init':'        group = id;','upper':'{ u32 pos = 0; u32 at = find(','ins':'{ u16* t = indices(); u32 key','mid':'{ u32 half =','loop':'        cache_entry* e = first;','grow':'        u16 old = size;','pop':'        cache_entry* e = entry(free.first);\n        if (e == 0) return 0;'}
for k,p in PL.items():
    assert s6.count(p)==1,(k,s6.count(p))
    for n in (1,2,3,5):
        d=''.join('int zk%d = 0; '%i for i in range(n)); X['%s%d'%(k,n)]=s6.replace(p,('{ '+d+p[2:]) if p.startswith('{ ') else d+p)
        d=''.join('int zk%d = 0; zk%d++; '%(i,i) for i in range(n)); X['%s+%d'%(k,n)]=s6.replace(p,('{ '+d+p[2:]) if p.startswith('{ ') else d+p)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: Z=list(ex.map(det,X))
    print([(z[0],z[1]) for z in sorted(Z,key=lambda z:z[1] if z[1]!='fail' else 999)])
