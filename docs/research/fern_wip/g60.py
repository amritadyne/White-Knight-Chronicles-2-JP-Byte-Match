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
AL='u32 s = r->n * sizeof(It); if (s) { It* p = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); r->list = p; } return 1;'
P='struct P { int a, b, c; };\nstruct Rec { char p[8]; P v[9]; };\n'+L('M_','64 int cur','68 Rec* recs')
go(0x448964,P,V2,'if (!M->recs) return 0; {{int c = M->cur; P* p = M->recs[c].v; ||P* p = M->recs[M->cur].v; ||Rec* r = &M->recs[M->cur]; P* p = r->v; }}{{for (u32 i = 0; i != n; i++) { p->a = IV(a++); p++; }||for (u32 i = 0; n != i; i++) { p->a = IV(a++); p++; }||for (u32 i = 0; i != (u32)n; i++, p++) p->a = IV(a++);}} return 1;')
SETS=L('Rec','24 int v[5]',size=60)+'struct Set { char p[4]; Rec* recs; char p1[4]; };\n'+L('M_','0 u16 cur','28 int n','32 Set* sets')
go1(0x434060,SETS,V2,'if (!M->sets[M->n].recs) return 0; Rec* r = &M->sets[M->n].recs[M->cur]; for (int i = 0; i < n && i < 5; i++) r->v[i] = IV(a++); return 1;')
go(0x43f66c,HE+'struct Rec { int id; u16 a, b; float x, y, z; int c, d, e, f; };\nstruct Obj { void* heap; int n; int k; Rec* recs; };\nstruct G_ { int z; Obj* o; };\nextern G_ GG;\nstruct M_ { int z; };\n',V1,'Obj* o = GG.o; if (!stub_0043f4f0(o)) return 0; o->k = 1; o->n = IV(a) + 1; if (!GG.o->heap) return 0; void* h = fn_0037a39c(GG.o->heap, 0); GG.o->recs = 0; u32 s = GG.o->n * sizeof(Rec); if (s) { {{GG.o->recs = (Rec*)fn_00031c3c(h, s, 16, 0);||Obj* q = GG.o; q->recs = (Rec*)fn_00031c3c(h, s, 16, 0);}} fn_00bc2f30(GG.o->recs, 0, s); {{GG.o->recs->id = -1; GG.o->recs->b = 0; GG.o->recs->a = 0; GG.o->recs->z = 1.0f; GG.o->recs->f = 0; GG.o->recs->x = 1.0f; GG.o->recs->y = 1.0f; GG.o->recs->c = 0; GG.o->recs->d = 0; GG.o->recs->e = 0;||Rec* r = GG.o->recs; r->id = -1; r->a = 0; r->b = 0; r->x = 1.0f; r->y = 1.0f; r->z = 1.0f; r->c = 0; r->d = 0; r->e = 0; r->f = 0;}} } return 1;',st('0043f4f0','Obj* o','bool'))
IT=L('It','44 int a','48 int b','52 int c',size=60)+'struct Rec { int z; It* list; int w; };\n'
go(0x44c1d8,IT+L('M_','4 u16 k','8 bool mode','52 int i1','56 Rec* r1','68 int i2','72 Rec* r2'),V2,'Rec* o; if (M->mode) o = &M->r2[M->i2]; else o = &M->r1[M->i1]; if (!o->list) return 0; It* p = &o->list[M->k]; if (n > 0) p->a = IV(a++); if (n > 1) { p->b = IV(a++); stub_00449868(M, p->b); } if (n > 2) { p->c = IV(a++); stub_0044993c(M, p->c); } return 1;',st('00449868','M_* m, u32 x','int')+st('0044993c','M_* m, u32 x','int'))
go(0x43c92c,TAB+'struct Rec { u8 a, b, c; int d; {{int||u32}} e; };\n'+L('M_','48 Rec* recs','56 int cur'),V2,'Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->b = IV(a++); r->d = IV(a++); r->e = 0; r->c = 0; {{if (n > 3) r->c = IV(a++) != 0;||r->c = n > 3 ? IV(a++) != 0 : 0;||if (n > 3 and IV(a++)) r->c = 1;}} if (n > 4) { char* s = fn_00041bd0(a); if (s) r->e = fn_0003f3ec(s, s); } stub_0043b948(M); return 1;',st('0043b948','M_* m','void'))
go(0x45c43c,TAB+'struct Rec { char* n; int t; int a, b; u16 c, d; u32 f : 1, g : 31; };\n'+L('M_','0 int ok','4 Rec* recs','10 u16 cur'),V1,'if (!M->ok) return 0; Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->c = IV(a++); r->b = IV(a++); r->d = IV(a++); r->f = IV(a++) != 0; char* s = fn_00041bd0(a++); r->t = 0; if (s) r->t = fn_0003f3ec(s, s); r->n = fn_00041bd0(a++); M->cur++; return 1;')
for a,m,sz,l in ((0x44de00,52,16,48),(0x44dc9c,56,20,60)):
  R=L('Rec',*sorted([f'{m} u16 n',f'{m+2} u16 k',f'{l} It* list'],key=lambda s:int(s.split()[0])),size=80)
  W='u32 s = r->n * sizeof(It); r->list = (It*)get(h, s); if (s) fn_00bc2f30(r->list, 0, s);'
  go(a,HE+'struct It { char p[%d]; };\n'%sz+R+L('M_','8 bool mode','12 void* h1','20 int i1','24 Rec* r1','28 void* h2','36 int i2','40 Rec* r2'),V1,'{{Rec* r; if (M->mode) r = &M->r2[M->i2]; else r = &M->r1[M->i1]; r->n = IV(a); r->k = 0; r->list = 0; void* h; if (M->mode) h = fn_0037a39c(M->h2, 0); else h = fn_0037a39c(M->h1, 0); if (!h) return 0; if (!r->n) return 1; '+W+' return 1;||Rec* r = M->mode ? &M->r2[M->i2] : &M->r1[M->i1]; r->n = IV(a); r->k = 0; r->list = 0; void* h = fn_0037a39c(M->mode ? M->h2 : M->h1, 0); if (!h) return 0; if (r->n) { '+W+' } return 1;}}')
