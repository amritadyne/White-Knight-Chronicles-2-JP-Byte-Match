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
RQ='if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; '
MQ=L('M_','28 void* ok','32 Rec* recs','36 int n','40 int cur')
def H4(h,rq,n=1): return ''.join(f'if (!M->{x}) return 0; ' for x in rq.split())+f'void* h = fn_0037a39c(M->{h}, 0); if (!h) return 0; '
IQ='struct It { int id; char p[%d]; };\n'
AL='{{u32 s = {N} * sizeof(It); if ({N}) { {D} = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30({D}, 0, s); } else {D} = 0;||u32 s = {N} * sizeof(It); {D} = (It*)get(h, s); if (s) fn_00bc2f30({D}, 0, s);||if ({N}) { u32 s = {N} * sizeof(It); {D} = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30({D}, 0, s); } else {D} = 0;}}'
def al(n,d): return AL.replace('{N}',n).replace('{D}',d)
MS='struct Msg { u32 a; u32 b; int c; char p[6]; u8 v, x; char q[12]; };\nstruct M_;\nextern "C" void* fn_00275a00(void*);\n'
SS=st('002313b0','Value* a, int n','int').replace('ATT','noinline')+'static __attribute__((noinline)) void stub_00230230(Msg* m) { asm(""); }\n'
SA=''
go(0x496c8c,'extern "C" char* fn_0040b90c(void*);\nstruct B3 { char p[260]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\nstruct S_ { char p[136]; {{int||Any}} v[12]; };\nstruct T_ { char p[128]; S_ s; };\n'.replace('{{int||Any}}','int')+L('M_','8 u8 k'),V1,'if (!M->k) return 1; '+' '.join(f'int x{i} = IV(a++);' for i in range(12))+' {{T_* t = (T_*)fn_0040b90c(B_g.b->b->b->t); if (!t) return 0; S_* s = &t->s;||char* t = fn_0040b90c(B_g.b->b->b->t); if (!t) return 0; S_* s = (S_*)(t + 128);}} {{'+' '.join(f's->v[{i}] = x{i};' for i in range(12))+'||'+' '.join(f's->v[{i}] = x{i};' for i in [11]+list(range(11)))+'}} return 1;')
IFK=lambda k,v:f'if (n > {k}) {{ {v} = IV(a++); k = {k+1}; '
go(0x2318d8,HX+MS.replace('char p[6]; u8 v, x;','int r; u8 w, u, t, v;').replace('char q[12]','char q[8]'),V2,'if (n < 3) return 1; u32 x = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); u32 y = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); int w = IV(a++); int k = 3; {{int v = 0; int u = 0; int t = 0;||int t = 0; int u = 0; int v = 0;}} {{if (n != 3) { v = IV(a++); k = 4; if (n != 4) { u = IV(a++); k = 5; if (n != 5) { t = IV(a++); k = 6; } } }||if (n != 3) { v = IV(a++); k = 4; } if (n > 4) { u = IV(a++); k = 5; } if (n > 5) { t = IV(a++); k = 6; }}} int z = stub_002313b0(a, n - k); Msg m; fn_00275a00(&m); m.a = x; m.b = y; m.c = z; m.w = w; m.v = v; m.u = u; m.t = t; stub_00230230(&m); return 0;'.replace('k = 6; }}}','k = 6; } }}'),SS)
SZ['It']=12
go(0x44e36c,HE+'extern "C" void fn_0003996c(void*, int, int);\nstruct It { int a, b, c; };\nstruct Rec { int a; union { int i; u8 n; }; It* list; };\n'+L('M_','0 void* o','4 u16 k','1308 void* heap','1332 {{u32||int}} cur','1336 Rec* recs').replace('{{u32||int}}','u32'),V1,'if (M->cur >= 64) { M->cur--; fn_0003996c(M->o, 219, 1); return 1; } int id = IV(a); int n = IV(a + 1); if (!n) return 1; {{if (!stub_004499c4(M, id)) { if (M->o) { M->cur--; fn_0003996c(M->o, 219, 1); return 1; } }||if (!stub_004499c4(M, id) and M->o) { M->cur--; fn_0003996c(M->o, 219, 1); return 1; }}} Rec* r = &M->recs[M->cur]; r->list = 0; r->i = 0; r->a = id; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; r->n = n; {{r->list = (It*)get(h, n * 12); if (r->list) fn_00bc2f30(r->list, 0, n * 12);||u32 s = n * 12; if (s) { r->list = (It*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s); } else r->list = 0;}} M->k = 0; return 1;'.replace('return 1; }}}','return 1; } }}'),st('004499c4','M_* m, u32 id','bool'))
go(0x466678,HE+'extern "C" { u32 fn_00bc2f00(char*); void fn_00bc2f10(char*, char*, u32); }\nstruct Rec { char p[24]; u8 q, x, y; u32 f : 1; u32 g : 7; char name[10]; u16 z, v; };\n'+L('M_','0 int state'),V2,'Rec* r = stub_0045e890(M); if (!r) return 0; char* s = fn_00041bd0(a++); int x = IV(a++); int y = IV(a++); int z = IV(a++); int v = 0; if (n > 4) v = IV(a++); {{int||u8||bool}} w = 0; if (n > 5) w = IV(a++); if (M->state != 10) return 1; if (s) { if (fn_00bc2f00(s) < 10) fn_00bc2f10(r->name, s, 10); } r->x = x; r->y = y; r->z = z; r->v = v; r->f = w{{ != 0||}}; return 1;',st('0045e890','M_* m','Rec*'))
