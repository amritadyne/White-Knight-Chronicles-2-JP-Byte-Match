import re,itertools
s0=open('build/try/yy/00bf5754_vA00.cpp').read()
W=lambda n,t:open(f'build/try/zb/00bf5754_{n}.cpp','w').write(t)
i=s0.index('    static bool under('); j=s0.index('    void insert_index('); P=s0[:i]+'@U@'+s0[j:]
K='entry_of(base, t[X])->key'; k=lambda x:K.replace('X',x)
sk={}
I=['r.pos = r.at + 1; r.at = r.pos;','r.at++; r.pos = r.at;','r.pos = r.at + 1; r.at++;']
ST=['r.at++; r.pos = r.at;','r.pos++; r.at = r.pos;','r.pos = r.at + 1; r.at = r.pos;','r.pos = r.at + 1; r.at++;','r.at = r.pos + 1; r.pos = r.at;','r.pos++; r.at++;']
n=0
for a in I:
  for c in ('r.pos','r.at'):
    for q in ('r.pos','r.at'):
      for t in ST:
        for form in (0,1):
          sk['%03d'%n]=(f'{a} while ({c} < count && {k(q)} == key) {{ {t} }}' if form==0 else f'{a} while ({c} < count) {{ if ({k(q)} != key) break; {t} }}'); n+=1
fin={'0':f'if (r.pos < count && {k("r.pos")} <= key) return r.pos + 1; return r.pos;','3':f'u32 p = r.pos; if (p < count && {k("p")} <= key) return p + 1; return p;'}
n=0
for (a,x),(f,y),ty in itertools.product(sk.items(),fin.items(),('u32',)):
    y2=y
    U=f'    struct span {{ u32 at; {ty} pos; }};\n    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {{\n        if (count == 0) return 0;\n        span r; r.pos = 0;\n        r.at = find(base, t, count, key, (u32*)&r.pos);\n        if (r.at < count) {{ {x} }}\n        {y}\n    }}\n'
    W(a+f+ty[0],P.replace('@U@',U))
    continue
    U=f'    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {{\n        if (count == 0) return 0;\n        u32 pos = 0; {"int" if ty=="int" else "u16"} at = find(base, t, count, key, &pos);\n        if (at < count) {{ {x.replace("r.pos","pos").replace("r.at","at")} }}\n        {y.replace("r.pos","pos").replace("r.at","at")}\n    }}\n'
    W('z'+a+f+ty[0],P.replace('@U@',U))
    # whole merged into find: returns upper directly from inside
