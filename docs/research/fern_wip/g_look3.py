
def pad(R,s):
    n=R(range(0,480))
    if n==0: return s
    i=s.index('#include "wkc2.h"')+18
    return s[:i]+f"// Stands in for the declarations of the original's headers: their number decides the order of some operands.\ntemplate <int N> struct header_decls : header_decls<N - 1> {{}};\ntemplate <> struct header_decls<0> {{}};\ntemplate struct header_decls<{n}>;\n"+s[i:]
import os
OFF=int(os.environ["OFF"]); AD=os.environ["AD"]; EXTRA=os.environ.get("EXTRA","0")
def gen0(R):
    cnt=R(('volatile int count;','volatile u32 count;'))
    inc='p->add();' if AD=='inc' else 'fn_00032e9c(p->object);'
    guard=R(('if (p != 0) { %s }','if (p) %s'))%inc
    st=R((0,1,2,3))      # find style
    ref=R((0,1))
    if st==0: fp='u32 count, u32 key'; tm='entry(indices()[mid])'; tm1='entry(indices()[mid - 1])'; pre=''; fa='N, key'; sta=''
    elif st==1: fp='cache_entry* base, u16* t, u32 count, u32 key'; tm='entry_of(base, t[mid])'; tm1='entry_of(base, t[mid - 1])'; pre=''; fa='block->base, indices(), N, key'; sta=''
    elif st==2: fp='u32 count, u32 key'; pre='cache_entry* base = block->base; u16* t = indices();'; tm='entry_of(base, t[mid])'; tm1='entry_of(base, t[mid - 1])'; fa='N, key'; sta=''
    else: fp='u32 key'; pre='cache_entry* base = block->base; u16* t = indices(); u32 count = used.count;'; tm='entry_of(base, t[mid])'; tm1='entry_of(base, t[mid - 1])'; fa='key'; sta=''
    nk=R((0,1,2))
    head,tail=[('',''),('if (count != 0) {','}'),('if (count == 0) return 0xffff;','')][nk]
    if R((0,1)): body0=head+pre
    else: body0=pre+head
    if 'count = used.count' in pre: body0=pre+head
    rt=R(('u32','u32','int','u16'))
    dec=R((['int mid = 0;','mid'],['','int mid'],['u32 mid;','mid'],['','u32 mid']))
    order=R(('u32 hi = count - 1; u32 lo = 0;','u32 lo = 0; u32 hi = count - 1;'))
    find=f'''    {rt} find({fp}) {{
        {body0}
        {order}
        {dec[0]}
        while (lo <= hi) {{
            {dec[1]} = lo + ((hi - lo) >> 1);
            cache_entry* e = {tm};
            if (key == e->key) {{
                {R(('while (mid > 0 && '+tm1+'->key == key) mid--;','for (; mid > 0; mid--) if ('+tm1+'->key != key) break;'))}
                return mid;
            }}
            if (key < e->key) {{
                {R(('if (mid <= 0) break;','if (mid == 0) break;'))}
                hi = mid - 1;
            }} else {{
                lo = mid + 1;
            }}
        }}
        {tail}
        return 0xffff;
    }}
'''
    N=R(('used.count','count')); cd='u32 count = used.count;' if N=='count' else ''
    fa=fa.replace('N',N)
    e0=R(('if (entry(used.first) == 0) return 0;','if (first() == 0) return 0;'))
    et=R(('entry(indices()[i])','at(i)','*slot(i) != 0 ? &block->base[*slot(i) - 1] : 0'))
    lk=e0+cd+f'u32 i = find({fa});'+R((f'if (i < {N}) return {et}; return 0;',f'if (i >= {N}) return 0; return {et};',f'return i < {N} ? ({et}) : 0;'))
    g=R(('cache_entry* e = C->lookup(key); if (e != 0) return e->value; return handle();','cache_entry* e = C->lookup(key); if (e == 0) return handle(); return e->value;','cache_entry* e = C->lookup(key); return e != 0 ? e->value : handle();','return C->get(key);'))
    g=g.replace('C->',R(('s->cache.','c->')));
    if 'c->' in g: g='handle_cache* c = &s->cache; '+g
    ind=R(('(u16*)((u32)block->base + table)','(u16*)((char*)block->base + table)'))
    return f'''#include "wkc2.h"
extern "C" void fn_00032e9c(void* o);
struct counted {{ {cnt if AD=="inc" else "void* object; u32 count;"} {R(("int add() {{ return ++count; }}".replace("{{","{").replace("}}","}"),"u32 add() { u32 r = ++count; return r; }","void add() { int r = ++count; }","int add() { count++; return count; }"))} }};
struct handle {{
    counted* p;
    handle() : p(0) {{}}
    handle(const handle& o) : p(o.p) {{ {guard} }}
}};
struct cache_entry {{ handle value; u32 key; u16 next, at; }};
struct cache_block {{ cache_entry* base; u32 f_4; }};
struct cache_list {{ u16 first, last, count; }};
struct handle_cache {{
    cache_list used, free;
    cache_block* block;
    u32 table;
    cache_entry* entry(u16 i) {{ return i != 0 ? &block->base[i - 1] : 0; }}
    cache_entry* first() {{ return entry(used.first); }}
    static cache_entry* entry_of(cache_entry* base, u16 i) {{ return i != 0 ? &base[i - 1] : 0; }}
    u16* indices() {{ return {ind}; }}
    u16* slot(u32 i) {{ return indices() + i; }}
    cache_entry* at(u32 i) {{ return entry(*slot(i)); }}
{find}
    cache_entry* lookup(u32 key) {{ {lk} }}
    handle get(u32 key) {{ cache_entry* e = lookup(key); if (e != 0) return e->value; return handle(); }}
}};
struct owner {{ char pad_0[{OFF}]; handle_cache cache; }};
extern "C" handle fn_{os.environ["ADDR"]}(owner* s, u32 key) {{
    {g}
}}
'''

def gen(R): return pad(R,gen0(R))
