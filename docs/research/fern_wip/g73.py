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
HB='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '
def ls(a,o):
  go(a,HE+U+L('Rec',f'{o} {{{{int||u32}}}} n',f'{o+4} int* list',size=128)+L('M_','232 void* heap','236 int n','240 int cur','244 Rec* recs'),V2,HB+'Rec* r = &M->recs[M->cur - 1]; r->n = n; if (n) { {{r->list = (int*)fn_00031c3c(h, n * 4, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, n * 4);||u32 s = n * 4; r->list = (int*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);}} {{int* p = r->list; for (int i = 0; i != n; i++) { *p = IV(a++); p++; }||u32 m = n; int* p = r->list; for (u32 i = 0; i != m; i++) { *p = IV(a++); p++; }||for (int i = 0; i != n; i++) r->list[i] = IV(a++); }} } else r->list = 0; return 1;')
ls(0x4779ec,36)
def tb(a,o,k,sz,hp):
  go(a,HE+f'struct It {{ char p[{sz}]; }};\n'+L('M_',*sorted([f'{hp} void* heap',f'{o} int n',f'{o+4} int cur',f'{o+8} It* recs'],key=lambda x:int(x.split()[0]))+([] if o-4==hp else [])),V1,'if (!M->heap) return 0; if (M->n and M->recs) return 1; M->n = IV(a); M->cur = 0; M->n = %d; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{if (M->n) { u32 s = M->n * sizeof(It); M->recs = (It*)get(h, s); if (s) { if (!M->recs) return 0; fn_00bc2f30(M->recs, 0, s); } } else M->recs = 0;||u32 n = M->n; if (n) { u32 s = n * sizeof(It); if (s) { M->recs = (It*)fn_00031c3c(h, s, 16, 0); if (!M->recs) return 0; fn_00bc2f30(M->recs, 0, s); } else M->recs = 0; } else M->recs = 0;}} return 1;'.replace('0;}}','0; }}')%k)
tb(0x44d764,1312,48,44,1308)
go(0x4a6398,HE+'struct A { char p[12]; };\nstruct B { char p[16]; };\n'+L('M_','0 void* heap','4 {{int||u32}} n','8 int cur','12 A* a','16 B* b'),V1,'{{M->n = IV(a); M->b = 0; M->cur = 0; M->a = 0;||M->n = IV(a); M->cur = 0; M->a = 0; M->b = 0;}} if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (M->n) { u32 s = M->n * sizeof(A); M->a = (A*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->a, 0, s); } if (M->n) { u32 s = M->n * sizeof(B); M->b = (B*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->b, 0, s); } return 1;')
go(0x495a68,HE+'extern char F_[];\nextern "C" { int fn_00bc3120(char*, const char*, ...); u32 fn_000343e0(void*, char*, int, int, int); }\n'+U+L('Rec','0 int id','100 {{char*||Any}} s','104 u16 b','106 u16 c',size=152)+L('M_','28 void* heap','32 Rec* recs','36 int n','40 int cur'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a3c4(M->heap, 1); if (!h) return 0; char* s = fn_00041bd0(a++); int x = IV(a++); int y = IV(a++); Rec* r = &M->recs[M->cur]; *(char**)&r->s = s; if (!s) { char b[256]; fn_00bc3120(b, F_, r->id); *(u32*)&r->s = fn_000343e0(h, b, 0, 0, 0); } r->c = y; r->b = x; return 1;')
go(0x490294,HE+'struct It { char p[20]; };\nstruct Rec { u16 n; It* list; int c; int z; };\n'+L('M_','0 u16 k','40 void* heap','44 int n','48 int cur','52 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{IV(a++); int y = IV(a++); int z = IV(a++);||int x = IV(a++); int y = IV(a++); int z = IV(a++);}} Rec* r = &M->recs[M->cur++]; r->c = y; {{u16 n = z; r->n = n; u32 s = n * sizeof(It); if (n) { r->list = (It*)get(h, s); if (s) fn_00bc2f30(r->list, 0, s); } else r->list = 0;||r->n = z; u32 s = r->n * sizeof(It); r->list = (It*)get(h, s); if (s) fn_00bc2f30(r->list, 0, s);||r->n = z; if (r->n) { u32 s = r->n * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;}} M->k = 0; return 1;')
go(0x4ad954,HE+'struct P { int a, b; };\nstruct Rec { {{int a, b, c, n; u16 d, e; P* list;||int a, b; int c; int n; u16 d; u16 e; P* list;}} };\n'+L('M_','4 u16 k','72 void* heap','76 Rec* recs','84 int cur'),V1,'if (!stub_004aaec8(M)) return 0; void* h = fn_0037a39c(M->heap, 0); {{Rec* r = &M->recs[M->cur]; u32 n = IV(a++);||u32 n = IV(a++); Rec* r = &M->recs[M->cur];}} {{r->e = 1; r->n = n; r->d = 1; r->a = 0; r->b = 0; r->list = 0;||r->a = 0; r->b = 0; r->n = n; r->d = 1; r->e = 1; r->list = 0;}} r->a = IV(a++); r->b = IV(a++); r->list = (P*)fn_00031c3c(h, n * 8, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, n * 8); M->k = 0; return 1;',st('004aaec8','M_* m','bool'))
go(0x43a600,HE+L('O','12 {{u32||char*}} a','16 {{u32||char*}} b','20 {{u32||char*}} c')+'extern "C" u32 fn_000343e0(void*, char*, int, int, int);\n'+L('M_','4 O* o','8 void* heap'),V2,'if (!M->heap) return 0; void* h = fn_0037a3c4(M->heap, 1); if (!h) return 0; char* s = fn_00041bd0(a++); char* t = fn_00041bd0(a++); {{char* u = 0; if (n == 3) u = fn_00041bd0(a++);||char* u = n == 3 ? fn_00041bd0(a++) : 0;}} *(u32*)&M->o->a = fn_000343e0(h, s, 0, 0, 0); *(u32*)&M->o->b = fn_000343e0(h, t, 0, 0, 0); *(u32*)&M->o->c = fn_000343e0(h, u, 0, 0, 0); return 1;'.replace('*(u32*)&',''))
go(0x4958d4,HE+U+'struct Rec { {{char* a; int b, c, d, e, f;||Any a, b, c, d, e, f;}} };\n'+L('M_','12 {{void*||int}} heap','16 Rec* recs','20 int n','24 int cur'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a3c4((void*)M->heap, 1)) return 0; Rec* r = &M->recs[M->cur++]; char* s = fn_00041bd0(a++); int b = IV(a++); int c = IV(a++); int d = IV(a++); int e = IV(a++); int f = IV(a++); *(char**)&r->a = s; *(int*)&r->b = b; *(int*)&r->c = c; *(int*)&r->d = d; *(int*)&r->e = e; *(int*)&r->f = f; return 1;')
go(0x4b2d4c,HE+'struct P { int a; char* b; char* c; };\n'+L('It','20 P v[3]',size=148)+L('Rec','28 u16 n','32 It* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; if (!r->list) return 0; if (!r->n) return 0; It* l = r->list; int k = M->k; int n = IV(a++); for (int i = 0; i != n; i++) { int x = IV(a++); char* y = fn_00041bd0(a++); char* z = fn_00041bd0(a++); l[k - 1].v[i].a = x; l[k - 1].v[i].b = y; l[k - 1].v[i].c = z; } return 1;')
