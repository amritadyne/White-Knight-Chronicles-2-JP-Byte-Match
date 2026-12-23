import re,itertools
exec(open('/tmp/claude-0/s/551377546439/scratchpad/p3.py').read().split('for k,u in UP')[0])
W=lambda n,t:open(f'build/try/yv/00bf5754_{n}.cpp','w').write(t)
K='entry_of(base, t[X])->key'
k=lambda x:K.replace('X',x)
sk={
'A':f'u32 i = at + 1; *p = i; for (; i < count; i++) {{ if ({k("i")} != key) break; *p = i + 1; }}',
'B':f'*p = at + 1; for (u32 i = *p; i < count; i++) {{ *p = i; if ({k("i")} != key) return; }} *p = count;',
'C':f'*p = at + 1; for (u32 i = *p; i < count; *p = ++i) if ({k("i")} != key) return;',
'D':f'*p = at + 1; while (*p < count) {{ if ({k("*p")} != key) return; ++*p; }}',
'E':f'*p = at + 1; while (*p < count) {{ if ({k("*p")} != key) return; *p = *p + 1; }}',
'F':f'u32 i = at + 1; while (i < count && {k("i")} == key) i++; *p = i;',
'G':f'for (*p = at + 1; *p < count; ++*p) if ({k("*p")} != key) break;',
'H':f'for (*p = at + 1; *p < count && {k("*p")} == key; ++*p) ;',
'I':f'u32 i; for (i = at + 1; i < count; i++) {{ if ({k("i")} != key) {{ *p = i; return; }} }} *p = i;',
'J':f'u32 i; for (i = at + 1; i < count; ++i) {{ cache_entry* e = entry_of(base, t[i]); if (key != e->key) break; }} *p = i;',
'K':f'u32 i = at; do {{ i++; *p = i; }} while (i < count && {k("i")} == key);',
'L':f'int i; for (i = at + 1; i < (int)count; i++) if ({k("i")} != key) break; *p = i;',
}
ret={
'a':f'u32 p = at + 1; for (; p < count; p++) if ({k("p")} != key) return p; return p;',
'b':f'for (u32 p = at + 1; ; p++) if (p >= count || {k("p")} != key) return p;',
'c':f'u32 p = at + 1; for (u32 i = p; i < count; i++) {{ if ({k("i")} != key) return i; }} return count;',
'd':f'u32 p = at + 1; while (p < count && {k("p")} == key) ++p; return p;',
'e':f'at++; for (; at < count; at++) if ({k("at")} != key) break; return at;',
'f':f'at++; while (at < count) {{ if ({k("at")} != key) return at; at++; }} return at;',
}
fin={'0':f'if (pos < count && {k("pos")} <= key) return pos + 1; return pos;','1':f'if (pos < count && {k("pos")} <= key) {{ pos++; }} return pos;','2':f'if (pos < count) {{ if ({k("pos")} <= key) return pos + 1; }} return pos;','3':f'if (pos < count && under(base, t, pos, key)) pos++; return pos;','4':f'if (pos < count) if (!(key < {k("pos")})) return pos + 1; return pos;'}
H='    static bool under(cache_entry* base, u16* t, u32 i, u32 key) { return entry_of(base, t[i])->key <= key; }\n'
for (a,x),(f,y),init in itertools.product(list(sk.items())+list(ret.items()),fin.items(),(0,1)):
    r=a.islower()
    h=(f'    static u32 nxt(cache_entry* base, u16* t, u32 count, u32 key, u32 at) {{ {x} }}\n' if r else f'    static void nxt(cache_entry* base, u16* t, u32 count, u32 key, u32 at, u32* p) {{ {x} }}\n')
    call='pos = nxt(base, t, count, key, at);' if r else 'nxt(base, t, count, key, at, &pos);'
    if init: b='        if (count == 0) return 0;\n        u32 pos = 0;\n'
    else: b='        u32 pos = 0;\n        if (count == 0) return pos;\n'
    W(a+f+str(init),P.replace('@U@',H+h+'    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {\n'+b+f'        u32 at = find(base, t, count, key, &pos);\n        if (at < count) {call}\n        {y}\n    }}\n'))
