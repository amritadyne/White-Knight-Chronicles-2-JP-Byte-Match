import j9; from j9 import *
import re
o=dict(F); F.clear()
for x,f,fo in (('00b25550','a',52),('00b24724','q',60)):
    for l,s in o[x]:
        if l[2]!='3' or l.endswith('z'): continue
        c='e->%s.asg(fn_00bca9a0(s));'%f
        for k,r in enumerate(('char* s0 = fn_00bca9a0(s); if (s0) e->%s.as2(s0, fn_00bc8710(s0) + 1);','char* s0 = fn_00bca9a0(s); if (s0) { u32 m = fn_00bc8710(s0) + 1; Bf& w = e->%s; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s0); w.set(q, m); } }','char* s0 = fn_00bca9a0(s); if (s0) { u32 m = fn_00bc8710(s0) + 1; Bf* w = (Bf*)((u32)e + OFF); char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s0); w->set(q, m); } }')):
            r=r.replace('%s',f).replace('OFF',str(fo))
            t=s.replace(c,r); assert t!=s
            for so in (0,1):
                if so: t=t.replace('n = m; p = q; }','p = q; n = m; }')
                F.setdefault(x,[]).append((l+str(k)+str(so),t))
                g=t.replace('int f(char* s, int','static inline void sv(float& d, char* s) { d = fn_00bcd260(s); }\nint f(char* s, int')
                g=re.sub(r'e->v\[(\d)\] = fn_00bcd260\((s \+ \d+)\);',r'sv(e->v[\1], \2);',g)
                F[x].append((l+str(k)+str(so)+'v',g))
if __name__=='__main__': main()
