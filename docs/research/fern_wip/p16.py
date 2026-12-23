import random
random.seed(3); R=random.choice
s=open('build/try/zj/00bf5754_504.cpp').read()
a=s.index('    static u32 upper('); b=s.index('\n',a)+1; fi=s.index('    static u32 find(')
c0=s.index('    void insert_index('); c1=s.index('\n',c0)+1
k=lambda v:f'entry_of(base, t[{v}])->key'
def gen():
    fin=R([f'u32 p = r.pos; if (p < n && {k("p")} <= key) p++; return p;',f'u32 p = r.pos; if (p < n && {k("p")} <= key) return p + 1; return p;',f'if (n > r.pos && key >= {k("r.pos")}) return r.pos + 1; return r.pos;',
      f'r.at = r.pos; if (r.at < n && {k("r.at")} <= key) r.at++; return r.at;',f'u32 p = r.pos; if (p < n && {k("p")} <= key) ++r.pos; return r.pos;',f'u32 p = r.pos; if (r.pos < n && {k("p")} <= key) p = r.pos + 1; return p;',
      f'return after(base, t, n, r.pos, key);',f'return after(base, t, r.pos, n, key);',f'r.pos = after(base, t, n, r.pos, key); return r.pos;',f'step(base, t, n, r.pos, key); return r.pos;',f'if (n > r.pos && key >= {k("r.pos")}) r.pos += 1; return r.pos;',f'if (n > r.pos) {{ u32 q = {k("r.pos")}; if (q <= key) ++r.pos; }} return r.pos;'])
    if 'p, r.pos, key)' in fin: pass
    af='    static u32 after(cache_entry* base, u16* t, u32 n, u32 p, u32 key) { if (p < n && entry_of(base, t[p])->key <= key) p++; return p; }\n' if R((0,1)) else '    static u32 after(cache_entry* base, u16* t, u32 n, u32 p, u32 key) { return p < n && entry_of(base, t[p])->key <= key ? p + 1 : p; }\n'
    if 'r.pos, n, key)' in fin: af=af.replace('u32 n, u32 p','u32 p, u32 n')
    af+='    static void step(cache_entry* base, u16* t, u32 n, u32& p, u32 key) { if (p < n && entry_of(base, t[p])->key <= key) p++; }\n'
    lp=R(['r.at++; r.pos++;','r.at++; ++r.pos;','++r.pos; ++r.at;'])
    pre=R(['span r; r.pos = 0; u32 n = count;','u32 n = count; span r; r.pos = 0;','span r; u32 n = count; r.pos = 0;'])
    z=R(['if (n == 0) return r.pos;','if (n == 0) return 0;','if (count == 0) return r.pos;'])
    st=R(['struct span { u32 at, pos; };','struct span { u32 pos, at; };'])
    ref=R((0,1))
    ps=['cache_entry* base','u16* t','u32 count','u32 key']; o=[0,1,2,3]; random.shuffle(o)
    body=f'{pre} {z} r.at = find(base, t, n, key, r.pos); if (r.at < n) {{ r.pos = r.at + 1; for (;;) {{ if (!(n > r.pos) || {k("r.pos")} != key) break; {lp} }} }} {fin}'
    u=af+f'    static u32 upper({", ".join(ps[q] for q in o)}) {{ {body} }}\n'
    ar=['block->base','t','count','key']
    A=[R(('u32','u16'))+' count = used.count;','u16* t = indices();','u32 key = e->key;']; random.shuffle(A)
    m=R(('count','m'))
    ins=f'    void insert_index(cache_entry* e) {{ {" ".join(A)} u32 pos = upper({", ".join(ar[q] for q in o)}); '+('u32 m = count; ' if m=='m' else '')+f'if (pos <= {m}) {{ t += pos; fn_00bc2ef0(t + 1, t, ({m} - pos) * 2); *t = index(e); for (u16 i = pos; i <= {m}; i++, t++) {{ cache_entry* x = entry(*t); if (x != 0) x->at = i; }} }} }}\n'
    t=s[:a]+u+ins+s[c1:]
    return t.replace('struct span { u32 at, pos; };',st)
seen=set();n=0
while n<1500:
    t=gen()
    if t in seen: continue
    seen.add(t); open(f'build/try/zl/00bf5754_{n}.cpp','w').write(t); n+=1
