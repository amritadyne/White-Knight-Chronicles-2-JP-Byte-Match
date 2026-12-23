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
SZ["It"]=8
HS=lambda v:f'fn_000769b4(&H_, {v}, 0, -1, 0, 0)'
go(0x447aa0,HE+'{{union P3 { struct { int a, b, c; }; int v[3]; };||union P3 { int v[3]; float f[3]; };||struct P3 { union { int v[3]; float f[3]; }; };}}\nstruct Rec { char* a; int b; char* c; char* d; u16 e, f; u8 g, h; int i; P3 p; };\n'+L('M_','0 void* heap','4 int n','8 int cur','12 Rec* recs'),V2,'if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; {{int i = 0; ||}}char* s = '.replace('{{int i = 0; ||}}','')+SV('a++')+'; int b = IV(a++); int g = IV(a++); char* c = '+SV('a++')+'; char* d = '+SV('a++')+'; int e = IV(a++); int f = IV(a++); int h = IV(a++); int i = 0; if (n > 8) i = IV(a++); {{P3 p = { { 0, 0, 0 } };||P3 p; p.v[2] = 0; p.v[0] = 0; p.v[1] = 0;||P3 p; p.v[0] = 0; p.v[1] = 0; p.v[2] = 0;}} if (n > 11) { p.v[0] = IV(a++); p.v[1] = IV(a++); p.v[2] = IV(a++); } Rec* r = &M->recs[M->cur++]; {{r->a = s; r->b = b; r->g = g; r->c = c; r->d = d; r->e = e; r->f = f; r->h = h; r->i = i; r->p = p;||r->a = s; r->b = b; r->c = c; r->d = d; r->e = e; r->f = f; r->g = g; r->h = h; r->i = i; r->p = p;}} return 1;'.replace('0, 0, 0 }','0, 0, 0 }'))
