import re
s=open('build/try/ic/b0.cpp').read()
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

P0=open('build/try/ic/b0.cpp').read()
gen_i=gen
def gen(R):
    x=ups(gen_i(R),R)
    def sw(*o):
        nonlocal x
        assert o[0] in x,o[0]
        x=x.replace(o[0],R(o))
    # entry reset
    q=['e->key = 0;','e->value = none;','e->next = 0;','e->at = 0;']; l=[]
    while q: l.append(q.pop(R(range(len(q)))))
    b=' '.join(l)
    f=R((0,1,2,3))
    r='void reset(cache_entry* e) { e->key = 0; e->value = none; e->next = 0; e->at = 0; }'
    assert r in x
    if f==0: x=x.replace(r,'void reset(cache_entry* e) { '+b+' }')
    elif f==1: x=x.replace(r,'void reset(cache_entry* e) { resource_ref n = none; '+b.replace('none','n')+' }')
    elif f==2: x=x.replace(r,'static void clear_entry(cache_entry* e, resource_ref n) { '+b.replace('none','n')+' }\n    void reset(cache_entry* e) { clear_entry(e, none); }')
    else: x=x.replace(r,'static void clear_entry(cache_entry* e, const resource_ref& n) { '+b.replace('none','n')+' }\n    void reset(cache_entry* e) { clear_entry(e, none); }')
    c='for (u32 i = 0; i < size; i++) reset(&base[i]);'; assert c in x
    x=x.replace(c,R((c,'for (u32 i = 0; i < size; i++) reset(base++);','cache_entry* e = base; for (u32 i = 0; i < size; i++, e++) reset(e);','cache_entry* e = base; for (u32 i = 0; size > i; i++) { reset(e); e++; }','cache_entry* e = base; for (u32 i = 0; i < size; i++) reset(e++);')))
    sw('const resource_ref& value, bool grow)','resource_ref value, bool grow)')
    k='    e->key = key;\n    e->value = *v;\n'; assert k in x
    x=x.replace(k,R((k,'    resource_ref nv = *v;\n    e->key = key;\n    e->value = nv;\n','    e->value = *v;\n    e->key = key;\n','    e->set(key, *v);\n','    e->set2(key, *v);\n')))
    x=x.replace('    u32 key;\n    u16 next;\n    u16 at;\n','    u32 key;\n    u16 next;\n    u16 at;\n    void set(u32 k, resource_ref v) { key = k; value = v; }\n    void set2(u32 k, resource_ref v) { value = v; key = k; }\n')
    g=['        group = id;','        none = value;','        grows = grow;']; G='\n'.join(g); assert G in x
    q=list(g); l=[]
    while q: l.append(q.pop(R(range(len(q)))))
    x=x.replace(G,'\n'.join(l))
    sw('            table = 0;\n            free.clear();\n            used.clear();\n','            table = 0;\n            used.clear();\n            free.clear();\n')
    if R((0,1)): x=x.replace('static u32 upper(','static u32 upperq(').replace('u32 count, u32 key)','u16 count, u32 key)') if 0 else x
    m=re.search(r'static (?:u32|void) upper\(([^)]*)\)',x)
    if m: x=x.replace(m[0],m[0].replace('u32 count',R(('u32 count','u16 count','const u16& count'))))
    return x

def ups(x,R):
    if R((0,1,1,1))==0: return x
    i=x.index('    struct span { u32 at, pos; };'); j=x.index('void insert_index(',i); j=x.index('\n',x.index('x->at = i;',j))+1
    amp='' if 'u32& at)' in x else '&'
    fc=R(('u32','u32','u16')); ref=R((0,1)); wh=R(('while (pos < count && K(pos)->key == key) pos++;','for (; pos < count; pos++) if (K(pos)->key != key) break;','while (count > pos) { if (K(pos)->key != key) break; pos++; }','do { if (K(pos)->key != key) break; pos++; } while (pos < count);','for (;;) { if (pos >= count || K(pos)->key != key) break; pos++; }'))
    al=R(('at','r','two')); ini='u32 pos = 0; u32 at = find(base, t, count, key, %spos);'%amp if al!='two' else 'u32 q = 0; u32 at = find(base, t, count, key, %sq); u32 pos = q;'%amp
    if al=='r': ini='u32 at, pos = 0; at = find(base, t, count, key, %spos);'%amp
    last=R(('if (pos < CNT && K(pos)->key <= key) pos++;','if (pos < CNT) { if (K(pos)->key <= key) pos++; }','if (pos < CNT && key >= K(pos)->key) pos++;','if (CNT > pos && !(K(pos)->key > key)) pos++;'))
    where=R((0,1,2)); cz=R((0,1))
    core=ini+' if (at < count) { pos = at + 1; '+wh+' }'
    up='    static u32 upper(cache_entry* base, u16* t, %s count, u32 key) { %s%s%s return pos; }\n'%(fc,'if (count == 0) return 0; ' if cz and where!=2 else '',core,(' '+last.replace('CNT','count')) if where==0 else '')
    cc=R(('u16','u16','u32')); 
    call='upper(block->base, t, %s, key)'%R(('count','used.count'))
    decl=['%s count = used.count;'%cc,'u16* t = indices();','u32 key = e->key;']; l=[]
    while decl: l.append(decl.pop(R(range(len(decl)))))
    b=' '.join(l)+' u32 pos = 0; ' if where==2 or not cz else ' '.join(l)+' '
    lk=last.replace('CNT',R(('count','used.count'))).replace('K(','entry_of(block->base, t[') if 0 else last.replace('CNT',R(('count','used.count')))
    lk=lk.replace('K(pos)','entry(t[pos])') if R((0,1)) else lk.replace('K(pos)','entry_of(block->base, t[pos])')
    if where==2: b+='if (count != 0) { pos = '+call+'; '+lk+' }'
    elif cz: b+='u32 pos = '+call+';'+(' '+lk if where==1 else '')
    else: b+='if (count != 0) { pos = '+call+'; '+(lk if where==1 else '')+' }'
    cn=R(('count','m')); 
    if cn=='m': b+=' u32 m = count;'
    cond=R(('pos <= CN','CN >= pos','!(pos > CN)')).replace('CN',cn)
    work=R(('t += pos;','t = &t[pos];'))+' fn_00bc2ef0(t + 1, t, (%s - pos) * %s); *t = index(e); for (u16 i = pos; %s; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; }'%(cn,R(('2','sizeof(u16)')),R(('i <= CN','CN >= i')).replace('CN',cn))
    b+=' if (%s) { %s }'%(cond,work)
    up=up.replace('K(pos)','entry_of(base, t[pos])')
    return x[:i]+up+'    void insert_index(cache_entry* e) { '+b+' }\n'+x[j:]
