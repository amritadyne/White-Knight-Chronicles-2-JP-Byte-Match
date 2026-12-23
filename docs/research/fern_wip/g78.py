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
SA='union Any { int i; u32 u; float f; char* s; };\n'
HS='extern "C" u32 fn_00076ee8(void*, u32);\n'
SZ['It']=12
OB='struct It { u16 k, v; u32 id; int z; };\n'+L('Obj','12 u8 c','62 u8 n','80 int on','2196 It v[48]','7928 u8 on2')+L('M_','64 Obj* o')
go(0x1ee538,HX+FL+OB+'extern "C" u8 fn_00076ee8(void*, u32);\nstruct G2_ { char p[76]; int t; };\nextern G2_ G2;\n',V2,'Obj* o = M->o; if (!o) return 1; if (!o->on and !o->on2) return 1; if (!o->c) return 1; if (o->n >= 48) return 1; It* p = &o->v[o->n]; p->k = 15; {{p->id = fn_00076ee8(&G2.t, fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0));||u32 id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); p->id = fn_00076ee8(&G2.t, id);}} p->v = 0; if (n > 1) p->v = fn_00041b94(a) * 65535.0f; o->n++; return 0;')
go(0x1e70c4,HX+'struct It { {{u32||int}} a, b, c; };\n'+L('Obj','8976 It v[8]','9072 u8 n')+L('M_','60 Obj* o'),V2,'if (n < 2) return 1; Obj* o = M->o; if (o->n >= 8) return 1; char* s = fn_00041bd0(a++); char* t = fn_00041bd0(a++); It* p = &o->v[o->n]; p->a = fn_000769b4(&H_, s, 0, -1, 0, 0); p->b = fn_000769b4(&H_, t, 0, -1, 0, 0); if (n != 2) p->b = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); o->n++; return 0;')
SZ['Pr']=16
go(0x1e6f4c,HX+'extern "C" u32 fn_00bc37b0(char*);\nstruct Pr { u32 a, b, c; u8 d, e; };\n'+L('Obj','7360 Pr v[4]','7424 u8 n')+L('M_','60 Obj* o'),V2,'if (n < 2) return 1; Obj* o = M->o; if (o->n >= 4) return 1; Pr* p = &o->v[o->n]; p->a = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); p->b = fn_00bc37b0(fn_00041bd0(a++)); {{if (n > 2) { char* s = fn_00041bd0(a++); if (s and *s) p->c = fn_00bc37b0(s); if (n > 3) { p->d = IV(a++); if (n > 4) p->e = IV(a++); } }||if (n != 2) { char* s = fn_00041bd0(a++); if (s and *s) p->c = fn_00bc37b0(s); if (n != 3) { p->d = IV(a++); if (n != 4) p->e = IV(a++); } }}} o->n++; return 0;'.replace('} }}} o','} } }} o'))
SZ['C']=4
go(0x465274,'{{union C { u32 w; u8 v[4]; };||union C { u8 v[4]; u32 w; };||struct C { u8 v[4]; };}}\n'+L('Rec','58 C a','76 C b')+L('M_','0 int state'),V2,'Rec* r = stub_0045e6f8(M); if (!r) return 0; C c; {{*(u32*)&c = 0; ||int z = 0; *(u32*)&c = z; }}c.v[3] = 0; c.v[0] = 0; c.v[1] = 0; c.v[2] = 0; for (int i = 0; i < n; i++) { {{if (i + 1 <= n) c.v[i] = IV(a++);||c.v[i] = IV(a++);}} } C* d = 0; switch (M->state) { case 13: d = &r->b; break; case 14: d = &r->a; break; } if (d) { {{d->v[0] = c.v[0]; d->v[1] = c.v[1]; d->v[2] = c.v[2]; d->v[3] = c.v[3];||*d = c;}} } return 1;',st('0045e6f8','M_* m','Rec*'))
go(0x46d2e8,HX+HE+SA+'struct T { u32 id[4]; };\n'+L('Rec','4 T* t[6]',size=28)+L('O','8 Rec* recs')+L('M_','84 void* heap','88 O* o','92 u16 i','94 u16 j'),V2,'Rec* l = M->o->recs; u16 k = M->i; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &l[k]; if (n > 0) { r->t[M->j] = (T*)fn_00031c3c(h, 16, 16, 0); T* t = r->t[M->j]; {{for (int i = 0; i < 4; i++) t->id[i] = 0;||t->id[3] = 0; t->id[0] = 0; t->id[1] = 0; t->id[2] = 0;}} for (int i = 0; i < n; i++) { u32* p = &r->t[M->j]->id[i]; {{*p = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); ||char* s = fn_00041bd0(a++); *p = fn_000769b4(&H_, s, 0, -1, 0, 0);}} } } M->j++; return 1;')
