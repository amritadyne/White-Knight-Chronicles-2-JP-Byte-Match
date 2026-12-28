# ini3.py SECS SEED ADDR...: the cache's init as a function of its own
import ast,itertools
import sys; E7=sys.argv[1:]; sys.argv=['x','1']
from c57 import *; import fv,fr; from fv import vs_,vo_
W8=['u32 a','%s b','%s c','u16 d','u16 e','u8 f','u32 g','u32 h']
def pl(t,n): return 'struct resource_ref { '+t+' '+', '.join('abcdefghijkl'[:n])+'; };'
U32=['typedef u32 resource_ref;','typedef int resource_ref;','typedef void* resource_ref;','enum resource_ref { rr0 };']
def pk(n):
    q='struct q4 { u8 r, g, b, a; };'
    qa=' q4& operator=(const q4& o) { r = o.r; g = o.g; b = o.b; a = o.a; return *this; }'; f='xyz'[:n//4]; as_=' resource_ref& operator=(const resource_ref& o) { %s return *this; }'%' '.join('%s = o.%s;'%(x,x) for x in f); mm=' '.join('q4 %s;'%x for x in f)
    return [q.replace(' };',qa+' };')+' struct resource_ref { '+mm+' };',q+' struct resource_ref { '+mm+as_+' };',q.replace(' };',qa+' };')+' struct resource_ref { '+mm+as_+' };','struct resource_ref { u32 x; u32 y;%s resource_ref& operator=(const resource_ref& o) { %s return *this; } } __attribute__((packed));'%(' u32 z;' if n==12 else '',' '.join('%s = o.%s;'%(x,x) for x in f)),'struct resource_ref { u32 a, b%s; } __attribute__((packed));'%(', c' if n==12 else ''),'struct resource_ref { u8 a[%d]; };'%n,q+' struct resource_ref { q4 x, y%s; };'%(', z' if n==12 else ''),'struct u4 { u32 v; } __attribute__((packed)); struct resource_ref { u4 a, b%s; };'%(', c' if n==12 else '')]
def ty3(m): return [vs_(m),vo_(m)]+[vs_([x if i not in s else x.replace('u32','void*') for i,x in enumerate(m)]) for s in ((0,),(1,),(2,),(0,1),(1,2),(0,2),(0,1,2))]
VTI={'00c05afc':U32,'00c0661c':U32,'00c069b4':U32,'00bf2058':ty3(['u32 a','u32 b','u32 c']),'00bed1e8':ty3(['u32 a','u32 b','u16 c','u16 d']),'00bed5ec':ty3(['u32 a','u32 b','u32 c','u8 d']),
 '00beda04':ty3([x%'u32' if '%' in x else x for x in W8]),'00bedea8':pk(8),'00bee29c':pk(12)}
RF=[fr.REF]; RF2=[fr.REF2]
for a in ('00bffb5c','00c009fc','00c0400c'): VTI[a]=RF
VTI['00c030bc']=[fr.REF.replace('typedef Ref<1>','typedef Ref<2>')]
for a in ('00bf9a5c','00bfbd44'): VTI[a]=RF2
VTI['00c0189c']=[fr.REFX]
HEAD='''#include "wkc2.h"
struct mem_group { char p[100]; void* block; char q[24]; int kind; };
struct cache;
%(vt)s
extern "C" {
mem_group* fn_0002b45c(int id);
struct mem_pool;
void fn_0002b48c(mem_pool* p, int id);
}
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" {
void fn_0002b8ec(mem_pool p, void* at, u32 size);
void* fn_0002b9a0(mem_pool p, u32 size, void* at);
void* fn_00bc2f30(void* p, int c, u32 n);
}
struct cache_entry {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
    void wipe(const resource_ref& none) { %(rs)s }
};
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; void clear() { %(cl)s } };
static inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool(id), p, n); }
static inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }
struct cache {
    cache_list used;
    cache_list free;
    cache_block* block;
    u32 table;
    u8 group;
    bool grows;
    u16 size;
    resource_ref none;
    static u32 bytes(u32 n) { return n * sizeof(cache_entry) + n * sizeof(u16); }
    void reset(cache_entry* e) { %(rse)s }
    u16 index(cache_entry* e) { %(ix)s }
    void free_block() { fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }
    void free_(void* b, u16 n) { fn_0002b8ec(mem_pool(group), b, bytes(n) & ~1); }
    static void* alloc_(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }
    void reset1(cache_entry* e) { reset(e); }
    void reset2(cache_entry* e) { reset1(e); }
    u16 index1(cache_entry* e) { return index(e); }
    u16 index2(cache_entry* e) { return index1(e); }
    u16 index3(cache_entry* e) { return index2(e); }
    void clear() { %(lp)s }
    void release() {
        if (block != 0) {
            %(lp)s
            if (block->base != 0) %(fr)s;
            block = 0;
        }
    }
    %(rt)s init(%(it)s id, u32 n, %(pv)s value, bool grow) {
        %(gg)s
        if (n == 0) {
            release();
            table = 0;
            %(zz)s
            size = 0;
            return 1;
        }
        %(by)s
        %(kd)s
        void* m = %(al)s;
        if (m == 0) return 0;
        %(ts)s
        fn_00bc2f30(m, 0, all);
        block = (cache_block*)fn_0002b45c(id)->block;
        if (block == 0) {
            block = (cache_block*)((char*)m + bytes);
            block->base = (cache_entry*)m;
            block->f_4 = 0;
        }
        %(ml)s
        %(en)s
        used.clear();
        return 1;
    }
};
extern "C" %(rt)s fn_%(a)s(cache* s, %(it)s id, u32 n, %(ov)s value, bool grow) { return s->init(id, n, value, grow); }
'''
AXI=dict(
 rs=['key = 0; value = none; next = 0; at = 0;','value = none; key = 0; next = 0; at = 0;','key = 0; value = none; at = 0; next = 0;','value = none; key = 0; at = 0; next = 0;'],
 rse=['e->wipe(none);','cache_entry* q = e; q->wipe(none);'],
 cl=['__builtin_memset(this, 0, 6);','count = 0; first = last = 0;','first = 0; last = 0; count = 0;','count = 0; last = 0; first = 0;'],
 ix=['return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0;','return e == 0 ? 0 : ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1;','if (e == 0) return 0; return ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1;','if (e != 0) return ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1; return 0;'],
 lp=['cache_entry* base = block->base; for (u32 i = 0; i < size; i++) %s'%x for x in ('reset(base++);','reset(&base[i]);','base[i].wipe(none);','(base++)->wipe(none);')]+['cache_entry* e = block->base; for (u32 i = 0; i < size; i++, e++) reset(e);','for (u32 i = 0; i < size; i++) reset(&block->base[i]);','cache_entry* e = block->base; for (int i = 0; i < size; i++, e++) reset(e);','cache_entry* e = block->base; u32 i = 0; while (i < size) { reset(e); e++; i++; }','cache_entry* e = block->base; u32 i = 0; while (i < size) { reset(e++); i++; }','cache_entry* e = block->base; for (u32 i = 0; i < size; i++) { reset(e); e++; }','cache_entry* e = block->base; for (u32 i = 0; i < size; i++) { e->wipe(none); e++; }','cache_entry* e = block->base; for (u32 i = 0; i < size; ++i, ++e) { e->wipe(none); }'],
 fr=['fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1)','free_block()','free_(block->base, size)','pool_free(group, block->base, bytes(size) & ~1)'],
 al=['fn_0002b9a0(mem_pool(id), all, 0)','pool_alloc(id, all)','alloc_(id, all)'],
 rt=['int','bool'], it=['int','u8'], pv=['const resource_ref&','resource_ref'], ov=['const resource_ref&','resource_ref'],
 gg=[' '.join(p) for p in itertools.permutations(('group = id;','none = value;','grows = grow;'))],
 zz=['free.clear(); used.clear();','used.clear(); free.clear();'],
 by=['u32 at = n * sizeof(cache_entry); u32 bytes = at + n * sizeof(u16); u32 all = bytes;','u32 bytes = n * sizeof(cache_entry) + n * sizeof(u16); u32 at = n * sizeof(cache_entry); u32 all = bytes;','u32 at = n * sizeof(cache_entry); u32 bytes = cache::bytes(n); u32 all = bytes;','u32 at = n * sizeof(cache_entry); u32 bytes = n * sizeof(u16) + at; u32 all = bytes;'],
 kd=['if (fn_0002b45c(id)->kind == 1) all += 8;','if (fn_0002b45c(id)->kind == 1) all = bytes + 8;','all = fn_0002b45c(id)->kind == 1 ? bytes + 8 : bytes;'],
 ts=['table = at; size = n;','size = n; table = at;'],
 ml=['cache_entry* first = block->base; cache_entry* e = first; '+x for x in ('for (u32 i = 0; (int)i < size - 1; i++) { reset(e); e++; (e - 1)->next = index(e); } reset(e);','for (int i = 0; i < size - 1; i++) { reset(e); e++; (e - 1)->next = index(e); } reset(e);','for (int i = 0; i < size - 1; i++) { reset(e); e->next = index(e + 1); e++; } reset(e);','for (int i = 0; i < size - 1; i++) { reset(e); cache_entry* q = e + 1; e->next = index(q); e = q; } reset(e);','for (int i = 0; i < size - 1; i++, e++) { reset(e); e->next = index(e + 1); } reset(e);','for (int i = 0; i < size - 1; i++) { cache_entry* q = e++; reset(q); q->next = index(e); } reset(e);')],
 en=['u16 a = index(first); u16 z = index(e); free.first = a; free.count = n; free.last = z;','free.first = index(first); free.last = index(e); free.count = n;','free.first = index(first); free.count = n; free.last = index(e);','free.count = n; free.first = index(first); free.last = index(e);','u16 a = index(first); u16 z = index(e); free.first = a; free.last = z; free.count = n;'])
B_='e->key = 0; e->value = none; e->next = 0; e->at = 0;'
for h in ('cache_entry* base = block->base; cache_entry* e = base; ','cache_entry* e = block->base; '):
    for l in ('for (u32 i = 0; i < size; i++, e++) { %s }','for (u32 i = 0; i < size; i++) { %s e++; }','for (int i = 0; i < size; i++, e++) { %s }','u32 i = 0; while (i < size) { %s i++; e++; }'): AXI['lp'].append(h+l%B_)
AXI['lp']+=['u32 b = (u32)block->base; cache_entry* e = (cache_entry*)b; '+l%B_ for l in ('for (u32 i = 0; i < size; i++, e++) { %s }','for (u32 i = 0; i < size; i++) { %s e++; }')]+['u32 b = (u32)block->base; cache_entry* e = (cache_entry*)b; for (u32 i = 0; i < size; i++, e++) { e->key = 0; e->value = none; e->at = 0; e->next = 0; }']
AXI['lp']+=['cache_entry* base = block->base; for (u32 i = 0; i < size; i++) { cache_entry* e = base; %s base++; }'%B_,'clear_n(block->base, size);','clear_u(block->base, size);','clear_r(block->base, size);']
HEAD=HEAD.replace('    void clear() {','    void clear_n(cache_entry* p, u32 n) { cache_entry* e = p; for (u32 i = 0; i < n; i++, e++) { '+B_+' } }\n    void clear_u(cache_entry* p, const u16& n) { cache_entry* e = p; for (u32 i = 0; i < n; i++, e++) { '+B_+' } }\n    void clear_r(cache_entry* e, const u16& n) { for (u32 i = 0; i < n; i++, e++) { '+B_+' } }\n    void clear() {')
KN=list(AXI)
def mkI(a):
    def f(k):
        d={n:AXI[n][i] for n,i in zip(KN,k)}
        w=['','1','2','3'][k[-2]]; v=['','1','2'][k[-3]]
        for q in ('ml','en'): d[q]=d[q].replace('index(','index%s('%w).replace('reset(','reset%s('%v)
        d['vt']=VTI[a][k[-1]]; d['a']=a
        return HEAD%d
    return f
def run(a,secs,seed,starts):
    ax=[list(range(len(AXI[n]))) for n in KN]+[[0,1,2],[0,1,2,3]]+[list(range(len(VTI[a])))]
    st=[tuple(k[:18])+(k[18:20] if len(k)>19 else (0,0))+(min(k[-1],len(VTI[a])-1),) for k in starts]+[tuple(0 for _ in ax)]
    return climb5(a,'fn_'+a,mkI(a),ax,st,secs,seed)
if __name__=='__main__':
    p=S+"/b5_ini.txt"; st=[ast.literal_eval(l) for l in open(p)] if os.path.exists(p) else []
    for a in E7[2:]:
        B=run(a,float(E7[0]),int(E7[1]),st[:40]); st=[b[2] for b in B[:6]]+st; st=list(dict.fromkeys(st)); open(p,'w').write('\n'.join(map(repr,st[:60])))
