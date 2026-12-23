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
go(0x422c48,'struct R24 { char p[8]; u8 v[14]; char q[2]; };\nstruct R12 { char p[8]; u8 n; char q[3]; };\n'+L('M_','44 R24* recs','52 R12* sets','64 int cur','68 int cs'),V1,'if (!stub_00421d20(M)) return 0; R24* r = &M->recs[M->cur]; '+' '.join(f'r->v[{i}] = IV(a++);' for i in range(14))+' {{M->sets[M->cs].n++;||R12* q = &M->sets[M->cs]; q->n++;}} M->cur++; return 1;',st('00421d20','M_* m','bool'))
go(0x497084,HE+'extern "C" { char* fn_0040b90c(void*); void fn_0003996c(void*, int, int); void fn_00bc2f10(char*, char*, u32); }\nstruct B3 { char p[260]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\nstruct Pt { u8 on; char p[31]; int v; };\nstruct T_ { char name[32]; int id; Pt a, b; char q[20]; int w; char r[376]; u16 z; };\n'+L('M_','0 void* o','8 u8 k'),V1,'M->k = 0; char* s = '+SV('a++')+'; int id = IV(a++); int w = IV(a++); int x = IV(a++); int y = IV(a++); int z = IV(a++); T_* t = (T_*)fn_0040b90c(B_g.b->b->b->t); if (!t) return 0; if (t->id != id) { fn_0003996c(M->o, 300, 1); return 1; } M->k = 1; t->name[0] = 0; if (s) { fn_00bc2f10(t->name, s, 31); t->name[31] = 0; } {{if (t->a.on and t->a.v) { t->a.on = 0; t->a.v = x; }||if (t->a.on) { if (t->a.v) { t->a.on = 0; t->a.v = x; } }}} if (t->b.on and t->b.v) { t->b.on = 0; t->b.v = y; } t->w = w; t->z = z; return 1;'.replace('t->a.v = x; } }}}','t->a.v = x; } } }}'))
SZ['It']=8
go(0x49f424,HE+'extern "C" u16 fn_000704cc(long, u32, int);\n'.replace('long, u32','short, {{u32||u16}}').replace('{{u32||u16}}','u32')+'struct It { int a, b; };\nstruct Rec { int z; int a; u8 b, c; u8 n; char q; u16 x, y; u16 h; It* list; };\n'+L('M_','0 int s','4156 u16 k'),V1,'if (!stub_0049d30c(M)) return 0; void* h = fn_0037a39c(stub_0049d4b4(M), 0); int n = IV(a++); int c = IV(a++); int x = IV(a++); int y = IV(a++); int v = IV(a++); int w = IV(a++); Rec* r = &stub_0049d68c(M)[stub_0049d5d4(M)]; r->c = c; r->x = x; r->y = y; r->a = v; r->b = w; r->n = n; u32 s = n * 8; if (s) { r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0; M->k = 0; {{if ((u8)c == 0 || (u8)c != 1) r->h = 0; else r->h = fn_000704cc(x, y, 0);||}} return 1;'.replace('{{if ((u8)c == 0 || (u8)c != 1) r->h = 0; else r->h = fn_000704cc(x, y, 0);||}}','if ((u8)c == 1) r->h = 0; else if (c) r->h = fn_000704cc(x, y, 0);'),st('0049d30c','M_* m','bool')+st('0049d4b4','M_* m','void*')+st('0049d68c','M_* m','Rec*')+st('0049d5d4','M_* m','int'))
