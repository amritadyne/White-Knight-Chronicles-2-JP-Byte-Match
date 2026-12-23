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
G1='struct Rec { u32 a[8]; u32 b[8]; int z[2]; };\nstruct M_ { char p[16]; Rec* recs; };\nstruct G_ { M_* m; char p[20]; int cur; u32 k; };\nextern G_ GG;\n'
NA='extern "C" { void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
AL='u32 s = r->n * sizeof(It); if (s) { It* p = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); r->list = p; } return 1;'
go(0x444970,'struct Lst { int v[5]; void clr() { {{for (int i = 0; i < 5; i++) v[i] = 0;||v[0] = 0; v[1] = 0; v[2] = 0; v[3] = 0; v[4] = 0;}} } };\nstruct Rec { int a; Lst v; u8 n; {{void clr() { a = 0; n = 0; v.clr(); }||void clr() { v.clr(); a = 0; n = 0; }||void clr() { a = 0; v.clr(); n = 0; }}} };\n'.replace('}}} };','} }} };')+L('M_','68 {{int||u32}} cur','72 Rec* recs'),V2,'if (!stub_00442f2c(M)) return 0; if (n < 2) return 0; Rec* r = &M->recs[M->cur]; if (!r) return 0; r->clr(); r->a = IV(a++); r->n = n - 1; for (u8 i = 0; r->n > i; i++) r->v.v[i] = IV(a++); M->cur++; return 1;',st('00442f2c','M_* m','bool'))
go(0x46e8f8,HX+G1,V2,'if (GG.k > 7) return 0; {{u32 id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); u32 v = stub_0046d4a0(GG.m, id); {{Rec* r = &GG.m->recs[GG.cur]; ||}}r->a[GG.k] = v; if (n == 2) { id = fn_000769b4(&H_, fn_00041bd0(a++), 0, -1, 0, 0); v = stub_0046d564(GG.m, id); r->b[GG.k] = v; }}} GG.k++; return 1;'.replace('{{Rec* r = &GG.m->recs[GG.cur]; ||}}','Rec* r = &GG.m->recs[GG.cur]; ').replace('{{u32','u32').replace('}}} GG','} GG'),st('0046d4a0','M_* m, u32 x','u32')+st('0046d564','M_* m, u32 x','u32'))
go(0x494c14,U+L('Rec','20 {{Any||int}} a','108 {{Any||int}} b','128 {{Any||int}} c','132 {{Any||int}} d','136 Any e','140 Any f',size=152)+MQ,V1,RQ+'Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = IV(a++); int v = IV(a); {{*(int*)&r->a = x; r->f.i = v; *(int*)&r->b = y; *(int*)&r->c = z; *(int*)&r->d = w; r->e.i = u;||*(int*)&r->a = x; *(int*)&r->b = y; *(int*)&r->c = z; *(int*)&r->d = w; r->e.i = u; r->f.i = v;}} return 1;')
B='{{r->clr();||r->list = 0; r->a = 0; r->n = 0; r->k = 0;}} r->a = IV(a++); r->k = IV(a++); r->n = IV(a); void* h = fn_0037a39c(hp, 0); '+AL
go(0x444c60,HE+'struct It { char p[44]; };\nstruct Rec { It* list; int a; u16 n, k; void clr() { list = 0; a = 0; n = 0; k = 0; } };\n'+L('M_','16 void* heap','20 u32 n','26 u16 cur','28 Rec* recs','84 u16 k'),V1,'M_* m = M; m->k = 0; {{if (stub_00442f2c(m) and m->cur < m->n) { void* hp = m->heap; if (hp) { Rec* r = &m->recs[m->cur]; if (r) { BB } } } return 0;||if (!stub_00442f2c(m)) return 0; if (m->cur >= m->n) return 0; if (!m->heap) return 0; Rec* r = &m->recs[m->cur]; void* hp = m->heap; if (!r) return 0; BB}}'.replace('BB',B.replace('{{r->clr();||r->list = 0; r->a = 0; r->n = 0; r->k = 0;}}','r->clr();')),st('00442f2c','M_* m','bool'))
Q=' r->clr(); r->a = IV(a++); r->k = IV(a++); r->n = IV(a); void* h = fn_0037a39c(hp, 0); '+AL
go1(0x444c60,HE+'struct It { char p[44]; };\nstruct Rec { It* list; int a; u16 n, k; void clr() { list = 0; a = 0; n = 0; k = 0; } int read(void* hp, Value* a) {'+Q+' } };\n'+L('M_','16 void* heap','20 u32 n','26 u16 cur','28 Rec* recs','84 u16 k'),V1,'M_* m = M; m->k = 0; if (!stub_00442f2c(m)) return 0; if (m->cur >= m->n) return 0; if (!m->heap) return 0; Rec* r = &m->recs[m->cur]; if (!r) return 0; return r->read(m->heap, a);',st('00442f2c','M_* m','bool'))
