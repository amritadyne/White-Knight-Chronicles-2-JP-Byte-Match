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
SZ["R44"]=44; SZ["R68"]=68; SZ["It"]=10; SZ["A_"]=12; SZ["B_"]=24; SZ["R36"]=36
go(0x43fda8,U+'struct M_;\nstruct R36 { int a; u16 b, c; float d, e, f, g, h, i, j; };\nstruct Q { int a, n, cur; R36* recs; };\nstruct G_ { int a; Q* q; };\nextern G_ G;\n',V2,'Q* q = G.q; if (!stub_0043f4f0(q)) return 0; if (q->n <= q->cur) return 0; R36* r = &q->recs[q->cur]; {{r->c = 0; r->f = 1.0f; r->j = 0; r->a = 0; r->b = 0; r->d = 1.0f; r->e = 1.0f; r->g = 0; r->h = 0; r->i = 0;||r->a = 0; r->b = 0; r->c = 0; r->d = 1.0f; r->e = 1.0f; r->f = 1.0f; r->g = 0; r->h = 0; r->i = 0; r->j = 0;}} r->a = IV(a++); r->b = IV(a++); r->c = IV(a++); float x = FV(a++); float y = FV(a++); float z = FV(a++); r->d = x; r->e = y; r->f = z; float u = FV(a++); float v = FV(a++); float w = FV(a++); r->g = u; r->h = v; r->i = w; if (n > 9) { if (n <= 11) {{a++;||a += 1;}} r->j = FV(a) * 2.0f; } G.q->cur++; return 1;'.replace('FV(','fn_00041b94('),st('0043f4f0','Q* m','bool'))
go(0x44e6a4,'extern "C" u32 fn_004367a4(u32);\nstruct It { u8 v[10]; };\nstruct R68 { char p[28]; u16* a; char q[28]; u16* b; It* c; };\nstruct R44 { char p[32]; R68* l; char q[8]; };\n'+L('M_','4 u16 i','6 u16 j','1316 int cur','1320 R44* recs'),V1,'u16 x = fn_004367a4(IV(a++)); u16 y = fn_004367a4(IV(a++)); '.replace('u16 x','{{u16||u32}} x').replace('u16 y','u32 y')+' '.join(f'int x{i} = IV(a++);' for i in range(8))+' {{R68* r = &M->recs[M->cur].l[M->i]; r->a[M->j] = x; r->b[M->j] = y; It* t = &r->c[M->j];||R68* r = &M->recs[M->cur].l[M->i]; u16* p = &r->a[M->j]; u16* q = &r->b[M->j]; It* t = &r->c[M->j]; *p = x; *q = y;}} {{'+'||'.join(' '.join(f't->v[{k}] = x{i};' for k,i in o) for o in (((2,0),(3,1),(4,2),(5,3),(6,4),(9,5),(8,6),(7,7)),((2,0),(3,1),(4,2),(5,3),(6,4),(8,6),(9,5),(7,7)),((2,0),(3,1),(4,2),(5,3),(6,4),(8,6),(7,7),(9,5)),((9,5),(2,0),(3,1),(4,2),(5,3),(6,4),(8,6),(7,7)),((7,7),(9,5),(2,0),(3,1),(4,2),(5,3),(6,4),(8,6))))+'}} M->j++; return 1;')
go(0x819564,HX+'struct M_;\nextern "C" u32 fn_003d9f98(void*, u32);\nstruct Rec { u32 a, b, c, d; };\nstruct T_ { char p[1480]; Rec* recs; u16 n; };\nstruct G1 { char p[4352]; T_* t; };\nstruct GA { char p[16]; G1* g; };\nextern GA A_g;\nstruct B3 { char p[264]; void* t; };\nstruct B2 { char p[8]; B3* b; };\nstruct B1 { char p[108]; B2* b; };\nstruct GB { B1* b; };\nextern GB B_g;\n',V1,'int i = IV(a++); char* s1 = fn_00041bd0(a++); char* s2 = fn_00041bd0(a++); char* s3 = fn_00041bd0(a++); char* s4 = fn_00041bd0(a++); {{Rec* l = A_g.g->t->recs; if (A_g.g->t->n < i) return 0; if (!B_g.b->b) return 0; if (!B_g.b->b->b) return 0; void* t = B_g.b->b->b->t; if (!t) return 0; Rec* r = &l[i]; @ return 0;||T_* z = A_g.g->t; Rec* l = z->recs; if (A_g.g->t->n >= i) { if (B_g.b->b) { if (B_g.b->b->b) { if (B_g.b->b->b->t) { void* t = B_g.b->b->b->t; Rec* r = &l[i]; @ return 0; } } } } return 0;}}'.replace('@',' '.join(f'r->{f} = fn_003d9f98(t, fn_000769b4(&H_, {v}, 0, -1, 0, 0));' for f,v in (('a','s1'),('b','s3'),('c','s2'),('d','s4')))))
go(0x4229b0,HE+'struct A_ { int a, b, c; };\nstruct B_ { int a[6]; };\n'+L('M_','0 void* heap','32 A_* p1_','36 int n1','40 int z1','44 B_* p2_','48 int n2','52 A_* p3_','56 int n3','60 int k','64 int z2','68 int z3'),V2,'if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); {{Value* b = a + 1; int x = IV(a); int y = IV(b++);||int x = IV(a); a++; int y = IV(a); Value* b = a + 1;||Value* b = a; b++; int x = IV(a); int y = IV(b); b++;}} int z = 0; {{if (n > 2) z = IV(b);||if (n > 2) { z = IV(b); }}} M->z1 = 0; M->n1 = 0; {{u32 s = z * 12 + x * 12 + y * 24;||u32 s = x * 12 + z * 12 + y * 24;||u32 s = x * sizeof(A_) + y * sizeof(B_) + z * sizeof(A_);}} char* p = (char*)fn_00031c3c(h, s, 16, 0); if (!p) return 0; fn_00bc2f30(p, 0, s); M->p1_ = (A_*)p; M->p2_ = (B_*)(p + x * 12); M->p3_ = (A_*)(p + x * 12 + y * 24); M->n1 = x; M->n2 = y; M->n3 = z; M->z2 = 0; M->z3 = 0; M->k = 3; return 1;'.replace('{ z = IV(b); }}}','{ z = IV(b); } }}'))
