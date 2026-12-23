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
NT='if (M->recs) { if (M->n) { if (M->ok) { if (fn_0037a3c4(M->heap, 1)) { BB return 1; } } } } return 0;'
B1='Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = IV(a++); {{r->a = x; r->b = y; r->c = z; r->d = w; r->e = u;||r->c = z; r->a = x; r->b = y; r->d = w; r->e = u;}} M->cur++;'
go(0x4b26ec,HE+U+'struct Rec { int a, b; {{int||float}} c; int d; u16 e; };\n'+L('M_','8 void* heap','24 {{void*||int}} ok','28 int n','32 int cur','36 Rec* recs'),V1,NT.replace('BB',B1))
go(0x45cfc0,'struct Rec { u8 a, b, c; int d; };\n'+L('M_','0 int ok','4 Rec* recs','8 int n','12 int cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; {{int z = 0; int w = 0; int x = IV(a++); int y = IV(a++); if (n > 2) z = IV(a++); if (n > 3) w = IV(a++) != 0;||int z = 0; int x = IV(a++); int y = IV(a++); if (n > 2) z = IV(a++); int w = 0; if (n > 3) w = IV(a++) != 0;||int x = IV(a++); int y = IV(a++); int z = n <= 2 ? 0 : IV(a++); int w = n > 3 && IV(a++);||int x = IV(a++); int y = IV(a++); u8 z = n > 2 ? IV(a++) : 0; bool w = n > 3 ? IV(a++) != 0 : false;}} r->a = x; r->d = y; r->b = z; r->c = w; M->cur++; return 1;')
LP='u32 m = n; u16* p = r->list; for (u32 i = 0; i != m; i++) { *p = IV(a++); p++; }'
go(0x478a48,HE+L('Rec','34 u16 n','36 u16* list',size=40)+L('M_','112 void* heap','116 int n','120 int cur','124 Rec* recs'),V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &M->recs[M->cur]; r->n = 0; r->list = 0; if (n) { {{r->n = n; u32 s = n * 2; r->list = (u16*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); LL||u32 k = n; r->n = k; u32 s = k * 2; r->list = (u16*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); u16* p = r->list; for (u32 i = 0; i != k; i++) { *p = IV(a++); p++; }||r->n = n; u32 s = n * 2; r->list = (u16*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); u16* p = r->list; for (int i = 0; i < n; i++) { *p = IV(a++); p++; }}} } return 1;'.replace('LL',LP).replace('p++; }}}','p++; } }}'))
go(0x4b2864,HE+'struct P { int a; u8 b; };\n'+L('It','60 P v[11]',size=148)+L('Rec','28 u16 n','32 It* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs')+'static inline It* at(It* l, int k) { return &l[k]; }\n',V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; if (!r->list) return 0; if (!r->n) return 0; It* l = r->list; int k = M->k; {{int||u32}} n = IV(a++); {{for (int i = 0; i != n; i++) { int x = IV(a++); int y = IV(a++); l[k - 1].v[i].a = x; l[k - 1].v[i].b = y; }||if (n) { It* p = &l[k - 1]; for (int i = 0; i != n; i++) { int x = IV(a++); int y = IV(a++); p->v[i].a = x; p->v[i].b = y; } }||if (n) { It* p = &l[k - 1]; P* q = p->v; u32 m = n; for (u32 i = 0; i != m; i++) { int x = IV(a++); int y = IV(a++); q->a = x; q->b = y; q++; } }||for (int i = 0; i != n; i++) { P* q = &l[k - 1].v[i]; int x = IV(a++); int y = IV(a++); q->a = x; q->b = y; }}} return 1;'.replace('; }}} r','; } }} r'))
go(0x479cc8,HE+L('Sub','16 {{char*||int||Str}} a','20 {{char*||int||Str}} b','24 {{char*||int||Str}} c',size=44).join(['union Str { int i; char* s; };\n',''])+L('Rec','12 int ok','56 Sub* list',size=128)+L('M_','0 int k','232 void* heap','236 int n','240 int cur','244 Rec* recs'),V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a39c(M->heap, 0)) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; if (!M->recs[M->cur - 1].ok) return 0; Sub* r = &M->recs[M->cur - 1].list[M->k - 1]; char* s = fn_00041bd0(a++); char* t = fn_00041bd0(a++); if (n == 3) *(char**)&r->c = fn_00041bd0(a); else *(char**)&r->c = 0; *(char**)&r->a = s; *(char**)&r->b = t; return 1;') if 0 else None
