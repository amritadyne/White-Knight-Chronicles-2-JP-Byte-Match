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
SW='{{switch (M->state) { case 6: d = &r->q; break; case 7: d = &r->p1; break; }||if (M->state == 6) d = &r->q; else if (M->state == 7) d = &r->p1;}}'
SZ['V8']=32
VA='{{int x[8];||int v0, v1, v2, v3, v4, v5, v6, v7;}}'
go(0x460e3c,'struct V8 { int v[8]; };\n'+L('Rec','60 V8 p1','84 V8 q').replace('char p2[-8];','') if 0 else 'struct V8 { int v[8]; };\nstruct Rec { char p[60]; union { V8 p1; struct { char k[24]; V8 q; }; }; };\n'+L('M_','0 int state'),V1,'Rec* r = stub_0045e7bc(M); if (!r) return 0; '+' '.join(f'int x{i} = IV(a++);' for i in range(8))+' V8* d = 0; '+SW+' if (d) { {{'+' '.join(f'd->v[{i}] = x{i};' for i in range(8))+'||'+' '.join(f'd->v[{i}] = x{i};' for i in [7]+list(range(7)))+'}} } return 1;',st('0045e7bc','M_* m','Rec*'))
go(0x4a21d0,'struct Rec { {{int a, b, c, d; int e; int x[3]; u16 f; u16 g;||int a, b; int c; int d; int e; int x[3]; u16 f;}} };\n'+L('M_','0 int state'),V2,'if (!stub_0049d30c(M)) return 0; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int v = 0; if (n > 4) v = IV(a++); int u = 0; if (n > 5) u = IV(a++); {{Rec* r = &stub_0049d654(M)[stub_0049d5d4(M)];||Rec* l = stub_0049d654(M); int i = stub_0049d5d4(M); Rec* r = &l[i];||Rec* r = stub_0049d654(M) + stub_0049d5d4(M);}} r->a = x; r->b = y; r->f = z; r->c = w; r->d = v; r->e = u; return 1;',st('0049d30c','M_* m','bool')+st('0049d654','M_* m','Rec*')+st('0049d5d4','M_* m','int'))
go(0x45a880,'struct Rec { char p[4]; u8 a[30]; u8 b[30]; u8 c[30]; u8 d[30]; u8 e[30]; char q[2]; };\n'+L('M_','0 int ok','12 Rec* recs','36 {{int||u32}} n','52 {{int||u32}} cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (M->cur >= M->n) return 0; {{int k = M->cur;||u32 k = M->cur;}} {{u8 i = IV(a++) - 1;||int j = IV(a++); u8 i = j - 1;}} if (i >= 30) return 0; '+' '.join(f'M->recs[k].{f}[i] = IV(a++);' for f in 'abcde')+' return 1;')
go(0x45aaf4,'struct P { int a, b; };\nstruct Rec { P v[3]; };\n'+L('M_','0 int ok','8 Rec* recs','32 {{int||u32}} n'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; {{u8||int||char||signed char}} i = IV(a++); if (!(u8)i) return 0; if ((u8)i > M->n) return 0; {{signed char k = i - 1; ||i--; signed char k = i; }}'+' '.join(f'M->recs[k].v[{j}].a = IV(a++); M->recs[k].v[{j}].b = IV(a++);' for j in range(3))+' return 1;')
go(0x47b2b4,HE+SA+'struct It { char p[8]; };\nstruct Rec { char* a; int b, n; It* list; {{u8||bool}} f; };\n'+L('M_','0 int k','76 void* heap','80 int n','84 int cur','88 Rec* recs'),V2,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; char* s_ = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++); r->a = s_; r->b = y; if (z) { r->n = z; u32 s = z * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } {{if (n > 2) r->f = IV(a++); else r->f = 0;||r->f = n > 2 ? IV(a++) : 0;}} M->k = 0; return 1;')
