import re,itertools
s0=open('build/try/yy/00bf5754_vA00.cpp').read()
W=lambda n,t:open(f'build/try/za/00bf5754_{n}.cpp','w').write(t)
i=s0.index('    static bool under('); j=s0.index('    void insert_index('); P=s0[:i]+'@U@'+s0[j:]
K='entry_of(base, t[X])->key'; k=lambda x:K.replace('X',x)
sk={
'A':f'r.pos = r.at + 1; for (r.at = r.pos; r.at < count; r.at++) {{ r.pos = r.at; if ({k("r.at")} != key) break; }} r.pos = r.at;',
'B':f'r.at++; while (r.pos = r.at, r.at < count) {{ if ({k("r.at")} != key) break; r.at++; }}',
'C':f'for (r.at++; (r.pos = r.at) < count; r.at++) if ({k("r.at")} != key) break;',
'D':f'r.pos = r.at + 1; r.at = r.pos; while (r.pos < count && {k("r.at")} == key) {{ r.at++; r.pos = r.at; }}',
'E':f'r.pos = r.at + 1; for (r.at = r.pos; r.at < count; r.at++, r.pos = r.at) if ({k("r.pos")} != key) break;',
'F':f'r.pos = r.at + 1; for (r.at = r.pos; r.pos < count; r.at++, r.pos = r.at) if ({k("r.pos")} != key) break;',
'G':f'r.pos = r.at + 1; for (r.at = r.pos; r.pos < count; r.pos = ++r.at) if ({k("r.pos")} != key) break;',
'H':f'r.pos = r.at + 1; for (r.at = r.pos; r.at < count; r.at++) {{ if ({k("r.at")} != key) break; r.pos = r.at + 1; }}',
'I':f'r.pos = r.at + 1; for (r.at = r.pos; r.at < count; r.at = r.pos) {{ if ({k("r.at")} != key) break; r.pos++; }}',
}
fin={'0':f'if (r.pos < count && {k("r.pos")} <= key) return r.pos + 1; return r.pos;','2':f'if (r.pos >= count) return r.pos; if ({k("r.pos")} > key) return r.pos; return r.pos + 1;','3':f'u32 p = r.pos; if (p < count && {k("p")} <= key) return p + 1; return p;',
'4':f'if (r.pos < count && {k("r.pos")} <= key) r.pos++; return r.pos;','5':f'r.at = r.pos; if (r.at < count && {k("r.at")} <= key) r.at++; return r.at;','6':f'r.at = r.pos; if (r.at < count && {k("r.at")} <= key) return r.at + 1; return r.at;'}
n=0
for (a,x),(f,y),ty in itertools.product(sk.items(),fin.items(),('u32','int')):
    y2=y
    U=f'    struct span {{ u32 at; {ty} pos; }};\n    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {{\n        if (count == 0) return 0;\n        span r; r.pos = 0;\n        r.at = find(base, t, count, key, (u32*)&r.pos);\n        if (r.at < count) {{ {x} }}\n        {y}\n    }}\n'
    W(a+f+ty[0],P.replace('@U@',U))
    U=f'    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {{\n        if (count == 0) return 0;\n        u32 pos = 0; {"int" if ty=="int" else "u16"} at = find(base, t, count, key, &pos);\n        if (at < count) {{ {x.replace("r.pos","pos").replace("r.at","at")} }}\n        {y.replace("r.pos","pos").replace("r.at","at")}\n    }}\n'
    W('z'+a+f+ty[0],P.replace('@U@',U))
    # whole merged into find: returns upper directly from inside
