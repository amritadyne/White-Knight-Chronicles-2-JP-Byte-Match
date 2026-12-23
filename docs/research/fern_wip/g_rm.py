import os
S='/tmp/claude-0/s/551377546439/scratchpad/'
H=open(S+'cc_head2.txt').read()
def head(R):
    t=H
    reset=R(['e->value = none; e->key = 0; e->next = 0; e->at = 0;','e->key = 0; e->value = none; e->next = 0; e->at = 0;','e->value = none; e->next = 0; e->at = 0; e->key = 0;','e->value = none; e->at = 0; e->next = 0; e->key = 0;','e->next = 0; e->at = 0; e->key = 0; e->value = none;'])
    prev=R(['cache_entry* x = first(); if (x == e) return 0; cache_entry* n; while ((n = entry(x->next)) != 0) { if (n == e) return x; x = n; } return 0;',
     'cache_entry* x = first(); if (e == x) return 0; for (;;) { cache_entry* n = entry(x->next); if (n == 0) return 0; if (n == e) return x; x = n; }',
     'cache_entry* x = first(); if (x != e) { cache_entry* n = entry(x->next); while (n != 0) { if (n == e) return x; x = n; n = entry(x->next); } } return 0;',
     'cache_entry* x = first(); if (x != e) { for (cache_entry* n = entry(x->next); n != 0; x = n, n = entry(n->next)) if (n == e) return x; } return 0;',
     'cache_entry* p = 0; cache_entry* x = first(); while (x != e) { p = x; x = entry(x->next); if (x == 0) return 0; } return p;',
     'cache_entry* p = 0; for (cache_entry* x = first(); x != 0; x = entry(x->next)) { if (x == e) return p; p = x; } return 0;',
     'cache_entry* x = first(); if (x == e) return 0; while (x != 0) { cache_entry* n = entry(x->next); if (n == e) return x; x = n; } return 0;'])
    cnt=R(['u32 count = used.count;','u16 count = used.count;'])
    drop=R([f'''void drop_index(u32 at) {{ {cnt}''',f'''void drop_index(u16 at) {{ {cnt}''','void drop_index(u32 at, u32 count) {','void drop_index(u32 at, const u16& c) { u32 count = c;'])
    da='at, used.count' if ', u32 count' in drop or 'const u16& c' in drop else 'at'
    cp='mid'
    body='''    cache_entry* prev_of(cache_entry* e) { '''+prev+''' }
    u32 index(cache_entry* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0; }
    void reset(cache_entry* e) { '''+reset+''' }
    void push_free(cache_entry* e) { cache_entry* l = entry(free.last); u32 i = index(e); if (l != 0) l->next = i; else free.first = i; free.last = i; free.count++; }
    void unlink(cache_entry* prev, cache_entry* e) { '''+R(['u32 i = index(e); ',''])+'''if (prev != 0) prev->next = index(entry(e->next)); else used.first = e->next; if (used.last == INDEX) used.last = index(prev); used.count--; }
    '''+drop+'''
        if (at < count) {
            u16* t = indices() + at;
            int n = count - at - 1;
            if (n != 0) fn_00bc2ef0(t, t + 1, n * 2);
            *(u16*)((u32)t + n * 2) = 0;
            for (u16 i = at; i < count - 1; i++, t++) {
                cache_entry* e = entry(*t);
                if (e != 0) e->at = i;
            }
        }
    }
    '''+R(['','__attribute__((always_inline)) '])+'''named_object* take(cache_entry* prev, cache_entry* e) { unlink(prev, e); named_object* v = e->value; reset(e); push_free(e); reset(e); return v; }
    '''
    body=body.replace('INDEX','i' if 'u32 i = index(e); if (prev' in body else 'index(e)')
    v=R([0,1,2])
    lk=R(['cache_entry* e = lookup(key); if (e == 0) return 0;','if (first() == 0) return 0; u32 i = find(used.count, key); if (i >= used.count) return 0; cache_entry* e = at(i); if (e == 0) return 0;','if (first() == 0) return 0; cache_entry* e; u32 i = find(used.count, key); if (i < used.count && (e = at(i)) != 0) ; else return 0; ','cache_entry* e = lookup(key); if (!e) return 0;'])
    order=R(['cache_entry* p = prev_of(e); drop_index(E); ','drop_index(E); cache_entry* p = prev_of(e); ']).replace('E',da.replace('at','e->at',1))
    rm='''struct named_object* remove(u32 key) { '''+lk+(' named_object* v = e->value; ' if v else ' ')+order+('return take(p, e);' if v==0 else 'take(p, e); return v;' if v==1 else 'unlink(p, e); reset(e); push_free(e); reset(e); return v;')+' }\n'
    rm+='    bool remove(u32 key, void** out) { '+lk.replace('return 0','return false')+' '+order+R(['*out = take(p, e); return true;','*out = e->value; take(p, e); return true;','*(named_object**)out = take(p, e); return true;'])+' }\n'
    rt=R(['struct named_object*','u32','struct named_object*','bool_'])
    if rt=='u32': rm=rm.replace('struct named_object* remove(','u32 remove(').replace('return take(p, e);','return (u32)take(p, e);').replace('return v;','return (u32)v;')
    if rt=='bool_': rm=rm.replace('struct named_object* remove(','struct named_object* remove(').replace('return 0;','{ return (struct named_object*)0; }')
    t=t.replace('    u32 f_14, f_18;\n','    u8 group; bool grows; u16 size;\n    struct named_object* none;\n').replace('struct named_cache {','extern "C" void* fn_00bc2ef0(void* to, const void* from, u32 n);\nstruct named_cache {',1)
    i=t.index('    struct named_object* get(u32 key)'); t=t[:i]+body+rm+t[i:]
    return t
