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
SA=''
FV=lambda v:f'fn_00041b94({v})'; SV=lambda v:f'fn_00041bd0({v})'
go(0x497084,HE+'struct T_;\nextern "C" { T_* fn_0040b90c(void*); void fn_0003996c(void*, int, int); void fn_00bc2f10(char*, char*, u32); }\nstruct B3 { char p[260]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\nstruct Pt { u8 on; char p[31]; int v; };\nstruct T_ { char name[32]; int id; Pt a, b; char q[20]; int w; char r[376]; u16 z; };\n'+L('M_','0 void* o','8 u8 k'),V1,'M->k = 0; {{char* s = '+SV('a++')+';||char* s = '+SV('a')+'; a++;||char* s = '+SV('a')+'; Value* b = a + 1; a = b;}} int id = IV(a++); int w = IV(a++); int x = IV(a++); int y = IV(a++); int z = IV(a++); T_* t = fn_0040b90c(B_g.b->b->b->t); if (!t) return 0; if (t->id != id) { fn_0003996c(M->o, 300, 1); return 1; } M->k = 1; t->name[0] = 0; if (s) { fn_00bc2f10(t->name, s, 31); t->name[31] = 0; } if (t->a.on) { if (t->a.v) { t->a.on = 0; t->a.v = x; } } if (t->b.on and t->b.v) { t->b.on = 0; t->b.v = y; } t->w = w; t->z = z; return 1;')
go(0x496c8c,'struct S_;\nstruct T_;\nextern "C" T_* fn_0040b90c(void*);\nstruct B3 { char p[260]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\nstruct S_ { char p[136]; {{int||Any}} v[12]; };\nstruct T_ { char p[128]; S_ s; };\n'.replace('{{int||Any}}','int')+L('M_','8 u8 k'),V1,'int ret = 1; if (M->k) { '+' '.join(f'int x{i} = IV(a++);' for i in range(12))+' {{T_* t = fn_0040b90c(B_g.b->b->b->t); ret = 0; if (t) { S_* s = &t->s;||T_* t = fn_0040b90c(B_g.b->b->b->t); ret = 0; if (t) { S_* s = (S_*)((char*)t + 128);||S_* s = (S_*)fn_0040b90c(B_g.b->b->b->t); ret = 0; if (s) { s = (S_*)((char*)s + 128);}} {{'+' '.join(f's->v[{i}] = x{i};' for i in range(12))+'||'+' '.join(f's->v[{i}] = x{i};' for i in [11]+list(range(11)))+'}} ret = 1; } } return ret;')
