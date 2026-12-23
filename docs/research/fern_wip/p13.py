import itertools
s=open('build/try/zf/00bf5754_1307.cpp').read()
W=lambda n,t:open(f'build/try/zi/00bf5754_{n}.cpp','w').write(t)
i=s.rindex('\n',0,s.index('struct span'))+1
j=s.index('    void insert_index('); j2=s.index('\n    }\n',j)+7
P=s[:i]+'@U@'+s[j2:]
k=lambda v:f'entry_of(base, t[{v}])->key'
decls=['u32 pos = 0;','u32 count = used.count;','u16* t = indices();','cache_entry* base = block->base;','u32 key = e->key;']
n=0
def body(PV,AT,ini,fin,extra,LV,NC):
    lp=f'{PV} = {AT} + 1; for (;;) {{ if (!({NC} > {PV}) || {k(PV)} != key) break; {AT}++; {PV}++; }}'
    core=f'if ({NC} != 0) {{ {AT} = find(base, t, {NC}, key, &{PV}); if ({AT} < {NC}) {{ {lp} }} {fin} }}'
    return f'''    void insert_index(cache_entry* e) {{
        {ini}
        {core}{extra}
        if ({LV} <= {NC}) {{
            t += {LV};
            fn_00bc2ef0(t + 1, t, ({NC} - {LV}) * 2);
            *t = index(e);
            for (u16 i = {LV}; i <= {NC}; i++, t++) {{
                cache_entry* x = entry(*t);
                if (x != 0) x->at = i;
            }}
        }}
    }}
'''
for pv,at in (('pos','at'),('r.pos','r.at')):
  fins=[f'if ({pv} < NC && {k(pv)} <= key) {pv}++;',f'if (NC > {pv} && !({k(pv)} > key)) ++{pv};']
  for perm in itertools.permutations(range(3)):
   for f in fins:
    for nc in ('count','r.n','u16'):
     for cp in (0,1):
      if nc=='r.n' and pv=='pos': continue
      NC={'u16':'count'}.get(nc,nc)
      a=['u32 pos = 0; u32 at;' if pv=='pos' else 'span r; r.pos = 0;',f'u32 count = used.count;' if nc=='count' else ('u16 count = used.count;' if nc=='u16' else ''), 'u16* t = indices(); u32 key = e->key; cache_entry* base = block->base;']
      ini=' '.join(a[q] for q in perm)+(' r.n = used.count;' if nc=='r.n' else '')
      ex=f' u32 p = {pv};' if cp else ''
      U='    struct span { u32 at, pos, n; };\n'+body(pv,at,ini,f.replace('NC',NC),ex,'p' if cp else pv,NC)
      W(n,P.replace('@U@',U)); n+=1
print(n)
