import re,itertools
exec(open('/tmp/claude-0/s/551377546439/scratchpad/p3.py').read().split('for k,u in UP')[0])
W=lambda n,t:open(f'build/try/yw/00bf5754_{n}.cpp','w').write(t)
K='entry_of(base, t[X])->key'
k=lambda x:K.replace('X',x)
sk={
'A':f'do {{ *p = ++at; }} while (at < count && {k("at")} == key);',
'B':f'while (*p = ++at, at < count) if ({k("at")} != key) break;',
'C':f'*p = ++at; while (at < count && {k("at")} == key) *p = ++at;',
'D':f'at++; *p = at; while (at < count) {{ if ({k("at")} != key) return; at++; *p = at; }}',
'E':f'*p = at + 1; at = *p; while (at < count && {k("at")} == key) {{ at++; *p = at; }}',
'F':f'for (;;) {{ *p = ++at; if (at >= count) break; if ({k("at")} != key) break; }}',
'G':f'at++; *p = at; for (; at < count; at++) {{ if ({k("at")} != key) {{ *p = at; return; }} }} *p = at;',
'H':f'at = at + 1; *p = at; for (; at < count; *p = ++at) if ({k("at")} != key) return;',
'I':f'for (*p = at + 1; *p < count && {k("*p")} == key; *p += 1) ;',
'J':f'u32 i = at; for (;;) {{ i++; *p = i; if (i >= count || {k("i")} != key) return; }}',
'K':f'*p = at + 1; for (u32 i = at + 1; i < count; i++, *p = i) if ({k("i")} != key) return;',
'L':f'*p = at + 1; for (at++; at < count; at++, *p = at) if ({k("at")} != key) return;',
}
ret={}
fin={'0':f'if (pos < count && {k("pos")} <= key) return pos + 1; return pos;','5':f'if (pos >= count || {k("pos")} > key) return pos; return pos + 1;','6':f'if (count > pos && {k("pos")} <= key) return pos + 1; return pos;','7':f'return pos < count && {k("pos")} <= key ? pos + 1 : pos;','1':f'if (pos < count && {k("pos")} <= key) {{ pos++; }} return pos;','2':f'if (pos < count) {{ if ({k("pos")} <= key) return pos + 1; }} return pos;','3':f'if (pos < count && under(base, t, pos, key)) pos++; return pos;','4':f'if (pos < count) if (!(key < {k("pos")})) return pos + 1; return pos;'}
H='    static bool under(cache_entry* base, u16* t, u32 i, u32 key) { return entry_of(base, t[i])->key <= key; }\n'
for (a,x),(f,y),init in itertools.product(list(sk.items())+list(ret.items()),fin.items(),(0,1)):
    r=a.islower()
    h=(f'    static u32 nxt(cache_entry* base, u16* t, u32 count, u32 key, u32 at) {{ {x} }}\n' if r else f'    static void nxt(cache_entry* base, u16* t, u32 count, u32 key, u32 at, u32* p) {{ {x} }}\n')
    call='pos = nxt(base, t, count, key, at);' if r else 'nxt(base, t, count, key, at, &pos);'
    if init: b='        if (count == 0) return 0;\n        u32 pos = 0;\n'
    else: b='        u32 pos = 0;\n        if (count == 0) return pos;\n'
    W(a+f+str(init),P.replace('@U@',H+h+'    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) {\n'+b+f'        u32 at = find(base, t, count, key, &pos);\n        if (at < count) {call}\n        {y}\n    }}\n'))
