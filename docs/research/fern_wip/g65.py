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
X4=((0x476d84,320,12,20,24),(0x476efc,320,10,16,40),(0x478618,128,12,20,24),(0x478790,128,10,16,40))
def f4(a,o,m,l,sz,b):
  R=L('Rec',f'{m} u16 n',f'{l} It* list',size=28)
  MM=L('M_',f'{o} void* heap',f'{o+4} int n',f'{o+8} int cur',f'{o+12} Rec* recs')
  go(a,HE+IQ%(sz-4)+R+MM,V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; {{Rec* r = &M->recs[M->cur]; void* h = fn_0037a39c(M->heap, 0);||Rec* l = M->recs; int k = M->cur; void* h = fn_0037a39c(M->heap, 0); Rec* r = &l[k];}} if (!h) return 0; r->n = 0; r->list = 0; u32 s = n * sizeof(It); if (s) { r->list = (It*)fn_00031c3c(h, s, 16, 0); if (r->list) { fn_00bc2f30(r->list, 0, s); r->n = n; '+b+' } } return 1;')
LP='{{for (int i = 0; i != n; i++, a++) r->list[i].id = IV(a);||It* p = r->list; for (int i = 0; i != n; i++) { p->id = IV(a); a++; p++; }||It* p = r->list; for (int i = 0; i != n; i++) { int v = IV(a); a = a + 1; p->id = v; p++; }||for (int i = 0; i != n; i++) r->list[i].id = IV(&a[i]);||It* p = r->list; for (int i = 0; n != i; i++, a++, p++) p->id = IV(a);||u32 m = n; It* p = r->list; for (u32 i = 0; i != m; i++, a++, p++) p->id = IV(a);||u32 m = n; It* p = r->list; for (u32 i = 0; i != m; i++) { p->id = IV(a++); p++; }}}'.replace('p++; }}}','p++; } }}')
f4(*X4[0],LP)
go(0x478a48,HE+L('Rec','34 u16 n','36 u16* list',size=40)+L('M_','112 void* heap','116 int n','120 int cur','124 Rec* recs'),V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &M->recs[M->cur]; r->n = 0; r->list = 0; if (n) { r->n = n; u32 s = n * 2; r->list = (u16*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); '+LP.replace('.id','').replace('p->id','*p').replace('It*','u16*')+' } return 1;')
go(0x4622b0,L('Rec','8 u8 a','9 u8 b','10 u16 c','24 u8 d')+L('M_','0 int state'),V2,'if (!stub_0045e48c(M)) return 0; Rec* r = stub_0045e890(M); if (!r) return 0; int x = IV(a++); int y = IV(a++); int c = 0; if (n > 2) c = IV(a++); int d{{; if (n > 3) { d = 0; if (M->state == 10) { d = c; c = IV(a++); } } else d = c;|| = c; if (n > 3) { d = 0; if (M->state == 10) { d = c; c = IV(a++); } }}} r->a = x; r->b = y; if (M->state == 10) r->d = d; r->c = c; return 1;'.replace('} }}} r','} } }} r'),st('0045e48c','M_* m','bool')+st('0045e890','M_* m','Rec*'))
Z10=' '.join('v[%d] = 0;'%i for i in range(10))
go(0x444dcc,'struct It { int v[10]; int z; {{void clr() { '+Z10+' z = 0; }||void clr() { z = 0; '+Z10+' }}} };\nstruct Rec { It* list; int a; u16 b, c; };\n'.replace(' }}} };',' } }} };')+L('M_','16 int ok','20 u32 n','26 u16 cur','28 Rec* recs','84 {{int||u16}} k'),V1,'{{M_* m = M; ||}}if (!stub_00442f2c(M)) return 0; if (M->cur >= M->n) return 0; if (!M->ok) return 0; Rec* r = &M->recs[M->cur]; if (!r) return 0; It* p = &r->list[M->k]; if (!p) return 0; p->clr(); p->z = IV(a++); for (int i = 0; i < 10; i++) p->v[i] = IV(a++); M->k++; return 1;',st('00442f2c','M_* m','bool'))
go(0x45cfc0,'struct Rec { u8 a, b, c; int d; };\n'+L('M_','0 int ok','4 Rec* recs','8 int n','12 int cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = 0; if (n > 2) z = IV(a++); {{int w = 0; if (n > 3) w = IV(a++) != 0;||bool w = 0; if (n > 3) w = IV(a++) != 0;}} {{r->a = x; r->d = y; r->b = z; r->c = w;||r->a = x; r->b = z; r->d = y; r->c = w;||r->a = x; r->b = z; r->c = w; r->d = y;}} M->cur++; return 1;')
go(0x479cc8,HE+L('Sub','16 char* a','20 char* b','24 char* c',size=44)+L('Rec','12 int ok','56 Sub* list',size=128)+L('M_','0 int k','232 void* heap','236 int n','240 int cur','244 Rec* recs'),V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a39c(M->heap, 0)) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; if (!M->recs[M->cur - 1].ok) return 0; Sub* r = &M->recs[M->cur - 1].list[M->k - 1]; {{char* s = fn_00041bd0(a++); char* t = fn_00041bd0(a++);||char* s = fn_00041bd0(a); char* t = fn_00041bd0(a + 1); a += 2;||char* s = fn_00041bd0(&a[0]); char* t = fn_00041bd0(&a[1]);}} {{char* u = 0; if (n == 3) u = fn_00041bd0(AA); r->a = s; r->b = t; r->c = u;||char* u = n == 3 ? fn_00041bd0(AA) : 0; r->a = s; r->b = t; r->c = u;||char* u; if (n == 3) u = fn_00041bd0(AA); else u = 0; r->c = u; r->a = s; r->b = t;}} return 1;'.replace('AA','a')) 
go(0x4b2864,HE+'struct P { int a; u8 b; };\n'+L('It','60 P v[11]',size=148)+L('Rec','28 u16 n','32 It* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; if (!r->list) return 0; if (!r->n) return 0; {{It* l = r->list; int k = M->k; int n = IV(a++); It* p = &l[k - 1];||It* l = r->list; int k = M->k - 1; int n = IV(a++); It* p = &l[k];||It* p = &r->list[M->k]; int n = IV(a++); p--;}} for (int i = 0; i != n; i++) { int x = IV(a++); int y = IV(a++); p->v[i].a = x; p->v[i].b = y; } return 1;')
go(0x4b26ec,HE+U+'struct Rec { int a, b, c, d; u16 e; };\n'+L('M_','8 void* heap','24 int ok','28 int n','32 int cur','36 Rec* recs'),V1,'if (M->recs && M->n && M->ok && fn_0037a3c4(M->heap, 1)) { Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = IV(a++); {{r->a = x; r->b = y; r->c = z; r->d = w; r->e = u;||r->e = u; r->a = x; r->b = y; r->c = z; r->d = w;||r->c = z; r->a = x; r->b = y; r->d = w; r->e = u;}} M->cur++; return 1; } return 0;')
