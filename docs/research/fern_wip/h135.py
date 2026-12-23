from h69 import *
import re,os
b=open('/home/user/land/src/game/cache_001f1c7c.cpp').read().replace('001f1c7c','001f1e80').replace('pad_0[36]','pad_0[64]'); T={}
main0=b[b.index('extern "C" handle'):]; b0=b[:b.index('extern "C" handle')]
get='return e->value; return handle();'
MA=['cache_entry* e = s->cache.lookup(key); if (e != 0) return e->value; return handle();','return s->cache.get(key);','return s->get(key);','return s->cache.get2(key);','handle_cache& c = s->cache; cache_entry* e = c.lookup(key); if (e != 0) return e->value; return handle();','handle_cache* c = &s->cache; return c->get(key);','return get_from(&s->cache, key);','return get_in(s, key);','return s->list().get(key);','cache_entry* e = s->look(key); if (e != 0) return e->value; return handle();','cache_entry* e = s->cache.lookup(key); return e ? e->value : handle();','cache_entry* e = s->cache.lookup(key); if (!e) return handle(); return e->value;']
b0=b0.replace('struct owner { char pad_0[64]; handle_cache cache; };','struct owner { char pad_0[64]; handle_cache cache; handle get(u32 key) { return cache.get(key); } handle_cache& list() { return cache; } cache_entry* look(u32 key) { return cache.lookup(key); } };\nstatic inline handle get_from(handle_cache* c, u32 key) { return c->get(key); }\nstatic inline handle get_in(owner* o, u32 key) { return o->cache.get(key); }').replace('    handle get(u32 key) {','    handle get2(u32 key) { u32 k = key; cache_entry* e = lookup(k); if (e != 0) return e->value; return handle(); }\n    handle get(u32 key) {')
LO=['u32 i = find(used.count, key);return i < used.count ? (at(i)) : 0;','u32 n = used.count; u32 i = find(n, key); return i < n ? at(i) : 0;','u32 i = find(used.count, key); if (i < used.count) return at(i); return 0;','u32 i = find(used.count, key); if (i >= used.count) return 0; return at(i);','u32 n = used.count; u32 i = find(n, key); if (i < n) return entry(*slot(i)); return 0;','u32 i = find2(key); return i < used.count ? at(i) : 0;','u16 n = used.count; u32 i = find(n, key); return i < used.count ? at(i) : 0;']
b0=b0.replace('    cache_entry* lookup(','    u32 find2(u32 key) { return find(used.count, key); }\n    cache_entry* lookup(')
MI=['mid = lo + ((hi - lo) >> 1);','mid = ((hi - lo) >> 1) + lo;','mid = lo + (hi - lo) / 2;','mid = (hi - lo) / 2 + lo;']
W=['while (lo <= hi)','while (hi >= lo)']
BK=['for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break;','for (; mid > 0; mid--) if (at(mid - 1)->key != key) break;','while (mid > 0 && entry(indices()[mid - 1])->key == key) mid--;','for (; mid > 0; mid--) { cache_entry* p = entry(indices()[mid - 1]); if (p->key != key) break; }','while (mid > 0) { if (entry(indices()[mid - 1])->key != key) break; mid--; }']
IDX=['indices()[mid]','*slot(mid)']
for (m,ma),(l,lo),(i,mi),(w,wh),(k,bk),(x,ix) in itertools.product(enumerate(MA),enumerate(LO),enumerate(MI),enumerate(W),enumerate(BK),enumerate(IDX)):
    if (i>1)+(k>0)+(x>0)+(l>0)>2: continue
    T[f'{m}_{l}_{i}{w}{k}{x}']=b0.replace(LO[0],lo).replace(MI[0],mi).replace(W[0],wh).replace(BK[0],bk).replace(IDX[0],ix)+f'extern "C" handle fn_001f1e80(owner* s, u32 key) {{ {ma} }}\n'
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x1f1e80,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/c1e80.cpp','w').write(T[r[0][1]])
import pickle; pickle.dump(T,open(os.environ['S']+'/T135.pkl','wb'))
