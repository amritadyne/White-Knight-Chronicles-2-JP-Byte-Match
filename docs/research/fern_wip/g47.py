import re
exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['float']=4; SZ['Col']=12; SZ['C4']=4; SZ['Any1']=1
HE='extern "C" void* fn_0037a3c4(void*, int);\n'
FL='extern "C" float fn_00041b94(Value*);\n'
HX='extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);\nstruct Obj_ { int x; };\nextern Obj_ H_;\n'
TAB='extern "C" int fn_0003f3ec(char*, char*);\n'
F3='extern "C" u32 fn_000343e0(void*, char*, int, int, int);\n'
A2='union A1 { char i; };\n'
def go(a,*x,**k):
  if len(__import__('sys').argv)>1 and '%x'%a not in __import__('sys').argv: return
  go1(a,*x,**k)
SZ['Sub4']=4
S4='struct Sub4 { u8 a, b, c, d; void set(int x, int y, int z, int w) { a = x; b = y; c = z; d = w; } };\n'
RI='int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a); '
SR='struct It { char p[8]; u8 a, b, c; char q[5]; };\n'+L('Rec','48 It* list','52 u16 n','54 u16 cur',size=80)+L('M_','8 bool mode','20 int i1','24 Rec* r1','36 int i2','40 Rec* r2')
bd='if (!r->list) return 1; if (r->cur >= r->n) return 1; r->list[r->cur].a = IV(a++); r->list[r->cur].b = IV(a++); r->list[r->cur].c = IV(a++); return 1;'
D2='extern "C" void* fn_00275a00(void*);\n'
D2='extern "C" void* fn_00275a00(void*);\n'
A5='{{int x = IV(a++);||}} '
OP5='if (n > %d) r->%s = IV(a++); '
# 437b68 / 437cb4
go(0x460810,'struct B8 { u8 v[8]; };\n'+L('Rec','48 B8 b')+'struct Sub { char p[48]; u8 b[8]; void set(const u8* s) { for (int i = 0; i < 8; i++) b[i] = s[i]; } };\n'+L('M_','0 {{int||u32}} state'),V1,'Rec* r = stub_0045e890(M); if (!r) return 0; u8 v[8] = { 0 }; '+''.join('v[%d] = IV(a++); '%i for i in range(8))+'Sub* s = 0; switch (M->state) { case 10: s = (Sub*)r; break; } if (s) {{s->set(v);||for (int i = 0; i < 8; i++) s->b[i] = v[i];}} return 1;',st('0045e890','M_* m','Rec*'))
P='extern "C" u32* fn_001cf00c(void*);\n'+'struct Col { u32 c; };\nstruct M_ { char p[2000]; u32 v[5]; {{u8||bool}} on; void put(u8 i, u32 c) { v[i] = c; on = 1; } };\nextern M_* M;\n'
H='if (n < 4) return 0; M_* m = M; {{int||u32}} i = IV(a++); int x = IV(a++); int y = IV(a++); int z = IV(a++); u32 c = (x << 24) | (y << 16) | (z << 8); '
go(0x1c8bc4,P,V2,H+'if ({{(u32)i > 4||i > 4u||(u32)i >= 5}}) return 1; {{u32* p = fn_001cf00c(m); u32* q = p + i; if (p) { *q = c; return 1; } m->put(i, c); return 1;||u32* p = fn_001cf00c(m); if (p) { *(u32*)(i * 4 + (u32)p) = c; return 1; } m->put(i, c); return 1;||if (u32* p = fn_001cf00c(m)) p[i] = c; else m->put(i, c); return 1;||u32 p = (u32)fn_001cf00c(m); if (p) { ((u32*)p)[i] = c; return 1; } m->put(i, c); return 1;||u32* p = fn_001cf00c(m); u32& q = p[i]; if (p != 0) { q = c; return 1; } m->put(i, c); return 1;}}')
