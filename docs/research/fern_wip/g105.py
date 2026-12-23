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
SA=''
HB='if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '
go(0x4a1ff8,U+'struct Rec { int a; Any b; int c, d; int e; int x[3]; u16 f; u16 g; };\n'+L('M_','0 int state','4161 {{u8||bool}} busy'),V2,'if (!stub_0049d30c(M)) return 0; if (M->busy) return 1; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int v = 0; if (n > 4) v = IV(a++); int u = 0; if (n > 5) u = IV(a++); Rec* r = &stub_0049d654(M)[stub_0049d5d4(M)]; r->a = x; r->b.i = y; r->f = z; r->c = w; r->d = u; r->e = v; return 1;',st('0049d30c','M_* m','bool')+st('0049d654','M_* m','Rec*')+st('0049d5d4','M_* m','int'))
go(0x45a5d0,'struct Rec { char p[4]; u8 v0[30]; u8 b[30]; u8 c[30]; u8 d[30]; u8 e[30]; u8 f[30]; };\n'+L('M_','0 int ok','16 Rec* recs','40 int n','56 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (M->cur >= M->n) return 0; u32 k = M->cur; u8 i = IV(a++) - 1; if (i >= 30) return 0; '+' '.join(f'M->recs[k].{f}[i] = IV(a++);' for f in ('v0','b','c','d','e','f'))+' return 1;')
go(0x479514,HE+'struct It { int a, b, c, d; };\nstruct Rec { char p[8]; int n; It* list; };\n'+L('M_','312 void* heap','316 Rec* rec'),V2,'if (!M->heap) return 0; if (!M->rec) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; M->rec->n = n; {{if (n * sizeof(It)) { M->rec->list = (It*)fn_00031c3c(h, n * sizeof(It), 16, 0); fn_00bc2f30(M->rec->list, 0, n * sizeof(It)); } else { M->rec->list = 0; return 1; }||u32 s = n * sizeof(It); if (s) { M->rec->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->list, 0, s); } else { M->rec->list = 0; return 1; }}} {{u32 m = n; It* p = M->rec->list; for (u32 i = 0; i != m; i++) { p->a = IV(a++); p->b = 0; p->c = 0; p->d = 0; p++; }||It* p = M->rec->list; for (int i = 0; i < n; i++) { p->a = IV(a++); p->b = 0; p->c = 0; p->d = 0; p++; }||It* p = M->rec->list; for (u32 i = 0; i < n; i++, p++) { p->a = IV(a++); p->b = 0; p->c = 0; p->d = 0; }}} return 1;')
go(0x47a474,HE+U+'struct Sub { char* a; int b; {{char* c; int d;||Any c; int d;}} {{u8||bool}} f; int x; int e; int y; };\n'+L('Rec','12 Sub* list',size=16)+L('M_','0 int k','184 void* heap','188 int n','192 int cur','196 Rec* recs'),V2,HB+'if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* q = &M->recs[M->cur - 1]; if (!q->list) return 0; Sub* r = &q->list[M->k++]; char* s = fn_00041bd0(a++); int x = IV(a++); char* t = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); {{if (n > 5) r->f = IV(a++); else r->f = 0;||r->f = n > 5 ? IV(a++) : 0;}} r->a = s; r->b = (int)t; *(int*)&r->c = x; r->d = y; r->e = z; return 1;')
go(0x494a08,L('Rec','28 int v[12]',size=152)+L('M_','28 int ok','32 Rec* recs','36 int n','40 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; '+' '.join(f'int x{i} = IV(a++);' for i in range(12))+' '+' '.join(f'r->v[{i}] = x{i};' for i in range(12))+' {{M->cur++;||}} return 1;')
go(0x460160,L('Rec','36 {{u8||s8}} v[9]','53 {{u8||s8}} w[3]')+L('M_','0 int state'),V2,'Rec* r = stub_0045e6f8(M); if (!r) return 0; '+' '.join(f'int x{i} = IV(a++);' for i in range(10))+' int y = 0; if (n > 10) y = IV(a++); int z = 0; if (n > 11) z = IV(a++); '+' '.join(f'r->v[{i}] = x{i};' for i in range(9))+' r->w[0] = x9; r->w[1] = y; r->w[2] = z; return 1;',st('0045e6f8','M_* m','Rec*'))
