import re
s=open('src/game/resource_caches.cpp').read()
k=s.index('void fn_00bf4844('); H=s[:k]
f=re.search(r'int fn_00bf5274\(.*?\n}\n',s,re.S)[0].replace('00bf5274','00bf9a5c')
def gen(R):
    h=H
    i=h.index('struct resource_ref {'); j=h.index('};\n',i)+3
    n=R(('0','(resource*)0'))
    g0=R(('p != 0','get() != 0','ok()','!empty()','p'))
    ob=R(('p->object','get()->object','p->obj()','get()->obj()','(*p).object'))
    ad=R(('if (C) fn_00032e9c(O);','if (!(C)) return; fn_00032e9c(O);','resource* q = p; if (q != 0) fn_00032e9c(q->object);','if (C) p->add();')).replace('C',g0).replace('O',ob)
    g1=R(('p != 0','get() != 0','ok()','!empty()','p'))
    cl=R(('p = 0;','clear();','set(0);'))
    re_=R(('if (C) { fn_00032f00(O); Z }','if (!(C)) return; fn_00032f00(O); Z','resource* q = p; if (q != 0) { fn_00032f00(q->object); Z }','if (C) { p->drop(); Z }')).replace('C',g1).replace('O',ob).replace('Z',cl)
    st=R(('p = o.p; addref();','p = o.get(); addref();','set(o.p); addref();','assign(o.p);','assign(o.get());','resource* q = o.p; p = q; addref();','p = o.p; if (o.p != 0) addref();'))
    eq=R(('if (this != &o) { release(); S } return *this;','if (this == &o) return *this; release(); S return *this;','if (&o != this) { release(); S } return *this;','copy(o); return *this;')).replace('S',st)
    cp=R(('if (this != &o) { release(); S }','if (this == &o) return; release(); S')).replace('S',st)
    ref=f'''struct resource_ref {{
    resource* p;
    resource* get() const {{ return p; }}
    bool ok() const {{ return p != 0; }}
    bool empty() const {{ return p == 0; }}
    void clear() {{ p = 0; }}
    void set(resource* v) {{ p = v; }}
    void assign(resource* v) {{ p = v; addref(); }}
    resource_ref() : p(0) {{}}
    resource_ref(const resource_ref& o) : p(o.p) {{ addref(); }}
    ~resource_ref() {{ release(); }}
    void addref() {{ {ad} }}
    void release() {{ {re_} }}
    void copy(const resource_ref& o) {{ {cp} }}
    resource_ref& operator=(const resource_ref& o) {{ {eq} }}
}};
'''
    h=h[:i]+ref+h[j:]
    h=h.replace('struct resource {\n    mem_object* object;\n','struct resource {\n    mem_object* object;\n    mem_object* obj() const { return object; }\n    void add() { fn_00032e9c(object); }\n    void drop() { fn_00032f00(object); }\n')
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
