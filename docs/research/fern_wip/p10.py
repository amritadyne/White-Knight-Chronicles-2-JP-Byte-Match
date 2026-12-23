import random
random.seed(5)
s=open('build/try/zd/00bf5754_r5.cpp').read()
W=lambda n,t:open(f'build/try/zf/00bf5754_{n}.cpp','w').write(t)
i=s.rindex('\n',0,s.index('struct span'))+1; j=s.index('    void insert_index(')
P=s[:i]+'@U@'+s[j:]
R=random.choice
seen=set()
def gen():
    st=R((0,0,1,2)); 
    pos,at=('r.pos','r.at') if st==0 else ('pos','at')
    N=R(('count','count','n'))
    third=R((0,1)); i='i'
    vs=[pos,at]+([i] if third else [])
    def key(v): return f'entry_of(base, t[{v}])->key'
    a,b=(R(vs),R(vs))
    init=R([f'{pos} = {at} + 1; {at} = {pos};',f'{at}++; {pos} = {at};',f'{pos} = ++{at};',f'{pos} = {at} = {at} + 1;',f'{pos} = {at} + 1;'])
    if third: init+=R([f' {R(("u32","int"))} i = {pos};',f' u32 i = {at};']) if init.count(';')>1 or True else ''
    src=[v for v in vs]
    inc=R(src)
    others=[v for v in vs if v!=inc]
    step=f'{inc}++;' ; tail=''
    pre=''
    for o in others:
        m=R((0,1,2,3))
        if m==0: tail+=f' {o} = {inc};'
        elif m==1: pre+=f' {o} = {inc};'
        elif m==2: tail+=f' {o}++;'
    c,q=R(vs),R(vs)
    cmp1=R((f'{c} < {N}',f'{N} > {c}'))
    form=R((0,1,2,3))
    if form==0: lp=f'while ({cmp1} && {key(q)} == key) {{ {step}{tail} }}' if not pre else f'while ({cmp1}) {{{pre} if ({key(q)} != key) break; {step}{tail} }}'
    elif form==1: lp=f'while ({cmp1}) {{{pre} if ({key(q)} != key) break; {step}{tail} }}'
    elif form==2: lp=f'for (; {cmp1}; {(step+tail).strip(";").replace(";",",")}) {{{pre} if ({key(q)} != key) break; }}'
    else: lp=f'for (;;) {{{pre} if (!({cmp1}) || {key(q)} != key) break; {step}{tail} }}'
    post=R(('',f' {pos} = {R(vs)};',f' {pos} = {inc};'))
    body=f'{init} {lp}{post}'
    f=R([f'if ({pos} < {N} && {key(pos)} <= key) return {pos} + 1; return {pos};',f'u32 p = {pos}; if (p < {N} && {key("p")} <= key) return p + 1; return p;',f'if ({N} <= {pos}) return {pos}; return {key(pos)} <= key ? {pos} + 1 : {pos};',f'if ({N} > {pos} && !(key < {key(pos)})) return {pos} + 1; return {pos};',f'if ({pos} < {N} && {key(pos)} <= key) {pos}++; return {pos};'])
    nd='u32 n = count;' if N=='n' else ''
    d={0:f'{R(("struct span { u32 at, pos; };","struct span { u32 pos, at; };"))}\n',1:'',2:''}[st]
    pr=R(('if (count == 0) return 0;',''))
    decl={0:'span r; r.pos = 0;',1:'u32 pos = 0; u32 at;',2:'u32 at; u32 pos = 0;'}[st]
    order=[nd,decl]; random.shuffle(order)
    wrap='' 
    if pr=='' : wrap=('if (count != 0) {','}')
    u=f'    {d}    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {{\n        {pr} {" ".join(order)}\n        '
    core=f'{at} = find(base, t, {N}, key, &{pos});\n        if ({at} < {N}) {{ {body} }}\n        {f}'
    if pr=='': 
        u+=f'if (count != 0) {{ {core} }} return {pos};\n    }}\n' if '{ u32 p' not in core else core
    else: u+=core+'\n    }\n'
    return u
n=0
while n<1500:
    u=gen()
    if u in seen: continue
    seen.add(u); W(n,P.replace('@U@',u)); n+=1
