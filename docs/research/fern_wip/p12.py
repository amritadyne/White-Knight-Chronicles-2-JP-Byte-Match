import itertools
s=open('build/try/zf/00bf5754_1307.cpp').read()
W=lambda n,t:open(f'build/try/zh/00bf5754_{n}.cpp','w').write(t)
i=s.rindex('\n',0,s.index('struct span'))+1
j=s.index('    void insert_index('); j2=s.index('\n    }\n',j)+7
P=s[:i]+'@U@'+s[j2:]
k=lambda v:f'entry_of(base, t[{v}])->key'
L=[f'r.pos = r.at + 1; while (r.pos < count && {k("r.pos")} == key) {{ r.at++; r.pos++; }}',f'r.pos = r.at + 1; while (r.pos < count && {k("r.pos")} == key) {{ r.pos++; r.at++; }}',f'r.pos = r.at + 1; for (; r.pos < count; r.at++, r.pos++) if ({k("r.pos")} != key) break;']
L=[f'r.pos = r.at + 1; for (;;) {{ if (!(count > r.pos) || {k("r.pos")} != key) break; r.at++; r.pos++; }}',f'r.pos = r.at + 1; for (;;) {{ if (r.pos >= count || {k("r.pos")} != key) break; r.at++; r.pos++; }}']
F=[f'if (r.pos < count && {k("r.pos")} <= key) r.pos++; return r.pos;',f'if (r.pos < count && {k("r.pos")} <= key) return r.pos + 1; return r.pos;',f'u32 p = r.pos; if (p < count && {k("p")} <= key) p++; return p;']
SH=['''    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {
        span r; r.pos = 0; u32 n = count;
        if (n != 0) { r.at = find(base, t, n, key, &r.pos); if (r.at < count) { @L@ } @F@ }
        return r.pos;
    }
''','''    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {
        span r; r.pos = 0;
        if (count != 0) { r.at = find(base, t, count, key, &r.pos); if (r.at < count) { @L@ } @F@ }
        return r.pos;
    }
''','''    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {
        if (count == 0) return 0;
        span r; r.pos = 0; r.at = find(base, t, count, key, &r.pos); if (r.at < count) { @L@ } @F@
    }
''']
INS='''    void insert_index(cache_entry* e) {
        @A@
        if (@C@) {
            t += pos;
            fn_00bc2ef0(t + 1, t, (@N@ - pos) * 2);
            *t = index(e);
            for (u16 i = pos; @D@; i++, t++) {
                cache_entry* x = entry(*t);
                if (x != 0) x->at = i;
            }
        }
    }
'''
A=[('u32 count = used.count; u16* t = indices(); u32 key = e->key; u32 pos = upper(block->base, t, count, key);','count'),
('u16 count = used.count; u16* t = indices(); u32 pos = upper(block->base, t, count, e->key);','count'),
('u32 pos; u32 count = used.count; u16* t = indices(); pos = upper(block->base, t, count, e->key);','count'),
('u16* t = indices(); u32 pos = upper(block->base, t, used.count, e->key); u32 count = used.count;','count'),
('u16 count = used.count; u16* t = indices(); u32 pos = upper(block->base, t, count, e->key); u32 n = count;','n'),
('u32 count = used.count; u16* t = indices(); u32 pos = upper(block->base, t, count, e->key); u32 n = count;','n'),
('u16 count = used.count; u16* t = indices(); int pos = upper(block->base, t, count, e->key);','count'),
('u16 count = used.count; u16* t = indices(); u32 pos = upper(block->base, t, count, e->key); int n = count;','n')]
CC=['pos <= N','!(pos > N)']
DD=['i <= N','!(N < i)']
n=0
import json;M={}
for l,f,sh,(a,N),c,d in itertools.product(L,F,SH,A,CC,DD):
    U='    struct span { u32 pos, at; };\n'+sh.replace('@L@',l).replace('@F@',f)+INS.replace('@A@',a).replace('@C@',c.replace('N',N)).replace('@D@',d.replace('N',N)).replace('@N@',N)
    W(n,P.replace('@U@',U)); M[n]=(L.index(l),F.index(f),SH.index(sh),a); n+=1
json.dump(M,open('build/try/zh/m.json','w'))
