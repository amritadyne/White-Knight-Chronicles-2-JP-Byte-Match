import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
def stub(sig,name,args): return 'static %s __attribute__((noinline)) %s(%s) { %s }\n'%(sig,name,args,'__asm__ volatile ("" : : : "memory");' if sig=='void' else sig+' r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r;')
H='''typedef long long s64; struct Fh { u32 m_0; u8 m_4, m_5, m_6, m_7; u32 z[3]; int m_20, m_24, m_28; char m_32[528]; s64 m_560; void* m_568; int z572; s64 m_576, m_584; char z592[16]; u32 m_608; char z612[16]; u32 m_628; int m_632; char y[44]; }; struct Gf { u32 a; Fh* m_4; int m_8; }; extern Gf g_0153d1d0_; extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern const char* const g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);
static inline Fh* fh(int h, const char* n) { if (h >= 0 && h <= g_0153d1d0_.m_8 - 1) { Fh* s = &g_0153d1d0_.m_4[h]; if (s->m_4 != 0 && s->m_7 != 1) return s; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\\n", g_014324b0_[0], n, h); return 0; }
'''+stub('void','stub_00ab3540','int')+stub('int','stub_00ab2bcc','Fh*, int')+stub('int','stub_00ab2160','Fh*, void*, int')
def F(a,sig,m,n,bodies,rt='void'): E(a,sig,m,['Fh* s = fh(h, "%s"); '%n+b for b in bodies],rt)
def R(a,n,e,d,rt): F(a,'int h','i',n,['if (s) return %s; return %s;'%(e,d),'return s ? %s : %s;'%(e,d),'%s r = %s; if (s) r = %s; return r;'%(rt,d,e),'if (!s) return %s; return %s;'%(d,e)],rt)
R('00ab33a8','GetOpenPath','s->m_32','0','char*'); R('00ab3470','StrGetPtr','(char*)(s->m_608 + s->m_628)','0','char*'); R('00ab3a60','GetUserData','s->m_568','0','void*'); R('00ab3bec','GetReqCount','s->m_632','-1','int'); R('00ab4ae4','GetCurPos','s->m_560','-1','s64')
W=lambda b:['if (s) { %s }'%b,'if (!s) return; '+b]
F('00ab38cc','int h, u8 v','ih','StrPause',W('s->m_5 = v; stub_00ab3540(h);'))
F('00ab38cc','int h, int v','ii','StrPause',W('s->m_5 = v; stub_00ab3540(h);'))
F('00ab3994','int h, s64 a, s64 b','ixx','StrSetRange',W('s->m_576 = a; s->m_584 = b;')+W('s->m_584 = b; s->m_576 = a;'))
F('00ab3b28','int h, void* a','iPv','SetUserData',W('s->m_568 = a;'))
F('00ab404c','int h, int a','ii','Sync',['if (s) return stub_00ab2bcc(s, a); return 0;','if (!s) return 0; return stub_00ab2bcc(s, a);'],'int')
F('00ab4d58','int h, void* p, int a','iPvi','SetBranch',['if (s) return stub_00ab2160(s, p, a); return 0;','if (!s) return 0; return stub_00ab2160(s, p, a);'],'int')
H='typedef __builtin_va_list va_list;\nextern "C" { int fn_01056944(char*, const char*, va_list); void fn_00ab5b60(const char*, ...); } extern int g_0141c3d0_[]; extern const char* const g_01354990_[];\n'
for a,s in (('00aad7d4','%s *** %s'),('00aad864','%s%s')):
    E(a,'const char* s, ...','PKcz',['char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); if (g_0141c3d0_[0] & 8) fn_00ab5b60("XX", g_01354990_[0], b);'.replace('XX',s),'char b[1024]; va_list v; __builtin_va_start(v, s); fn_01056944(b, s, v); __builtin_va_end(v); if (g_0141c3d0_[0] & 8) fn_00ab5b60("XX", g_01354990_[0], b);'.replace('XX',s)])
H='extern "C" int fn_010568d8(const char*, const char*);\n'
E('00ab51a4','const char* a, const char* b','PKcS0_',['while (*a == *b) { if (*a == 0) return 1; a++; b++; } return *b == 0;','while (*a == *b && *a) { a++; b++; } return *b == 0;','for (; *a == *b; a++, b++) if (*a == 0) break; return *b == 0;','while (*a && *a == *b) { a++; b++; } return *b == 0;'],'bool')
H='struct Tm { u32 a, m_4; u32 m_8; u32 m_12; }; struct Fq { Tm* m_0; u32 m_4, m_8, m_12, m_16, z[2]; int m_28, m_32; };\n'