def pad(R,t):
    p=R([0]*6+list(range(1,480)))
    return t.replace('#include "wkc2.h"\n','#include "wkc2.h"\n'+''.join(f'struct h_{i};' for i in range(p))+'\n',1) if p else t
def gen(R):
    t=head(R)+'''
struct mem_pool;
extern "C" { void fn_0002b48c(mem_pool* p, int id); void fn_005195fc(void* p, void* o); }
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" void fn_00c2ab28(void* o, mem_pool pool, void* p);
struct part { char pad_0[32]; void* f_20; };
extern "C" int fn_004fd4d0(script_value* v) {
    const char* s = fn_0003faac(v);
    part* p = (part*)g_resources->d.get(hash(s));
    if (p != 0) {
        if (p->f_20 != 0) fn_005195fc(p->f_20, p);
        void* o = (void*)g_resources->d.remove(hash(s));
        if (o != 0) fn_00c2ab28(o, mem_pool(22), o);
    }
    return 1;
}
'''
    t=t.replace('CALL',R(['void* o = (void*)g_resources->d.remove(hash(s));\n        if (o != 0) fn_00c2ab28(o, mem_pool(22), o);','u32 o = (u32)g_resources->d.remove(hash(s));\n        if (o != 0) fn_00c2ab28((void*)o, mem_pool(22), (void*)o);','destroy((void*)g_resources->d.remove(hash(s)));','void* o = (void*)g_resources->d.remove(hash(s));\n        if (o == 0) return 1; fn_00c2ab28(o, mem_pool(22), o);','if (void* o = (void*)g_resources->d.remove(hash(s))) fn_00c2ab28(o, mem_pool(22), o);','delete_part((part*)g_resources->d.remove(hash(s)));','void* o = 0; if (g_resources->d.remove(hash(s), &o) && o != 0) fn_00c2ab28(o, mem_pool(22), o);','void* o = 0; g_resources->d.remove(hash(s), &o); if (o != 0) fn_00c2ab28(o, mem_pool(22), o);','u32 k = hash(s); void* o = (void*)g_resources->d.remove(k);\n        if (o != 0) fn_00c2ab28(o, mem_pool(22), o);']))
    i=t.index('extern "C" int fn_004fd4d0'); t=t[:i]+'static inline void destroy(void* o) { if (o != 0) fn_00c2ab28(o, mem_pool(22), o); }\nstatic inline void delete_part(part* o) { if (o == 0) return; fn_00c2ab28(o, mem_pool(22), o); }\n'+t[i:]
    if R([0,1]):
        i=t.index('    if (p != 0) {'); t=t[:i]+t[i:].replace('    if (p != 0) {','    if (p == 0) return 1;',1).replace('    }\n    return 1;','    return 1;')
    return pad(R,t)
