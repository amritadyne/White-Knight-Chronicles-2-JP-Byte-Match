import os,re,itertools
t=open(os.environ['S']+'/u2/h2.py').read()
T2=t; exec(t[:t.index("H=stub('int'")]); t=T2
Hd=t[t.index("Hd='''")+6:t.index("FI=[")-5]
FI='static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }'
H=Hd+FI+'\nstatic inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }\n'
E('00aaa614','int x','i',['dv()->m_272 = x;']); E('00aaa1b4','','v',['return dv()->m_312;'],'void*'); E('00aaa2a8','void* x','Pv',['Dv* d = dv(); void* o = d->m_312; if (x == 0) x = (void*)fn_00ab5f84; d->m_312 = x; return o;','Dv* d = dv(); void* o = d->m_312; if (x) d->m_312 = x; else d->m_312 = (void*)fn_00ab5f84; return o;'],'void*')
H=SN+'struct G1 { u32 z[2]; Sn* m_8; u32 y; Sn* m_16; }; extern G1 g_01538b14_, g_01538a80_;\n#define P(x) ((Sn*)(x))\n'
O=[]
for s0,o0 in itertools.product(['Sn*','u32'],['Sn** o','u32 o']):
    q='P(s)' if s0=='u32' else 's'
    st='*(u32*)o = (u32)s; o += 4;' if o0=='u32 o' else '*o++ = P(s);'
    m='j' if o0=='u32 o' else 'PP2Sn'
    for l in ['for (S0 s = (S0)g_01538b14_.m_8; Q->m_8 >= 0; s = (S0)Q->m_4) { ST n++; } return n;','S0 s = (S0)g_01538b14_.m_8; if (Q->m_8 < 0) return 0; do { ST n++; s = (S0)Q->m_4; } while (Q->m_8 >= 0); return n;','S0 s = (S0)g_01538b14_.m_8; while (1) { if (Q->m_8 < 0) break; ST n++; s = (S0)Q->m_4; } return n;','S0 s = (S0)g_01538b14_.m_8; S0 e; for (e = s; Q->m_8 >= 0; ) { e = s; s = (S0)Q->m_4; E1 n++; } return n;','S0 s = (S0)g_01538b14_.m_8; while (Q->m_8 >= 0) { n++; ST s = (S0)Q->m_4; } return n;']:
        E1='*(u32*)o = (u32)e; o += 4;' if o0=='u32 o' else '*o++ = P(e);'
        O.append(H+'int f(%s) { int n = 0; %s }\n// as ._Z1f%s 00a9c1c4\n'%(o0,l.replace('S0',s0).replace('Q',q).replace('ST',st).replace('E1',E1),m))
go('00a9c1c4',O)
