import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q3.py').read(); T3=t; exec(t[:t.index("B=I('fn_00a8e368")]); t=T3
A=I('if (c || X != a) fn_00a8e368(X, 3, 0, 0); fn_00a88434(X); X = -1;')
exec(t[t.index("B=I('fn_00a8e368"):t.index("H=ND+'struct Dv")])
UL='static inline void unl(Nd* s) { Nd* p = s->m_0; if (s != p) { p->m_4 = s->m_4; s->m_4->m_0 = p; s->m_4 = s; s->m_0 = s; } }\n'
UL2='static inline void unl(Nd* s) { if (s != s->m_0) { s->m_0->m_4 = s->m_4; s->m_4->m_0 = s->m_0; s->m_4 = s; s->m_0 = s; } }\n'
INS='static inline void ins(Nd* s, Nd* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }\n'
VT='struct Vt { void* m_0; void* m_4; void (*m_8)(int); void (*m_12)(int); void (*m_16)(int, int); int (*m_20)(int, int); void (*m_24)(int, void*, int); int (*m_28)(int); void* (*m_32)(int); void (*m_36)(int, int); };\n'
FS=VT+'struct Fs : Nd { int m_12; u8 m_16, m_17; int m_20, m_24; Vt* m_28; }; struct Fb { Fb* m_0; int m_4, m_8; short m_12, m_14; }; struct Bs : Nd { int m_12; u32 m_16; int m_20, m_24, m_28; Fb* m_32; }; struct Gd { int z[3]; int m_12; Fb* m_16; Bs* m_20; int z24; Nd m_28; int z40; Nd m_44; int z56; Fs* m_60; int m_64; Nd m_68; int z80; Nd m_84; }; extern Gd g_01534b84_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { void fn_00a7a920(int); int fn_00aa5d44(u32, const char*, int, const char*, ...); }\n'
GF='static inline Fs* fs(int h, const char* n) { if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "\'sgxFileStr%s\' unknown file stream ID (%d)\\n", n, h); return 0; }\n'
base=ND+FS+GF+stub('int','stub_00a80090','Fs*, int, int')+stub('void','stub_00a8023c','Fs*')
def V2(a,sig,m,bodies,rt='void'): go(a,[base+u+i+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies for u in (UL,UL2) for i in (INS,)])
H=base
E('00a80090','Fs* s, int a, int b','P2Fsii',['if (s->m_28->m_20) { int r = s->m_28->m_20(s->m_20, a); if (r != -1) b = r; } return b;'],'int')
V2('00a8023c','Fs* s','P2Fs',['if (s->m_28->m_8) s->m_28->m_8(s->m_20); if (s->m_24 >= 0) fn_00a7a920(s->m_24); s->m_20 = -1; unl(s); ins(s, &g_01534b84_.m_84);'])
E('00a8030c','int h','i',['if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) { if (s->m_28->m_12) { s->m_28->m_12(s->m_20); s->m_17 = 1; } else stub_00a8023c(s); } }','if (h < 0 || h > g_01534b84_.m_64 - 1) return; Fs* s = &g_01534b84_.m_60[h]; if (!s->m_16) return; if (s->m_28->m_12) { s->m_28->m_12(s->m_20); s->m_17 = 1; } else stub_00a8023c(s);'])
V2('00a80a70','int i','i',['Bs* s = &g_01534b84_.m_20[i]; while (s->m_32) { Fb* b = s->m_32; s->m_32 = b->m_0; b->m_0 = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; } unl(s); ins(s, &g_01534b84_.m_44);'])
E('00a7ffd8','Bs* s, int n','P2Bsi',['for (Fb* b = s->m_32; b; b = b->m_0) { if (b->m_14 != 0 && b->m_12 >= b->m_14) continue; if (b->m_4 >= s->m_28 && b->m_4 <= s->m_28 + n) return b; } return 0;','for (Fb* b = s->m_32; b; b = b->m_0) { if (b->m_14 == 0 || b->m_12 < b->m_14) { if (b->m_4 >= s->m_28 && s->m_28 + n >= b->m_4) return b; } } return 0;'],'Fb*')
E('00a80ec0','int h, int a','ii',['Fs* s = fs(h, "IncData"); if (s) { if (s->m_28->m_36) s->m_28->m_36(s->m_20, a); }'])
E('00a813d0','int h, int a','ii',['Fs* s = fs(h, "Pause"); if (s) { if (s->m_28->m_16) s->m_28->m_16(s->m_20, a); }'])
E('00a80fa4','int h','i',['Fs* s = fs(h, "GetData"); if (s) { if (s->m_28->m_32) return s->m_28->m_32(s->m_20); } return 0;'],'void*')
E('00a81078','int h','i',['Fs* s = fs(h, "GetLeft"); if (s) { if (s->m_28->m_28) return s->m_28->m_28(s->m_20); return 0; } return -1;','Fs* s = fs(h, "GetLeft"); if (!s) return -1; if (s->m_28->m_28) return s->m_28->m_28(s->m_20); return 0;'],'int')
E('00a81164','int h, void* p, int a','iPvi',['Fs* s = fs(h, "SetBranch"); if (s) { if (s->m_28->m_24) s->m_28->m_24(s->m_20, p, a); }'])
E('00a81250','int h','i',['Fs* s = fs(h, "QueryStatus"); if (s) return stub_00a80090(s, 1, 0); return 0;','Fs* s = fs(h, "QueryStatus"); if (!s) return 0; return stub_00a80090(s, 1, 0);'],'int')
H=ND+NX+'struct Ns : Nd { int z[3]; int m_24; }; struct Gn { int a; Nd m_4; int z16[12]; struct E48 { char z[148]; }* m_64; int m_68; }; extern Gn g_01534ab0_; typedef __builtin_va_list va_list; extern "C" int fn_01056944(char*, const char*, va_list);\n'+stub('int','stub_00a7dc24','int, const char*, void*')
L='for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; s = nxt<Ns>(s)) { '
for a,m in (('00a7d23c','m_24'),('00a7d2c4','m_8')): E(a,'int* p','Pi',['int n = 0; '+L+'if (p) p[n] = s->%s; n++; } return n;'%m,'int n = 0; '+L+'if (p) *p = s->%s; n++; p++; } return n;'%m,'int n = 0; '+L+'if (p) *p++ = s->%s; n++; } return n;'%m],'int')
E('00a7dd18','int a, const char* s, int k, ...','iPKciz',['char b[N]; va_list v; __builtin_va_start(v, k); fn_01056944(b, s, v); void* p = 0; if (k >= 0 && k < g_01534ab0_.m_68) p = &g_01534ab0_.m_64[k]; return stub_00a7dc24(a, b, p);'.replace('N',n) for n in ('256','264')],'int')
H='extern "C" char* strcpy(char*, const char*);\n'
E('00a7c82c','int a, int b, int c, char** o','iiiPPc',['switch (c) { case 0: strcpy(*o, "user"); return 0; case 1: case 7: case 8: **o = 0; return 0; case 5: case 6: return 0; } return 4;','switch (c) { case 0: strcpy(*o, "user"); break; case 1: case 7: case 8: **o = 0; break; case 5: case 6: break; default: return 4; } return 0;'],'int')
