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
SZ['P']=12
go(0x4b2d4c,HE+'struct P { int a; char* b; char* c; };\n'+L('It','20 P v[3]',size=148)+L('Rec','28 u16 n','32 It* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; if (!r->list) return 0; if (!r->n) return 0; It* l = r->list; int k = M->k; int n = IV(a++); for (int i = 0; i != n; i++) { int x = IV(a++); char* y = fn_00041bd0(a++); char* z = fn_00041bd0(a++); l[k - 1].v[i].a = x; l[k - 1].v[i].b = y; l[k - 1].v[i].c = z; } return 1;')
SA='union Any { int i; char* s; };\n'
go(0x4958d4,HE+SA+'struct Rec { Any a, b, c, d, e, f; };\n'+L('M_','12 void* heap','16 Rec* recs','20 int n','24 int cur'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur++]; char* s = fn_00041bd0(a++); int b = IV(a++); int c = IV(a++); int d = IV(a++); int e = IV(a++); int f = IV(a++); {{r->a.s = s; r->b.i = b; r->c.i = c; r->d.i = d; r->e.i = e; r->f.i = f;||r->c.i = c; r->f.i = f; r->a.s = s; r->b.i = b; r->d.i = d; r->e.i = e;}} return 1;')
X=perm('r->n = n;','r->d = 1;','r->e = 1;')
go(0x4ad954,HE+'struct P { int a, b; };\nstruct Rec { int a, b, c; int n; u16 d, e; P* list; };\n'+L('M_','4 u16 k','72 void* heap','76 Rec* recs','84 int cur'),V1,'M_* m = M; if (!stub_004aaec8(m)) return 0; Rec* r = &m->recs[m->cur]; void* h = fn_0037a39c(m->heap, 0); {{u32||int}} n = IV(a++); '+X+' r->a = 0; r->b = 0; r->list = 0; r->a = IV(a++); r->b = IV(a++); {{r->list = (P*)fn_00031c3c(h, n * 8, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, n * 8);||u32 s = n * 8; r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);}} {{m||M}}->k = 0; return 1;',st('004aaec8','M_* m','bool'))
