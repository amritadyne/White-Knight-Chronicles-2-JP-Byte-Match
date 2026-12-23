s=open('build/try/zf/00bf5754_1307.cpp').read()
i=s.rindex('\n',0,s.index('struct span'))+1
j=s.index('    void insert_index('); j2=s.index('\n    }\n',j)+7
fi=s.index('    static u32 find('); fj=s.index('\n    }\n',fi)+7
def find(R):
    f=s[fi:fj]
    if R((0,1)): f=f.replace('cache_entry* e = entry_of(base, t[mid]);','').replace('key == e->key','key == entry_of(base, t[mid])->key').replace('key < e->key','key < entry_of(base, t[mid])->key')
    if R((0,1)): f=f.replace('key == e->key','e->key == key')
    if R((0,1)): f=f.replace('u32* at)','u32& at)').replace('*at = mid','at = mid')
    if R((0,1)): f=f.replace('u32 count, u32 key, u32','const u32& count, u32 key, u32')
    if R((0,1)): f=f.replace('if (key < e->key) {','if (e->key > key) {')
    f=f.replace('mid = lo + ((hi - lo) >> 1);',R(['mid = lo + ((hi - lo) >> 1);','mid = lo + (hi - lo) / 2;','{ u32 half = (hi - lo) >> 1; mid = lo + half; }','{ u32 half = (hi - lo) >> 1; mid = half + lo; }','mid = (int)lo + (int)((hi - lo) >> 1);']))
    f=f.replace('        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n',R(['        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n','        u32 lo = 0;\n        u32 hi = count - 1;\n        int mid = 0;\n','        int mid = 0;\n        u32 lo = 0;\n        u32 hi = count - 1;\n','        int mid = 0;\n        u32 hi = count - 1;\n        u32 lo = 0;\n']))
    if R((0,1,2))==0: f=f.replace('return 0xffff;','return (u16)-1;')
    if R((0,1,2))==0: f=f.replace('int mid = 0;\n        while','int mid;\n        for (mid = 0; ').replace('lo <= hi)','lo <= hi;)') if 'while (lo <= hi)' in f and 0 else f
    return f
k=lambda v,b='base':f'entry_of({b}, t[{v}])->key'
def gen(R):
    global random
    class Z:
        @staticmethod
        def shuffle(l):
            m=list(l)
            for i in range(len(l)): l[i]=m.pop(R(range(len(m))))
    random=Z
    f=find(R); amp='' if 'u32& at)' in f else '&'
    N=R(('count','count','n'))
    lp=R([f'r.pos = r.at + 1; for (;;) {{ if (!({N} > r.pos) || {k("r.pos")} != key) break; r.at++; r.pos++; }}',f'r.pos = r.at + 1; for (;;) {{ if (r.pos >= {N}) break; if ({k("r.pos")} != key) break; r.at++; r.pos++; }}',f'r.pos = r.at + 1; while (r.pos < {N}) {{ if ({k("r.pos")} != key) break; r.at++; r.pos++; }}'])
    fin=R([f'if (r.pos < {N} && {k("r.pos")} <= key) r.pos++;',f'if (r.pos < {N}) {{ if ({k("r.pos")} <= key) r.pos++; }}',f'if ({N} > r.pos && key >= {k("r.pos")}) ++r.pos;',f'if (r.pos < {N}) {{ cache_entry* x = entry_of(base, t[r.pos]); if (x->key <= key) r.pos++; }}'])
    ds=['span r;','r.pos = 0;']; 
    d=R((' '.join(ds)+(' u32 n = count;' if N=='n' else ''),('u32 n = count; ' if N=='n' else '')+' '.join(ds)))
    core=f'r.at = find(base, t, {R((N,"count"))}, key, {amp}r.pos); if (r.at < {R((N,"count"))}) {{ {lp} }} {fin}'
    shape=R((0,1,2,3))
    ps=['cache_entry* base','u16* t','u32 count','u32 key']; ar=['BASE','t','CNT','KEY']
    o=[0,1,2,3]; random.shuffle(o)
    ref=R((0,0,1))
    par=', '.join(ps[q] for q in o); call=', '.join(ar[q] for q in o)
    ret='return r.pos;'
    if shape==0: b=f'{d} if ({N} != 0) {{ {core} }} {ret}'
    elif shape==1: b=f'{d} if ({N} != 0) {{ {core} {ret} }} {ret}'
    elif shape==2: b=f'{d} if ({N} == 0) {ret} {core} {ret}'
    else: b=f'{d} if (count > 0) {{ {core} }} {ret}'
    if ref: 
        b=b.replace(ret,'{ out = r.pos; return; }' if shape in(1,2) else 'out = r.pos;')
        up=f'    static void upper({par}, u32& out) {{ {b} }}\n'
    else: up=f'    static u32 upper({par}) {{ {b} }}\n'
    if R((0,0,1)) and not ref: # member version
        up=f'    u32 upper2(u32 key) {{ u32 count = used.count; u16* t = indices(); cache_entry* base = block->base; {b} }}\n'; mem=1
    else: mem=0
    ct=R(('u32','u32','u16','int'))
    A=[f'{ct} count = used.count;','u16* t = indices();']
    if R((0,1)): A.append('u32 key = e->key;'); K='key'
    else: K='e->key'
    if R((0,1)): A.append('cache_entry* base = block->base;'); BB='base'
    else: BB='block->base'
    random.shuffle(A)
    call=call.replace('BASE',BB).replace('KEY',K).replace('CNT','count')
    if mem: c=f'u32 pos = upper2({K});'
    elif ref: c=f'u32 pos; upper({call}, pos);'
    else: c=f'u32 pos = upper({call});'
    if R((0,0,1)): A=['u32 pos;']+A; c=c.replace('u32 pos = ','pos = ').replace('u32 pos; ','')
    N2=R(('count','count','m')); 
    if N2=='m': c+=f' {R(("u32","u16","int"))} m = count;'
    cnd=R((f'pos <= {N2}',f'{N2} >= pos',f'!(pos > {N2})')); c2=R((f'i <= {N2}',f'{N2} >= i'))
    ear=R((0,0,1))
    mm=R((f'({N2} - pos) * 2',f'({N2} - pos) * sizeof(u16)'))
    tt=R(('t += pos;','t = t + pos;','t = &t[pos];'))
    lpb='cache_entry* x = entry(*t); if (x != 0) x->at = i;'
    work=f'{tt} fn_00bc2ef0(t + 1, t, {mm}); *t = index(e); for (u16 i = pos; {c2}; i++, t++) {{ {lpb} }}'
    ins=f'    void insert_index(cache_entry* e) {{ {" ".join(A)} {c} '+(f'if (!({cnd})) return; {work}' if ear else f'if ({cnd}) {{ {work} }}')+' }\n'
    return s[:fi]+f+s[fj:i]+'    struct span { u32 at, pos; };\n'+up+ins+s[j2:]

def pad(R,s):
    n=R(range(0,480))
    if n==0: return s
    i=s.index('#include "wkc2.h"')+18
    return s[:i]+f"// Stands in for the declarations of the original's headers: their number decides the order of some operands.\ntemplate <int N> struct header_decls : header_decls<N - 1> {{}};\ntemplate <> struct header_decls<0> {{}};\ntemplate struct header_decls<{n}>;\n"+s[i:]
gen_i=gen
def gen(R): return pad(R,gen_i(R))
