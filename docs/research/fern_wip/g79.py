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
SZ['It']=12
OB='struct It { u16 k, v; u32 id; int z; };\n'+L('Obj','12 u8 c','62 u8 n','80 int on','2196 It v[48]','7928 u8 on2')+L('M_','64 Obj* o')
go(0x1ee538,HX+FL+OB+'extern "C" u8 fn_00076ee8(void*, u32);\nstruct G2_ { char p[76]; int t; u8 get(u32 id) { return fn_00076ee8(&t, id); } };\nextern G2_ G2;\n',V2,'Obj* o = M->o; if (!o) return 1; if (!o->on and !o->on2) return 1; if (!o->c) return 1; if (o->n >= 48) return 1; It* p = &o->v[o->n]; p->k = 15; {{p->id = G2.get(fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0));||u32 id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); p->id = G2.get(id);||G2_* g = &G2; p->id = fn_00076ee8(&g->t, fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0));}} p->v = 0; if (n > 1) p->v = fn_00041b94(a) * 65535.0f; o->n++; return 0;')
go(0x1e70c4,HX+'struct It { u32 a, b, c; void set(char* s, char* t) { a = fn_000769b4(&H_, s, 0, -1, 0, 0); b = fn_000769b4(&H_, t, 0, -1, 0, 0); } };\n'+L('Obj','8976 It v[8]','9072 u8 n')+L('M_','60 Obj* o'),V2,'{{if (n < 2)||if (n <= 1)}} return 1; {{Obj* o = M->o; if (o->n >= 8) return 1;||if (M->o->n >= 8) return 1; Obj* o = M->o;}} char* s = fn_00041bd0(a++); char* t = fn_00041bd0(a++); It* p = &o->v[o->n]; {{p->set(s, t);||p->a = fn_000769b4(&H_, s, 0, -1, 0, 0); p->b = fn_000769b4(&H_, t, 0, -1, 0, 0);}} {{if (n != 2)||if (n > 2)}} { {{char* u = fn_00041bd0(a); p->b = fn_000769b4(&H_, u, 0, -1, 0, 0);||p->b = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0);}} } o->n++; return 0;')
SZ['Pr']=16
go(0x1e6f4c,HX+'extern "C" u32 fn_00bc37b0({{char*||const char*}});\nstatic inline bool full(const char* s) { return s and *s; }\nstatic inline bool full2(const char* s) { if (!s) return false; return *s != 0; }\nstruct Pr { u32 a, b, c; u8 d, e; };\n'+L('Obj','7360 Pr v[4]','7424 u8 n')+L('M_','60 Obj* o'),V2,'if (n < 2) return 1; Obj* o = M->o; if (o->n >= 4) return 1; Pr* p = &o->v[o->n]; p->a = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); p->b = fn_00bc37b0(fn_00041bd0(a++)); if (n != 2) { {{char*||u32||const u8*}} s = {{(char*)||(u32)||(u8*)}}fn_00041bd0(a++); if ({{s and *(char*)s||full((char*)s)||full2((char*)s)||s and *(u8*)s != 0}}) p->c = fn_00bc37b0((char*)s); if (n != 3) { p->d = IV(a++); if (n != 4) p->e = IV(a++); } } o->n++; return 0;')
SZ['C']=4
go(0x465274,'struct C { u8 v[4]; {{||C() { v[3] = 0; v[0] = 0; v[1] = 0; v[2] = 0; }||void z() { v[3] = 0; v[0] = 0; v[1] = 0; v[2] = 0; }}} };\n'.replace('}}} }','} }} }')+L('Rec','58 {{C a;||u8 a[4];}}','76 {{C b||u8 b[4]}}').replace(';}};','}};')+L('M_','0 int state'),V2,'x',st('0045e6f8','M_* m','Rec*')) if 0 else None
for nm,t1,ini in (('brace','struct C { u8 v[4]; };\n','C c = { { 0 } }; c.v[3] = 0; c.v[0] = 0; c.v[1] = 0; c.v[2] = 0;'),('memset','struct C { u8 v[4]; };\n','C c; __builtin_memset(&c, 0, 4); c.v[3] = 0; c.v[0] = 0; c.v[1] = 0; c.v[2] = 0;'),('ctor','struct C { u8 v[4]; C() { *(u32*)v = 0; v[3] = 0; v[0] = 0; v[1] = 0; v[2] = 0; } };\n','C c;'),('nam','struct C { u8 r, g, b, a; u8& operator[](int i) { return (&r)[i]; } };\n','C c = { 0 }; c.a = 0; c.r = 0; c.g = 0; c.b = 0;')):
  print(nm,end=' '); 
  cp='d->r = c.r; d->g = c.g; d->b = c.b; d->a = c.a;' if nm=='nam' else 'd->v[0] = c.v[0]; d->v[1] = c.v[1]; d->v[2] = c.v[2]; d->v[3] = c.v[3];'
  go1(0x465274,t1+L('Rec','58 u8 a[4]','76 u8 b[4]')+L('M_','0 int state'),V2,'Rec* r = stub_0045e6f8(M); if (!r) return 0; '+ini+' for (int i = 0; i < n; i++) { if (i + 1 <= n) c.v[i] = IV(a++); } C* d = 0; switch (M->state) { case 13: d = (C*)r->b; break; case 14: d = (C*)r->a; break; } if (d) { '.replace('c.v[i]','c[i]' if nm=='nam' else 'c.v[i]')+cp+' } return 1;',st('0045e6f8','M_* m','Rec*'))
