import os,re,itertools
t=open(os.environ['S']+'/u2/h7.py').read()
exec(t[:t.index("def R(a")])
H=F0
F('00ab3594','int h','i','StrGetLinearLeft',['int r; if (s) { %s stub_00ab3540(h); } else r = -1; return r;'%e for e in ('int a = s->m_612; r = s->m_616; if (a - s->m_628 <= r) r = a - s->m_628;','r = s->m_616; if (s->m_612 - s->m_628 <= r) r = s->m_612 - s->m_628;','r = mn(s->m_612 - s->m_628, s->m_616);')]+['if (!s) return -1; int r = s->m_616; if (s->m_612 - s->m_628 <= r) r = s->m_612 - s->m_628; stub_00ab3540(h); return r;'],'int')
H=F0+'static inline int mn(int a, int b) { return a < b ? a : b; }\n#define MN(a,b) ((a) < (b) ? (a) : (b))\n#define MG(a,b) ((a) > (b) ? (b) : (a))\nstatic inline int lin(Fh* s) { return s->m_612 - s->m_628; }\n'
O=[]
for e in ('mn(s->m_612 - s->m_628, s->m_616)','MN(s->m_612 - s->m_628, s->m_616)','MG(s->m_612 - s->m_628, s->m_616)','MN(s->m_616, s->m_612 - s->m_628)','MG(s->m_616, s->m_612 - s->m_628)','mn(s->m_616, s->m_612 - s->m_628)','mn(lin(s), s->m_616)'):
    O+=['int r; if (s) { r = %s; stub_00ab3540(h); } else r = -1; return r;'%e, 'if (s) { int r = %s; stub_00ab3540(h); return r; } return -1;'%e,'int r = s ? %s : -1; if (s) stub_00ab3540(h); return r;'%e]
F('00ab3594','int h','i','StrGetLinearLeft',O,'int')
H=F0+'extern "C" { void fn_00aac798(); void fn_00aac86c(); void fn_00aac6b4(void*); int fn_00ab2c48(int); void fn_00aaeed4(int); void fn_0105b1c8(void*); }\n'
O=[]
for l in ('Fh* s = g_0153d1d0_.m_4; for (int i = 0; i < g_0153d1d0_.m_8; i++, s++)','int i = 0; for (Fh* s = g_0153d1d0_.m_4; i < g_0153d1d0_.m_8; s++, i++)','int i = 0; for (Fh* s = g_0153d1d0_.m_4; i < g_0153d1d0_.m_8; i++, s++)'):
    for b in ('n++; if (o) *o = s->m_0; o++;','if (o) o[n] = s->m_0; n++;','if (o) *o = s->m_0; o++; n++;','if (o) *p = s->m_0; p++; n++;','n++; if (o) *p = s->m_0; p++;'):
        for f in ('int n = 0; fn_00aac798(); ','fn_00aac798(); int n = 0; '):
            O.append(('u32* p = o; ' if '*p' in b else '')+f+l+' { if (s->m_4 != 0 && s->m_7 == 0) { %s } } fn_00aac86c(); return n;'%b)
E('00ab20b0','u32* o','Pj',O,'int')
O=[]
for k in ('for (int k = 0; g_0153d1d0_.m_4[i].m_4 != 0 && k < 3000; k++) fn_00aaeed4(1);','for (int k = 0; s->m_4 != 0 && k < 3000; k++) { fn_00aaeed4(1); s = &g_0153d1d0_.m_4[i]; }','int k = 0; while (g_0153d1d0_.m_4[i].m_4 != 0 && k++ < 3000) fn_00aaeed4(1);','int k = 0; while (g_0153d1d0_.m_4[i].m_4 != 0) { if (k >= 3000) break; k++; fn_00aaeed4(1); }','for (int k = 0; k < 3000 && g_0153d1d0_.m_4[i].m_4 != 0; k++) fn_00aaeed4(1);'):
    for b in ('if (s->m_4 == 0) continue; if (s->m_7 == 0) fn_00ab2c48(i); else { K }','if (s->m_4 == 0) continue; if (s->m_7 != 0) { K } else fn_00ab2c48(i);','if (s->m_4) { if (s->m_7) { K } else { fn_00ab2c48(i); } }','if (s->m_4 == 0) continue; if (s->m_7) { K continue; } fn_00ab2c48(i);'):
        O.append('for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; '+b.replace('K',k)+' }')
E('00ab2db0','','v',O)
