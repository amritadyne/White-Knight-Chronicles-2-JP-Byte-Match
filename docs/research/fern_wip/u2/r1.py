import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q5.py').read(); T5=t; exec(t[:t.index("V2('00a8023c'")]); t=T5
base=base.replace(ND,ND+NX); H=base
E('00a81310','int h','i',['Fs* s = fs(h, "QueryStatus"); if (s) return stub_00a80090(s, 0, 1); return 0;'],'int')
H=''
O=[]
for ty in ('unsigned short','short'):
  for e in ('((s64)p[5] << 32) | (p[4] << 16) | p[3]','((s64)p[5] << 32) | (s64)(p[4] << 16) | p[3]','((s64)p[5] << 32) | (((s64)p[4] << 16) | p[3])','((s64)p[5] << 32) | (int)(p[4] << 16) | p[3]'):
    O+=['s64 m = %s; '%e+'if ((unsigned)(i - 38) < 24) return a[i]; if ((m >> i) & 1) return a[i]; return g_011bd118_[i];','if (i >= 38 && i <= 61) return a[i]; if (((%s) >> i) & 1) return a[i]; return g_011bd118_[i];'%e]
go('00a83444',['typedef long long s64; extern int g_011bd118_[];\nint f(short* a, int i) { unsigned short* p = (unsigned short*)a; %s }\n// as ._Z1fPsi 00a83444\n'%b for b in O])
PB=ND+NX+INS+'struct Pt : Nd { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp { char z[36]; Pt* m_36; int m_40; char z44[24]; Nd m_68; }; Gp g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);\n'
PB='typedef long long s64;\n'+PB; PBx=PB.replace('Gp g_0','extern Gp g_0')
H=PBx
E('00a841f8','int id, const char* n','iPKc',['if (id >= 0 && id <= g_01534c14_.m_40 - 1) { Pt* s = &g_01534c14_.m_36[id]; if (s->m_12 & 1) return s; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxport.c", 380, "sgxPort%s unknown ID (%d)\\n", n, id); return 0;'],'Pt*')
H=PBx+stub('Pt*','stub_00a841f8','int, const char*')
E('00a84348','int h','i',['Pt* s = stub_00a841f8(h, "GetPlayCurPos"); if (s) return s->m_164 + s->m_168; return -1;','Pt* s = stub_00a841f8(h, "GetPlayCurPos"); s64 r = -1; if (s) r = s->m_164 + s->m_168; return r;'],'s64')
H=PB+'struct Q8 : Nd { int z; void* m_16; short m_20, m_22; };\n'+UL2+stub('void','stub_00a83318','void*, int, int')
E('00a834d0','Q8* s','P2Q8',['if (s->m_16) stub_00a83318(s->m_16, s->m_20, s->m_22); unl(s); ins(s, &g_01534c14_.m_68);'])
H=PBx+'struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; typedef void (*Fn)(Pt*, Cm*); extern const Fn VT0135482c_[]; extern const Fn VT01354888_[];\n'+stub('Pt*','stub_00a841f8','int, const char*')+stub('Pt*','stub_00a982fc','int, const char*')
for a,g,v in (('00a843c4','stub_00a841f8','VT0135482c_'),('00a98484','stub_00a982fc','VT01354888_')):
    E(a,'int h, Cm* q','iP2Cm',['int c = q->m_0; Pt* s = G(h, "Command"); if (s && (unsigned)c <= 21) T[c](s, q);'.replace('G(',g+'(').replace('T[',v+'['),'Pt* s = G(h, "Command"); if (s && (unsigned)q->m_0 < 22) T[q->m_0](s, q);'.replace('G(',g+'(').replace('T[',v+'['),'unsigned c = q->m_0; Pt* s = G(h, "Command"); if (s) { if (c < 22) T[c](s, q); }'.replace('G(',g+'(').replace('T[',v+'[')])
H='typedef long long s64;\n'+ND+NX+'struct Vc : Nd { char z12[42]; signed char m_54; char z55; short m_56[27]; u8 m_110, m_111; char z112[284]; u8 m_396[4]; u8 m_400[4]; u8 m_404[4]; }; struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; struct Vg { char z[16]; char* m_16; char z20[4]; Nd m_24; char z36[20]; u8 m_56[16][6]; }; extern "C" void fn_00a8e368(int, int, int, int);\n'+stub('void','stub_00a859ac','Vg*, Cm*')
for a,x in (('00a862f8','v->m_404[i] = z;'),('00a86358','v->m_400[i] = z;'),('00a863b4','v->m_396[i] = z;'),('00a86414','v->m_110 = i; v->m_111 = z;'),('00a8646c','for (int j = 0; j < v->m_54; j++) { if (v->m_56[j] >= 0) fn_00a8e368(v->m_56[j], 7, i, z); }')):
    E(a,'Vg* g, Cm* q','P2VgP2Cm',['int k = q->m_4; int i = q->m_8; int z = q->m_12; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if (v->m_8 == k) { %s } }'%x,'int k = q->m_4; int i = q->m_8; int z = q->m_12; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if (v->m_8 != k) continue; %s }'%x])
E('00a85e98','Vg* s, Cm* q','P2VgP2Cm',['Cm c; int i = q->m_4 >> 24; c.m_0 = 0; c.m_4 = q->m_4; c.m_8 = ((short*)(s->m_16 + 320))[s->m_56[i][0]]; c.m_12 = s->m_56[i][1]; c.z[0] = q->m_8; c.z[1] = q->m_12; stub_00a859ac(s, &c);'])
