import j9; from j9 import *
import re
o=dict(F); F.clear()
LS='struct S; extern "C" { static __attribute__((noinline)) S fn_00b24eac(void* x) { __asm__ volatile ("" : : "r"(x) : "memory"); stub_any(); return *(S*)x; } }\n'
for x in ('00b25918','00b25aa8'):
    for l,s in o[x]:
        s=s.replace('S(void* x) { fn_00b24eac(this, x); }','')
        s=re.sub(r'extern "C" \{ static __attribute__\(\(noinline\)\) void fn_00b24eac.*?\n','',s)
        s=re.sub(r'(struct S \{.*\n)',lambda m:m[1]+LS.replace('struct S; ',''),s,1).replace(', S(x))',', fn_00b24eac(x))')
        F.setdefault(x,[]).append((l,s))
for l,s in o['00af7260']:
    F.setdefault('00af7260',[]).append((l,s.replace('n = m; p = q; }','p = q; n = m; }')))
    F['00af7260'].append((l+'s',s.replace('*q = 0; set(q, 1);','*q = 0; char* a = p; u32 b = n; if (a && b) fn_00b2e380(a, b); p = q; n = 1;')))
for l,s in o['00b25550']:
    if l[2] in '23' or l.endswith('z'):
        for k,(a,b) in enumerate((('',''),('E* e = (E*)','E& r = *((E*)'),)):
            F.setdefault('00b25550',[]).append((l,s))
if __name__=='__main__': main()
