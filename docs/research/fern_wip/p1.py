import re,itertools,json
W=lambda n,t:open(f'build/try/yr/00bf5754_{n}.cpp','w').write(t)
s=open('build/try/yq/00bf5754_57.cpp').read()
def rep(s,a,b):
    assert a in s,a
    return s.replace(a,b)
G='''        u16 old = size;
        if (n < used.count) n = used.count;
'''
C='s->grow(s->size + 1)'
g=[(T,b,c) for T in ('int','u32') for b,c in (
 (G,C),('        u16 old = size;\n        if (used.count > n) n = used.count;\n',C),
 ('        u16 old = size;\n        u32 m = used.count;\n        if (m > n) n = m;\n',C),
 ('        u16 old = size;\n        n = old + 1;\n        if (n < used.count) n = used.count;\n',C),
 ('        u32 old = size;\n        n = old + 1;\n        if (n < used.count) n = used.count;\n',C),
 ('        int old = size;\n        n = old + 1;\n        if (n < used.count) n = used.count;\n',C),
 ('        u16 old = size;\n        n = n > used.count ? n : used.count;\n',C),
 ('        u32 old = size;\n        n = n >= used.count ? n : used.count;\n',C),
 ('        u16 old = size;\n        u32 m = n; if (m < used.count) m = used.count; n = m;\n',C),
 ('        u32 old = size;\n        n = big<u32>(old + 1, used.count);\n',C),
 ('        u32 old = size;\n        n = big2<u32>(old + 1, used.count);\n',C),
 ('        u16 old = size;\n        n = big2<int>(old + 1, used.count);\n',C),
)]
T0='template <class T> static inline T big(T a, T b) { return a < b ? b : a; }\ntemplate <class T> static inline const T& big2(const T& a, const T& b) { return a < b ? b : a; }\nstruct cache {'
for n,(T,b,c) in enumerate(g):
    W(f'g{n}',rep(rep(rep(s,G,b),'void grow(u32 n)',f'void grow({T} n)'),'struct cache {',T0))
a0='            for (pos = at + 1; pos < count; pos++) if (entry_of(base, t[pos])->key != key) break;'
assert a0 in s
A=['            pos = at + 1; for (u32 i = pos; i < count; i++) { pos = i; if (entry_of(base, t[i])->key != key) break; pos = count; }',
'            for (u32 i = at + 1; ; i++) { pos = i; if (i >= count) break; if (entry_of(base, t[i])->key != key) break; }',
'            pos = at; do { ++pos; } while (pos < count && entry_of(base, t[pos])->key == key);',
'            pos = at; while (++pos < count && entry_of(base, t[pos])->key == key) ;',
'            u32 i = at + 1; while (i < count && entry_of(base, t[i])->key == key) i++; pos = i;',
'            skip(base, t, count, key, at + 1, &pos);','            pos = at + 1; skip2(base, t, count, key, &pos);','            for (u32 i = at + 1; pos = i, i < count; i++) if (entry_of(base, t[i])->key != key) break;',
'            pos = at + 1; while (pos < count && same(base, t, pos, key)) pos++;','            pos = at + 1; for (; pos < count; ++pos) if (!same(base, t, pos, key)) break;',
'            u32 i; for (i = at + 1; i < count; i++) if (entry_of(base, t[i])->key != key) break; pos = i;','            for (int i = at + 1; i < count; i++) { pos = i; if (entry_of(base, t[i])->key != key) break; }']
SK='''    static bool same(cache_entry* base, u16* t, u32 i, u32 key) { return entry_of(base, t[i])->key == key; }
    static void skip(cache_entry* base, u16* t, u32 count, u32 key, u32 i, u32* p) { for (; i < count; i++) if (entry_of(base, t[i])->key != key) break; *p = i; }
    static void skip2(cache_entry* base, u16* t, u32 count, u32 key, u32* p) { while (*p < count && entry_of(base, t[*p])->key == key) ++*p; }
'''
k=s.index('    static u32 upper(')
U='if (pos < count && entry_of(base, t[pos])->key <= key) return pos + 1; return pos;'
us=[U,'if (pos < count) { if (entry_of(base, t[pos])->key <= key) return pos + 1; } return pos;','if (pos < count && entry_of(base, t[pos])->key <= key) { pos++; return pos; } return pos;']
for n,a in enumerate(A):
  for m,u in enumerate(us):
    W(f'a{n}{m}',(s[:k]+SK+s[k:]).replace(a0,a).replace(U,u))
