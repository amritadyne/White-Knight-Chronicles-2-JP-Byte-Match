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
go(0x447aa0,HE+'struct P3 { int v[3]; };\nstruct Rec { char* a; int b; char* c; char* d; u16 e, f; u8 g, h; int i; P3 p; };\n'+L('M_','0 void* heap','4 int n','8 int cur','12 Rec* recs'),V2,'if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; {{int i = 0; ||}}char* s = '.replace('{{int i = 0; ||}}','')+SV('a++')+'; int b = IV(a++); int g = IV(a++); char* c = '+SV('a++')+'; char* d = '+SV('a++')+'; int e = IV(a++); int f = IV(a++); int h = IV(a++); int i = 0; if (n > 8) i = IV(a++); {{P3 p = { { 0 } };||P3 p; p.v[2] = 0; p.v[0] = 0; p.v[1] = 0;||P3 p; p.v[0] = 0; p.v[1] = 0; p.v[2] = 0;}} if (n > 11) { p.v[0] = IV(a++); p.v[1] = IV(a++); p.v[2] = IV(a++); } Rec* r = &M->recs[M->cur++]; {{r->a = s; r->b = b; r->g = g; r->c = c; r->d = d; r->e = e; r->f = f; r->h = h; r->i = i; r->p = p;||r->a = s; r->b = b; r->c = c; r->d = d; r->e = e; r->f = f; r->g = g; r->h = h; r->i = i; r->p = p;}} return 1;'.replace('0, 0, 0 }','0, 0, 0 }'))
go(0x439820,'extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);\nstruct Obj_ { int x; };\nextern Obj_ H_;\n'+HE+'struct It { u32 id; int v; };\nstruct Rec { u32 id; int b; u8 n; It* list; };\n'+L('M_','76 void* heap','80 Rec* recs','88 int cur'),V2,'if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; char* s = '+SV('a++')+'; int b = IV(a++); u8 m = IV(a++); Rec* r = &M->recs[M->cur]; r->id = '+HS('s')+'; r->b = b; r->n = 0; {{int z = m * 8;||int q = m; u32 z = q * 8;||int q = m * 8; u32 z = q;}} r->list = (It*)fn_00031c3c(h, z, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, z); It* p = r->list; {{int i; int k = 3; for (i = 0; i < m and k < n; i++, k += 2) {||int k = 3; int i = 0; for (; i < m and k < n; k += 2, i++) {}} char* t = '.replace('{}} char','{ }} char').replace('i++, k += 2) {||','i++, k += 2) { ||')+SV('a++')+'; int v = IV(a++); p->id = '+HS('t')+'; p->v = v; p++; } r->n = i; M->cur++; return 1;')
go(0x468c74,'extern "C" { u32 fn_000331dc(void*, u32, int); u32 fn_00033138(void*, u32, int); void* fn_004941ac(void*); }\nstruct B3 { char p[40]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\nstruct Rec { char p[12]; u32 a, b; char q[12]; u32 f0 : 25; u32 y : 1; u32 z : 1; u32 f1 : 2; u32 on : 1; u32 f2 : 2; u16 w; };\n'+L('M_','0 int k'),V1,'u32 id = IV(a++); {{u32||int}} x = IV(a++); u32 y = IV(a++); int w = IV(a++); int f = IV(a++); int g = IV(a++); B3* t = B_g.b->b->b; int ret = 0; Rec* r = stub_00468b64(M, id, 1); if (r) { {{r->on = 1; r->a = x; r->b = y; r->w = w; r->y = f != 0; r->z = g != 0;||r->a = x; r->b = y; r->w = w; r->on = 1; r->y = f != 0; r->z = g != 0;}} void* h = fn_004941ac(t->t); r->a = 0; if (x) r->a = fn_000331dc(h, x, 1); r->b = 0; if (y) r->b = fn_00033138(h, y, 1); ret = 1; } return ret;',st('00468b64','M_* m, u32 id, int k','Rec*'))
