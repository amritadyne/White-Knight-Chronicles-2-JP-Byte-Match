import re
s=open('src/game/resource_caches.cpp').read()
k=s.index('void fn_00bf4844('); H=s[:k]
f=re.search(r'int fn_00bf5274\(.*?\n}\n',s,re.S)[0].replace('00bf5274','00bf9a5c')
def gen(R):
    h=H
    def sw(a,*b):
        nonlocal h
        assert a in h,a
        h=h.replace(a,R((a,)+b))
    sw('        u16 a = index(first);\n        u16 z = index(e);\n        free.first = a;\n        free.count = n;\n        free.last = z;\n',
       '        u16 a = index(first);\n        u16 z = index(e);\n        free.count = n;\n        free.first = a;\n        free.last = z;\n',
       '        u16 a = index(first);\n        free.count = n;\n        free.first = a;\n        free.last = index(e);\n','        free.first = index(first);\n        free.last = index(e);\n        free.count = n;\n')
    sw('        cache_entry* first = block->base;\n        cache_entry* e = first;\n','        cache_entry* e = block->base;\n        cache_entry* first = e;\n','        cache_entry *e, *first;\n        first = e = block->base;\n')
    sw('for (int i = 0; i < size - 1; i++) {','for (int i = 0; size - 1 > i; i++) {','int i;\n        for (i = 0; i < size - 1; ++i) {','int i = 0;\n        while (i < size - 1) {\n            i++;')
    sw('            for (u32','            for (u32') if 0 else None
    sw('for (u32 i = 0; i < size; i++) reset(&base[i]);','for (u32 i = 0; i < size; i++, base++) reset(base);','{ cache_entry* p = base; for (u32 i = 0; i < size; i++, p++) reset(p); }','for (u32 j = 0; size > j; j++) reset(&base[j]);')
    sw('            (e - 1)->next = index(e);','            e[-1].next = index(e);','            cache_entry* p = e - 1;\n            p->next = index(e);')
    sw('            reset(e);\n            e++;\n','            reset(e++);\n')
    sw('        u32 all = bytes;\n        if (fn_0002b45c(id)->kind == 1) all += 8;','        u32 all = bytes + (fn_0002b45c(id)->kind == 1 ? 8 : 0);','        bool tail = fn_0002b45c(id)->kind == 1;\n        u32 all = bytes;\n        if (tail) all += 8;')
    sw('    void reset(cache_entry* e) {\n        e->key = 0;\n        e->value = none;\n','    void reset(cache_entry* e) {\n        e->key = 0;\n        if (&e->value != &none) {\n            e->value.release();\n            e->value.p = none.p;\n            e->value.addref();\n        }\n')
    sw('            u32 at = ','            u32 at = ') if 0 else None
    sw('            free_entries();','            if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1);') if 0 else None
    sw('        void* m = fn_0002b9a0(mem_pool(id), all, 0);\n        if (m == 0) return 0;','        void* m = fn_0002b9a0(mem_pool(id), all, 0);\n        if (!m) return 0;')
    sw('    __attribute__((always_inline)) int init','    __attribute__((always_inline)) bool init')
    return h+f+'}\n'
