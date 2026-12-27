import os,re,itertools
t=open(os.environ['S']+'/u2/h1.py').read()
exec(t[:t.index("H=SN+'extern")])
H=SN+'struct Li { Sn* a; Sn* m_4; int m_8; }; struct G1 { u32 z[2]; Li* m_8; }; extern G1 g_01538b14_;\n#define P(x) ((Sn*)(x))\n'
O=['int n = 0; Sn* s; for (s = (Sn*)g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) { Sn** q = o++; *q = s; n++; } return n;',
'int n = 0; Sn* s; for (s = (Sn*)g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) o[n++] = s; return n;',
'int n = 0; for (Sn* s = (Sn*)g_01538b14_.m_8; ok(s); s = nx(s)) { *o++ = s; n++; } return n;',
'int n = 0; for (Sn* s = (Sn*)g_01538b14_.m_8; ok(s); s = nx(s)) { ad(o, s); n++; } return n;',
'int n = 0; Sn* s = (Sn*)g_01538b14_.m_8; while (ok(s)) { Sn* t = s; s = nx(s); ad(o, t); n++; } return n;',
'int n = 0; Sn* s = (Sn*)g_01538b14_.m_8; goto t; l: *o = s; o++; n++; s = s->m_4; t: if (s->m_8 >= 0) goto l; return n;',
'Sn** b = o; for (Sn* s = (Sn*)g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) *o++ = s; return o - b;',
'int n = 0; Sn** q = o; for (Sn* s = (Sn*)g_01538b14_.m_8; s->m_8 >= 0; s = s->m_4) { *q = s; q++; n++; } return n;',
'int n = 0; Li* s; for (s = g_01538b14_.m_8; s->m_8 >= 0; s = (Li*)s->m_4) { *o++ = (Sn*)s; n++; } return n;',
'int n = 0; void* s; for (s = g_01538b14_.m_8; ((Li*)s)->m_8 >= 0; s = ((Li*)s)->m_4) { *o++ = (Sn*)s; n++; } return n;',
'int n = 0; int s; for (s = (int)g_01538b14_.m_8; ((Li*)s)->m_8 >= 0; s = (int)((Li*)s)->m_4) { *o++ = (Sn*)s; n++; } return n;']
H+='static inline int ok(Sn* s) { return s->m_8 >= 0; }\nstatic inline Sn* nx(Sn* s) { return s->m_4; }\nstatic inline void ad(Sn**& o, Sn* s) { *o++ = s; }\n'
E('00a9c1c4','Sn** o','PP2Sn',O,'int')
H=H.replace('Sn* m_4; int m_8; int m_12;','long long m_xx; int m_12;') 
