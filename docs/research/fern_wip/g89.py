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
SA='union Any { int i; u32 u; float f; char* s; };\n'
def nw(a,o,rs,sz,isz,off,x='',k='int',lst='if (M->cur > M->n) return 0; '):
  go(a,HE+SA+f'struct It {{ char p[{isz}]; }};\n'+L('Rec',*rs,size=sz)+L('M_',f'0 {k} k',f'{o} void* heap',f'{o+4} {{{{int||u32}}}} n',f'{o+8} {{{{int||u32}}}} cur',f'{o+12} Rec* recs'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; '+lst+'void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur++]; char* s_ = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); '+x+' M->k = 0; return 1;')
AS="u32 s = z * sizeof(It); if (z) { r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;"
for a,o,i in ((0x47a114,216,48),(0x47a2c4,200,48),(0x47a7f8,168,24)): nw(a,o,('0 Any a','4 int b','8 int n','12 It* list'),16,i,0,'r->a.s = s_; r->b = y; r->n = z; {{'+AS+'||'+AS.replace('u32 s = z * sizeof(It); if (z) {','if (z) { u32 s = z * sizeof(It);')+'}}')
go(0x47c1e8,HE+SA+'struct Rec { {{Any a; int b, c;||Any a, b, c;}} char p[84]; };\n'.replace('||Any a, b, c;','||char* a; int b, c;')+L('M_','10 {{u16||u8}} k','20 void* heap','24 int n','28 int cur','32 Rec* recs'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); void* g = fn_0037a3c4(M->heap, 1); if (!h) return 0; if (!g) return 0; char* s = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); {{if (w == 1) { M->k = w; return 1; } M->k = 0; @ return 1;||if (w != 1) { M->k = 0; @ } else M->k = w; return 1;}}'.replace('@','Rec* r = &M->recs[M->cur]; fn_00bc2f30(r, 0, sizeof(Rec)); r->c = z; *(char**)&r->a = s; r->b = y;'))
HB='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '
go(0x479b14,HE+L('Sub','28 int n','32 int* list',size=44)+L('Rec','12 int ok','56 Sub* list',size=128)+L('M_','0 int k','232 void* heap','236 int n','240 int cur','244 Rec* recs'),V2,HB+'if (!fn_0037a3c4(M->heap, 1)) return 0; {{Rec* q = &M->recs[M->cur - 1]; if (!q->ok) return 0; Sub* r = &q->list[M->k - 1];||if (!M->recs[M->cur - 1].ok) return 0; Sub* r = &M->recs[M->cur - 1].list[M->k - 1];}} r->n = n; if (n) { u32 s = n * 4; r->list = (int*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s); u32 m = n; int* p = r->list; for (u32 i = 0; i != m; i++) { *p = IV(a++); p++; } } else r->list = 0; return 1;')
Z='r->f = 0; r->b = 0; r->c = 0; r->d = 0; r->e = 0; r->a = 0;'
go(0x482928,HE+'struct Sub { int a, b, c, d, e, f; };\n'+L('Rec','12 Sub* list',size=16)+L('M_','0 int k','168 void* heap','172 int n','176 int cur','180 Rec* recs'),V2,HB+'{{Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub* r = &q->list[M->k++];||if (!M->recs[M->cur - 1].list) return 0; Sub* r = &M->recs[M->cur - 1].list[M->k++];}} '+Z+' r->a = IV(a++); r->e = IV(a++); r->b = IV(a++); r->c = IV(a++); r->d = IV(a++); if (n > 5) r->f = IV(a++); return 1;')
go(0x479824,HE+SA+'struct It { char p[20]; };\nstruct Rec { {{Any a;||char* a;}} int b, c, d; It* list; };\n'+L('M_','232 void* h2','284 void* heap','288 int n','292 int cur','296 Rec* recs'),V1,'if (M->cur >= M->n) return 0; if (!M->heap) return 0; if (!M->recs) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->h2, 1)) return 0; Rec* r = &M->recs[M->cur]; *(char**)&r->a = fn_00041bd0(&a[0]); r->b = IV(&a[1]); r->c = IV(&a[3]); r->d = 0; {{int||u32}} z = IV(&a[4]); {{r->list = (It*)get(h, z * sizeof(It)); if (r->list) fn_00bc2f30(r->list, 0, z * sizeof(It));||if (z) { u32 s = z * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s); } else r->list = 0;}} M->cur++; return 1;')
go(0x4b14d8,U+'extern "C" u32 fn_0003f3ec(char*, char*);\nstruct Rec { {{int a, b, c, d, e, f;||Any a, b, c, d, e, f;||int a, b; Any c; int d, e, f;}} u32 g; {{bool||u8}} z; };\n'+L('M_','0 int ok','4 Rec* recs','8 int n','12 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int v = IV(a++); int u = IV(a++); char* s = fn_00041bd0(a++); '+' '.join(f'*(int*)&r->{f} = {v};' for f,v in zip('abcdef','xyzwvu'))+' r->g = fn_0003f3ec(s, s); r->z = 0; M->cur++; return 1;')
