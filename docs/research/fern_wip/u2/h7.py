import os,re,itertools
t=open(os.environ['S']+'/u2/h6.py').read()
exec(t[:t.index("def F(a")])
exec(t[t.index("def F(a"):t.index("R('00ab33a8'")])
H=H.replace('char y[44];','int z636[5]; s64 m_656; char y[16];').replace('u8 m_4, m_5, m_6, m_7; u32 z[3];','u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; u32 z; int m_16;').replace('char z612[16]; u32 m_628;','int m_612, m_616; char z620[8]; int m_628;').replace('s64 m_560;','s64 m_560;')
F0=H
W=lambda b:['if (s) { %s }'%b,'if (!s) return; '+b]
def R(a,n,e,d,rt): F(a,'int h','i',n,['if (s) return %s; return %s;'%(e,d),'return s ? %s : %s;'%(e,d)],rt)
R('00ab3470','StrGetPtr','(char*)(s->m_628 + s->m_608)','0','char*'); 
H=H.replace('u32 m_608;','char* m_608;');R('00ab3470','StrGetPtr','s->m_608 + s->m_628','0','char*'); H=F0
R('00ab3e44','GetResult','s->m_656','-1','s64'); R('00ab3cb4','GetPath','s->m_32','0','char*'); R('00ab3d7c','GetType','s->m_16','-1','int')
F('00ab3688','int h','i','StrGetLeft',['if (s) { stub_00ab3540(h); return s->m_616; } return -1;','int r = -1; if (s) { stub_00ab3540(h); r = s->m_616; } return r;'],'int')
F('00ab3594','int h','i','StrGetLinearLeft',['int r = -1; if (s) { r = %s; stub_00ab3540(h); } return r;'%e for e in ('s->m_612 - s->m_628 <= s->m_616 ? s->m_612 - s->m_628 : s->m_616','s->m_616 < s->m_612 - s->m_628 ? s->m_616 : s->m_612 - s->m_628')]+['if (s) { int r = s->m_616; if (s->m_612 - s->m_628 <= r) r = s->m_612 - s->m_628; stub_00ab3540(h); return r; } return -1;','if (s) { int r = s->m_612 - s->m_628; if (r > s->m_616) r = s->m_616; stub_00ab3540(h); return r; } return -1;'],'int')
H=F0+'extern "C" { void fn_00ab0ad0(Fh*); void fn_00ab1598(); s64 fn_00ab1598_(Fh*); }\n'
F('00ab4e74','int h','i','Abort',W('s->m_11 = 1; fn_00ab0ad0(s);'))
H=F0+stub('s64','stub_00ab1598','Fh*')
F('00ab4a2c','int h','i','GetEndPos',['if (s) return stub_00ab1598(s); return -1;'],'s64')
E('00ab15b0','Fh* s','P2Fh',['return stub_00ab1598(s) == s->m_560;','return s->m_560 == stub_00ab1598(s);'],'bool')
E('00ab15f8','Fh* s, s64 p','P2Fhx',['if (p < 0) return stub_00ab1598(s); s64 e = stub_00ab1598(s); if (p > e) return e; return p;','if (p < 0) return stub_00ab1598(s); s64 e = stub_00ab1598(s); if (p > e) p = e; return p;','if (p < 0) return stub_00ab1598(s); s64 e = stub_00ab1598(s); return p > e ? e : p;'],'s64')
H=F0+'extern "C" { void fn_00aac798(); void fn_00aac86c(); void fn_00aac6b4(void*); int fn_00ab2c48(int); void fn_00aaeed4(int); void fn_0105b1c8(void*); }\n'
E('00ab20b0','u32* o','Pj',['int n = 0; fn_00aac798(); for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; if (s->m_4 != 0 && s->m_7 == 0) { if (o) o[n] = s->m_0; n++; } } fn_00aac86c(); return n;','int n = 0; fn_00aac798(); for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; if (s->m_4 != 0 && s->m_7 == 0) { n++; if (o) *o = s->m_0; o++; } } fn_00aac86c(); return n;'],'int')
E('00ab2bcc','Fh* s, int w','P2Fhi',['int r; while ((r = s->m_632 > 0) != 0 && w) fn_00aac6b4(&s->z636); return r;','int r = s->m_632 > 0; while (r && w) { fn_00aac6b4(&s->z636); r = s->m_632 > 0; } return r;','int r = s->m_632 > 0; if (r && w) { do { fn_00aac6b4(&s->z636); r = s->m_632 > 0; } while (r); } return r;'],'int')
E('00ab2db0','','v',['for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; if (s->m_4 == 0) continue; if (s->m_7 == 0) { fn_00ab2c48(i); continue; } for (int k = 0; g_0153d1d0_.m_4[i].m_4 != 0 && k < 3000; k++) fn_00aaeed4(1); }','for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; if (s->m_4) { if (s->m_7 == 0) fn_00ab2c48(i); else { int k = 0; while (g_0153d1d0_.m_4[i].m_4 != 0) { fn_00aaeed4(1); if (k++ >= 2999) break; } } } }','for (int i = 0; i < g_0153d1d0_.m_8; i++) { Fh* s = &g_0153d1d0_.m_4[i]; if (s->m_4) { if (s->m_7 == 0) fn_00ab2c48(i); else for (int k = 0; k < 3000; k++) { if (g_0153d1d0_.m_4[i].m_4 == 0) break; fn_00aaeed4(1); } } }'])
H='struct Q8 { int z; int m_32; }; struct Lc { unsigned long long a[1]; Q8 x[3]; Q8 y[3]; unsigned long long m_56; }; struct Lk { int m_0; unsigned long long m_8[3], m_32[3], m_56; }; extern Lk g_0153d178_; extern "C" void fn_0105b1c8(void*);\n'
E('00aae5d8','','v',['if (g_0153d178_.m_0) { fn_0105b1c8(g_0153d178_.m_32); fn_0105b1c8(g_0153d178_.m_8); __builtin_memset(&g_0153d178_, 0, sizeof(g_0153d178_)); }','Lk* p = &g_0153d178_; if (p->m_0) { fn_0105b1c8(p->m_32); fn_0105b1c8(p->m_8); __builtin_memset(p, 0, sizeof(*p)); }'])
