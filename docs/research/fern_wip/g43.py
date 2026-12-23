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
import random,itertools
random.seed(5)
go(0x232384,HX+D2+'struct Msg { u32 a; u32 b; int c; char p[20]; };\nstruct M_ { int z; };\n',V2,'if ({{n < 2||n <= 1}}) return 1; {{u32 x = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); if (!x) return 1; u32 y = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); int z = stub_002313b0(a, n - 2);||u32 x = fn_000769b4(&H_, fn_00041bd0(&a[0]), 0, -1, 0, 0); if (!x) return 1; u32 y = fn_000769b4(&H_, fn_00041bd0(&a[1]), 0, -1, 0, 0); int z = stub_002313b0(&a[2], n - 2);||char* s = fn_00041bd0(a++); n--; u32 x = fn_000769b4(&H_, s, 0, -1, 0, 0); if (!x) return 1; s = fn_00041bd0(a++); n--; u32 y = fn_000769b4(&H_, s, 0, -1, 0, 0); int z = stub_002313b0(a, n);}} Msg m; fn_00275a00(&m); m.a = x; m.b = y; m.c = z; stub_00230230(&m); return 0;',st('002313b0','Value* a, int n')+st('00230230','Msg* m','void'))
R11='struct Rec { int id; int v[9]; int last; };\n'
Z=' '.join('r->v[%d] = 0;'%i for i in range(9))
go(0x44e56c,'extern "C" void fn_0003996c(void*, int, int);\n'+R11+L('M_','0 void* h','1316 u32 n','1320 Rec* recs'),V1,'if (M->n >= 48) { M->n--; fn_0003996c(M->h, 119, 1); return 1; } u32 x = IV(a); {{if (!stub_004498f0(M, x)) { if (M->h) { M->n--; fn_0003996c(M->h, 119, 1); return 1; } }||if (!stub_004498f0(M, x) and M->h) { M->n--; fn_0003996c(M->h, 119, 1); return 1; }}} Rec* r = &M->recs[M->n]; {{r->last = 0; '+Z+'||'+Z+' r->last = 0;||memset(r, 0, 44);||r->id = 0; r->last = 0; '+Z+'}} r->id = x; return 1;',st('004498f0','M_* m, u32 x','bool'))
go(0x1c8bc4,'extern "C" u32* fn_001cf00c(void*);\n'+'struct M_ { char p[2000]; u32 v[5]; {{u8||bool}} on; {{void set(u8 i, u32 c) { v[i] = c; on = 1; }||bool set(u8 i, u32 c) { v[i] = c; on = 1; return true; }}} };\nextern M_* M;\n',V2,'if (n < 4) return 0; M_* m = M; u32 i = IV(a++); {{int||u32}} x = IV(a++); {{int||u32}} y = IV(a++); {{int||u32}} z = IV(a++); u32 c = (x << 24) | (y << 16) | (z << 8); if (i > 4) return 1; u32* p = fn_001cf00c(m); if (p) p[i] = c; else m->set(i, c); return 1;')
