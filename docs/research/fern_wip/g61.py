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
import random; random.seed(3)
go(0x448964,P,V2,'if (!M->recs) return 0; int c = M->cur; P* p = M->recs[c].v; {{u32 m = n; for (u32 i = 0; i != m; i++) { p->a = IV(a++); p++; }||u32 i = 0; u32 m = n; while (i != m) { p->a = IV(a++); p++; i++; }||u32 i; u32 m = n; for (i = 0; m != i; i++) { p->a = IV(a++); p++; }||if (n) { u32 i = 0; do { p->a = IV(a++); p++; i++; } while ((u32)n != i); }||u32 i = 0; if (n) do { p->a = IV(a++); p++; } while (++i != n);||for (long i = 0; i != n; i++) { p->a = IV(a++); p++; }||for (u32 i = 0; (int)(n - i) != 0; i++) { p->a = IV(a++); p++; }}} return 1;'.replace('p++; }}}','p++; } }}'))
go(0x43c92c,TAB+'struct Rec { u8 a, b; {{u8||bool}} c; int d; {{int||u32}} e; };\n'+L('M_','48 Rec* recs','56 int cur'),V2,'Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->b = IV(a++); r->d = IV(a++); r->e = 0; {{if (n > 3) r->c = (u8)IV(a++) != 0; else r->c = 0;||r->c = n > 3 ? (u8)IV(a++) != 0 : 0;||if (n > 3) { u8 t = IV(a++); r->c = t ? 1 : 0; } else r->c = 0;||if (n <= 3) r->c = 0; else r->c = (u8)IV(a++) != 0;}} if (n > 4) { char* s = fn_00041bd0(a); if (s) r->e = fn_0003f3ec(s, s); } stub_0043b948(M); return 1;',st('0043b948','M_* m','void'))
for a,m,sz,l in ((0x44de00,52,16,48),(0x44dc9c,56,20,60)):
  R=L('Rec',*sorted([f'{m} u16 n',f'{m+2} u16 k',f'{l} {{{{int||char*||It*}}}} list'],key=lambda s:int(s.split()[0])),size=80)
  W='u32 s = r->n * sizeof(It); r->list = (__typeof__(r->list))get(h, s); if (s) fn_00bc2f30((void*)r->list, 0, s);'
  go(a,HE+'struct It { char p[%d]; };\n'%sz+R+L('M_','8 bool mode','12 void* h1','20 int i1','24 Rec* r1','28 void* h2','36 int i2','40 Rec* r2'),V1,'Rec* r; if (M->mode) r = &M->r2[M->i2]; else r = &M->r1[M->i1]; r->n = IV(a); {{r->k = 0; r->list = 0;||r->list = 0; r->k = 0;}} void* h; {{if (M->mode) h = fn_0037a39c(M->h2, 0); else h = fn_0037a39c(M->h1, 0);||h = M->mode ? fn_0037a39c(M->h2, 0) : fn_0037a39c(M->h1, 0);}} if (!h) return 0; if (!r->n) return 1; '+W+' return 1;')
Z=['r->id = -1;','r->a = 0;','r->b = 0;','r->x = 1.0f;','r->y = 1.0f;','r->z = 1.0f;','r->c = 0;','r->d = 0;','r->e = 0;','r->f = 0;']
ALTS=['r->id = -1; r->a = 0; r->b = 0; r->x = 1.0f; r->y = 1.0f; r->z = 1.0f; r->c = 0; r->d = 0; r->e = 0; r->f = 0;','r->id = -1; r->b = 0; r->a = 0; r->z = 1.0f; r->f = 0; r->x = 1.0f; r->y = 1.0f; r->c = 0; r->d = 0; r->e = 0;']+[' '.join(['r->id = -1;']+random.sample(Z[1:],9)) for _ in range(60)]
go(0x43f66c,HE+'struct Rec { int id; u16 a, b; float x, y, z; {{int||char*}} c, d, e, f; };\nstruct Obj { void* heap; int n; int k; {{Rec*||int}} recs; };\nstruct G_ { int z; Obj* o; };\nextern G_ GG;\nstruct M_ { int z; };\n'.replace('{{int||char*}} c, d, e, f','int c; int d, e, f'),V1,'Obj* o = GG.o; if (!stub_0043f4f0(o)) return 0; o->k = 1; o->n = IV(a) + 1; if (!GG.o->heap) return 0; void* h = fn_0037a39c(GG.o->heap, 0); GG.o->recs = 0; u32 s = GG.o->n * sizeof(Rec); if (s) { Obj* q = GG.o; q->recs = (__typeof__(q->recs))fn_00031c3c(h, s, 16, 0); fn_00bc2f30((void*)GG.o->recs, 0, s); Rec* r = (Rec*)GG.o->recs; {{'+'||'.join(ALTS)+'}} } return 1;',st('0043f4f0','Obj* o','bool'))
