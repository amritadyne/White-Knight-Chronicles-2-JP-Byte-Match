S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open('build/try/zf/00bf5754_1307.cpp').read(); r=open('src/game/resource_caches.cpp').read()
i=t.index('struct resource { mem_object'); j=t.index('struct cache_entry {')
t=t[:i]+'typedef u32 resource_ref;\nenum { bytes_of_block = 0 };\n'+t[j:]
t=t.replace('00bf5754','00bd4e7c').replace('int fn_00bf5274(cache* s, int group, u32 n, const resource_ref& none, bool grows);\n','').replace('struct resource_ref;','typedef u32 resource_ref;').replace('typedef u32 resource_ref;\nenum','enum').replace('int fn_00be89ac(const void* r);\nvoid fn_00bf2ab8(void* r);\nvoid fn_00032e9c(mem_object* o);\nvoid fn_00032f00(mem_object* o);\n','').replace('struct mem_counts { u32 f_0; u32 count; };\nstruct mem_object { u32 f_0; mem_counts* counts; u8 flags; };\n','').replace('enum { bytes_of_block = 0 };\n','')
a=r.index('    __attribute__((always_inline)) int init('); b=r.index('\n    }\n\n};',a)+7
init=r[a:b].replace('free_entries()','{ if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }')
k=t.index('    void grow(u32 n) {')
t=t[:k]+init+t[k:]
t=t.replace('resource_ref(none)','none').replace('!(u8)fn_00bf5274(this, group, n, none, grows)','!init(group, n, none, grows)')
def out(n,x): open(f'build/try/ic/b{n}.cpp','w').write(x)
out('0',t)
out('1',t.replace('const resource_ref& value, bool grow)','resource_ref value, bool grow)'))
