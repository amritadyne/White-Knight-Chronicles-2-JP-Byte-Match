import j8; from j8 import *
import re
o=dict(F); F.clear()
LS=nt('void','fn_00b24eac','void*, void*')
for x in ('00b25918','00b25aa8'):
    for l,s in o[x]:
        if l[0]!='3' and l[1:2]!='3': continue
        s=s.replace('stub_S','S').replace('S(void*);','S(void* x) { fn_00b24eac(this, x); }')
        s=s.replace('struct S {',LS+'struct S {',1)
        s=s.replace('void* s, void*, H** h, void* x)','void* s, void* x, H** h)').replace('._Z1fPvS_PP1HS_','._Z1fPvS_PP1H')
        F.setdefault(x,[]).append((l,s))
F['00b2446c']=[(l,s.replace('extern "C" void* fn_00bc8b30(u32);','extern "C" { void* fn_00bc8b30(u32); void fn_00bc8190(void*); }')) for l,s in o['00b2446c']]
# string assign styles
DUP='static char* dp(const char* s, u32& m) { if (!s) return 0; int k = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(k, 8); if (!q) return 0; fn_00bc87a0(q, s); m = k; return q; } '
STY={}
sets={'a':'void set(char* q, u32 m) { if (p && n) fn_00b2e380(p, n); n = m; p = q; } ','b':'void set(char* q, u32 m) { rel(); n = m; p = q; } void rel() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); } ','c':'void set(char* q, u32 m) { char* a = p; u32 b = n; if (a && b) fn_00b2e380(a, b); n = m; p = q; } '}
ass={'0':'void asg(const char* s) { u32 m; char* q = dp(s, m); if (q) set(q, m); } ',
'1':'void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } ',
'2':'void asg(const char* s) { if (!s) return; u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return; fn_00bc87a0(q, s); set(q, m); } ',
'3':'void asg(const char* s) { if (s) as2(s, fn_00bc8710(s) + 1); } void as2(const char* s, u32 m) { char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } '}
els={'0':'if (!s) { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { *q = 0; %sset(q, 1); } return; } ','1':''}
for x in ('00b25550','00b24724'):
    for l,s in o[x]:
        if l not in '0123': continue
        for a in sets:
            for b in ass:
                t=re.sub(r'struct Bf \{ u32 n; char\* p; .*?Bf\(\) :',lambda m:'struct Bf { u32 n; char* p; '+DUP+sets[a]+ass[b]+'Bf() :',s,1)
                F.setdefault(x,[]).append((l+a+b,t))
                F[x].append((l+a+b+'z',t.replace('e->a.asg(','Bf* w = &e->a; w->asg(').replace('e->q.asg(','Bf* w = &e->q; w->asg(')))
for l,s in o7['00af7260'][:1] if 'o7' in globals() else []: pass
import j2
from j2 import SET
for a in sets:
    for b in ass:
        for k in range(2):
            B=ass[b].replace('void asg(const char* s) {','void asg(const char* s) { if (!s) { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { *q = 0; set(q, 1); } return; }' ) if k==0 else ass[b]
            body='t->b.asg(s);' if k==0 else 'if (s) t->b.asg(s); else { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { *q = 0; t->b.set(q, 1); } }'
            ad('00af7260','._Z1fP1TPKc','struct T { int z[5]; Bf b; };\nvoid f(T* t, const char* s) { '+body+' }',p=PF.replace('struct Bf { u32 n; char* p; ','struct Bf { u32 n; char* p; '+DUP+sets[a]+B))
if __name__=='__main__': main()
