import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q4.py').read(); T4=t; pre=t[:t.index("H=base\n")]
i=pre.index("exec(t[t.index(\"B=I("); j=pre.index("UL='static"); pre=pre[:i]+pre[j:]
exec(pre); t=T4
base=base.replace('extern Gd g_01534b84_;','Gd g_01534b84_;'); H=base
V2('00a8023c','Fs* s','P2Fs',['if (s->m_28->m_8) s->m_28->m_8(s->m_20); if (s->m_24 >= 0) fn_00a7a920(s->m_24); s->m_20 = -1; unl(s); ins(s, &g_01534b84_.m_84);'])
E('00a8030c','int h','i',['if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) { if (!s->m_28->m_12) { stub_00a8023c(s); return; } s->m_28->m_12(s->m_20); s->m_17 = 1; } }','if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) { void (*q)(int) = s->m_28->m_12; if (q) { q(s->m_20); s->m_17 = 1; } else stub_00a8023c(s); } }'])
PO='static inline Fb* pop(Fb** l) { Fb* b = *l; if (b) *l = b->m_0; return b; } static inline void push(Fb** l, Fb* b) { b->m_0 = *l; *l = b; }\n'
base=base+PO
V2('00a80a70','int i','i',['Bs* s = &g_01534b84_.m_20[i]; %s unl(s); ins(s, &g_01534b84_.m_44);'%q for q in ('while (s->m_32) { Fb* b = s->m_32; *(void**)&s->m_32 = b->m_0; b->m_0 = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }','Fb* b; while ((b = pop(&s->m_32)) != 0) { push(&g_01534b84_.m_16, b); g_01534b84_.m_12++; }','while (s->m_32) { Fb* b = s->m_32; s->m_32 = *(Fb**)b; *(Fb**)b = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }','while (s->m_32) { Fb* b = pop(&s->m_32); push(&g_01534b84_.m_16, b); g_01534b84_.m_12++; }')])
E('00a80fa4','int h','i',['Fs* s = fs(h, "GetData"); if (!s) return 0; if (!s->m_28->m_32) return 0; return s->m_28->m_32(s->m_20);','Fs* s = fs(h, "GetData"); if (!s || !s->m_28->m_32) return 0; return s->m_28->m_32(s->m_20);','Fs* s = fs(h, "GetData"); return s && s->m_28->m_32 ? s->m_28->m_32(s->m_20) : 0;','Fs* s = fs(h, "GetData"); void* r; if (s && s->m_28->m_32) r = s->m_28->m_32(s->m_20); else r = 0; return r;'],'void*')
base=base.replace('int z24; Nd m_28;','int z24; Nd m_28;')
LG='if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "%s", p, a, b); return -1;'
import subprocess
o=subprocess.run(['python3',S+'/hd.py','00a80b10'],capture_output=True,text=True).stdout
fm=re.search(r'lwz r6="([^"]*)"',o,re.S).group(1).replace('\n','\\n'); lg='01431570' if '=01431570' in o else re.findall(r'=(01431\w+)',o)
print(fm,lg)
base2=base
for lgx in ('g_01431570_','g_0143156c_'):
  for nr in ('noret',''):
    V2('00a80b10','void* p, int a, int b','Pvii',['Bs* s = (Bs*)g_01534b84_.m_44.m_4; if (s->m_8 < 0) { %s } s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; s->m_32 = 0; s->m_28 = 0; unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;'%(LG%fm).replace('g_01431570_',lgx)],'int')
    break
H=ND+NX+'struct Ns : Nd { int z[3]; int m_24; }; struct Gn { int a; Nd m_4; }; extern Gn g_01534ab0_;\n'
for a,m in (('00a7d23c','m_24'),('00a7d2c4','m_8')): E(a,'int* p','Pi',['int n = 0; for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; s = nxt<Ns>(s), n++) { if (p) p[n] = s->%s; } return n;'%m,'int n = 0; for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; s = nxt<Ns>(s), n++, p++) { if (p) *p = s->%s; } return n;'%m,'int n = 0; for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; n++, s = nxt<Ns>(s)) { if (p) p[n] = s->%s; } return n;'%m],'int')
H='extern "C" char* strcpy(char*, const char*);\n'
SW='switch (c) { case 0: X return 0; case 1: case 7: case 8: **o = 0; return 0; case 5: case 6: return 0; } return 4;'
SX='switch (c) { case 1: case 7: case 8: **o = 0; return 0; case 0: X return 0; case 5: case 6: return 0; default: return 4; }'
SY='switch (c) { case 0: X return 0; case 5: case 6: return 0; case 1: case 7: case 8: **o = 0; return 0; default: return 4; }'
E('00a7c82c','int a, int b, int c, char** o','iiiPPc',[y.replace('X',x) for y in (SW,SX,SY) for x in ('__builtin_memcpy(*o, "user", 5);','__builtin_strcpy(*o, "user");','__builtin_memcpy(*o, "user", sizeof("user"));')],'int')
