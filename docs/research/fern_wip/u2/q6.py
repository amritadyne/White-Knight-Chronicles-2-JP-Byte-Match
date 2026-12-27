import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q5.py').read(); T5=t; exec(t[:t.index("V2('00a8023c'")]); t=T5
base=base.replace('struct Gd {','%s struct Gd {'%'').replace(ND,ND+NX)
exec(t[t.index("PO='static"):t.index("V2('00a80a70'")])
LG='if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "empty memory stream slot (%X, %d, %d)\\n", p, a, b); return -1;'
b0=base; 
for ext in ('','extern '):
  base=b0.replace('Gd g_01534b84_;',ext+'Gd g_01534b84_;')
  V2('00a80b10','void* p, int a, int b','Pvii',[x%y for x in ('Bs* s = nxt<Bs>(&g_01534b84_.m_44); if (!s) { '+LG.replace('%','%%')+' } s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; %s unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;','Bs* s = nxt<Bs>(&g_01534b84_.m_44); if (s) { s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; %s unl(s); ins(s, &g_01534b84_.m_28); return s->m_8; } '+LG.replace('%','%%')) for y in ('s->m_32 = 0; s->m_28 = 0;','s->m_28 = 0; s->m_32 = 0;')],'int')
  V2('00a80a70','int i','i',['Bs* s = &g_01534b84_.m_20[i]; %s unl(s); ins(s, &g_01534b84_.m_44);'%q for q in ('while (s->m_32) { Fb* b = s->m_32; s->m_32 = b->m_0; b->m_0 = g_01534b84_.m_16; g_01534b84_.m_16 = b; g_01534b84_.m_12++; }','while (s->m_32) { Fb* b = pop(&s->m_32); push(&g_01534b84_.m_16, b); g_01534b84_.m_12++; }')])
H='extern "C" char* strcpy(char*, const char*); struct S5 { char c[5]; };\n'
SW='switch (c) { case 0: X return 0; case 1: case 7: case 8: **o = 0; return 0; case 2: case 3: case 4: return 4; } return 0;'
SX='switch (c) { case 0: X break; case 1: case 7: case 8: **o = 0; break; case 5: case 6: break; case 2: case 3: case 4: return 4; } return 0;'
SY='switch (c) { case 0: X return 0; case 1: case 7: case 8: **o = 0; return 0; case 5: case 6: return 0; case 2: case 3: case 4: return 4; default: return 0; }'
E('00a7c82c','int a, int b, int c, char** o','iiiPPc',[y.replace('X',x) for y in (SW,SX,SY) for x in ('__builtin_memcpy(*o, "user", 5);','*(S5*)*o = *(const S5*)"user";','{ char* d = *o; d[4] = "user"[4]; d[0] = "user"[0]; }')],'int')
