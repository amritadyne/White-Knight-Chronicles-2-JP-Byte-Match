import re
S='/tmp/claude-0/s/551377546439/scratchpad/'
H0=open(S+'cc_head2.txt').read()
def head(R):
    h=H0
    def sw(a,*b):
        nonlocal h
        assert a in h,a
        h=h.replace(a,R((a,)+b))
    sw('        u32 lo = 0;\n        u32 hi = count - 1;\n','        u32 hi = count - 1;\n        u32 lo = 0;\n')
    sw('        int mid = 0;\n','')
    if '        int mid = 0;\n' not in h: h=h.replace('            mid = lo',R(('            int mid = lo','            u32 mid = lo')))
    st=R((0,1,2))
    if st==1:
        h=h.replace('u32 find(u32 count, u32 key) {','static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }\n    u32 find(cache_entry* base, u16* t, u32 count, u32 key) {').replace('entry(indices()[mid','entry_of(base, t[mid').replace('find(used.count, key)','find(block->base, indices(), used.count, key)')
    if st==2:
        h=h.replace('u32 find(u32 count, u32 key) {\n','static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }\n    u32 find(u32 count, u32 key) {\n        cache_entry* base = block->base;\n        u16* t = indices();\n').replace('entry(indices()[mid','entry_of(base, t[mid')
    sw('for (; mid > 0; mid--) if (E->key != key) break;'.replace('E',re.search(r'if \((entry\S*\(.*?mid - 1\]\))->key != key',h)[1]),'while (mid > 0 && E->key == key) mid--;'.replace('E',re.search(r'if \((entry\S*\(.*?mid - 1\]\))->key != key',h)[1]))
    sw('if (mid <= 0) break;','if (mid == 0) break;')
    sw('        if (count == 0) return 0xffff;\n','')
    sw('return i < used.count ? at(i) : 0;','if (i < used.count) return at(i);\n        return 0;','if (i >= used.count) return 0;\n        return at(i);')
    sw('return e != 0 ? e->value : 0;','if (e != 0) return e->value;\n        return 0;','if (e == 0) return 0;\n        return e->value;')
    sw('(u16*)((char*)block->base + table)','(u16*)((u32)block->base + table)')
    sw('key == e->key','e->key == key')
    sw('key < e->key','e->key > key')
    if R((0,1)): h=h.replace('u32 fn_000769b4(hasher* h, ','u32 fn_000769b4(u32 h, ').replace('fn_000769b4(&g_hasher, s','fn_000769b4((u32)&g_hasher, s')
    return h
