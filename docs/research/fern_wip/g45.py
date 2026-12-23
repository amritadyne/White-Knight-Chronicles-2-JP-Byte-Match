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
for a,o in ((0x437b68,64),(0x437cb4,40)):
  go(a,L('Rec',f'{o} int v0',f'{o+4} int v1',f'{o+8} int v2',f'{o+12} int v3',f'{o+16} int v4',size=104)+L('M_','32 Rec* recs','40 int cur'),V2,'{{M_* m = M; if (!stub_00436534(m, -1)) return 0; Rec* r = &m->recs[m->cur];||if (!stub_00436534(M, -1)) return 0; Rec* r = &M->recs[M->cur];}} r->v0 = IV(a++); '+''.join(OP5%(i,'v%d'%i) for i in range(1,5))+'return 1;',st('00436534','M_* m, int k','bool'))
S8='struct Sub8 { u8 a, b, c, d, e, f, g, h; };\n'
RI='int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a); '
for a,s,cs in ((0x45f7a0,'0045e6f8',(('case 12: case 13',68),('case 14',78))),(0x461280,'0045e7bc',(('case 5: case 6',70),('case 7',114)))):
  go(a,S8+L('Rec','4 int s')+L('M_','0 u32 state'),V1,f'Rec* r = stub_{s}(M); if (!r) return 0; {RI} Sub8* s = 0; switch (M->state) {{ '+' '.join('%s: s = (Sub8*)((char*)r + %d); break;'%c for c in cs)+' } if (s) { s->a = x; s->b = y; s->c = z; s->d = w; s->e = 0; s->f = 0; s->g = 0; s->h = 0; } return 1;',st(s,'M_* m','Rec*'))
go(0x460810,'struct B8 { u8 v[8]; };\n'+L('Rec','48 B8 b')+L('M_','0 u32 state'),V1,'Rec* r = stub_0045e890(M); if (!r) return 0; {{B8 b = { { 0 } };||u8 v[8] = { 0 };}} '+'{{'+''.join('b.v[%d] = IV(a++); '%i for i in range(8))+'if (M->state == 10) for (int i = 0; i < 8; i++) r->b.v[i] = b.v[i];||'+''.join('v[%d] = IV(a++); '%i for i in range(8))+'switch (M->state) { case 10: for (int i = 0; i < 8; i++) r->b.v[i] = v[i]; }}} return 1;'.replace('}}} return','}}} return'),st('0045e890','M_* m','Rec*'))
go(0x4758c8,'struct It { int a, b; };\nstruct Rec { int z; u16 k, n; It* list; It* cur() { return &list[k]; } };\n'+L('M_','424 void* ok','428 Rec* recs','432 u32 n','436 u32 cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; if (M->cur >= M->n) return 0; Rec* r = &M->recs[M->cur]; It* p = &r->list[r->k]; if (p and r->n and r->k < r->n) { {{int x = IV(a++); int y = n > 1 ? IV(a++) : 0; p->a = x; p->b = y;||int x = IV(a++); int y = 0; if (n > 1) y = IV(a++); p->b = y; p->a = x;}} r->k++; } return 1;')
IT='struct It { int a, b, c, d; u8 e, f; };\n'
BD='r->list[r->k].d = 0; r->list[r->k].a = 0; r->list[r->k].b = 0; r->list[r->k].c = 0; '
BD2='It* p = &r->list[r->k]; {{p->a = 0; p->b = 0; p->c = 0; p->d = 0;||p->d = 0; p->a = 0; p->b = 0; p->c = 0;}} p->a = IV(a++); {{if (n > 1) p->f = IV(a++); else p->f = 0;||p->f = n > 1 ? IV(a++) : 0;}} r->k++; return 1;'
go(0x44c678,IT+L('Rec','56 u16 n','58 u16 k','60 It* list',size=80)+L('M_','8 bool mode','20 int i1','24 Rec* r1','36 int i2','40 Rec* r2'),V2,'Rec* r; if (M->mode) r = &M->r2[M->i2]; else r = &M->r1[M->i1]; if (!r->list) return 0; if (!r->n) return 0; '+BD2)
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
go(0x43433c,IT+RR,V2,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; if (!r->list) return 0; if (!r->n) return 0; '+BD2)
IS='struct Is { char p[8]; u8 a, b, c; char q[5]; };\n'
go(0x43448c,IS+IT+RR.replace('void* q','Is* q'),V1,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; if (!r->q) return {{1||0}}; if (r->j >= r->m) return 1; r->q[r->j].a = IV(a++); r->q[r->j].b = IV(a++); r->q[r->j].c = IV(a++); return 1;')
go(0x434cb0,HE+'struct It20 { char p[20]; };\n'+IT+RR.replace('It* list','It20* list'),V1,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; r->n = IV(a); r->k = 0; r->list = 0; void* h = fn_0037a39c(M->ok, 0); if (!h) return 0; if (!r->n) return 1; {{u32 s = r->n * sizeof(It20); if (s) { r->list = (It20*)fn_00031c3c(h, s, 16, 0); if (!r->list) return 0; memset(r->list, 0, s); } else r->list = 0; return 1;||u32 s = r->n * 20; r->list = (It20*)get(h, s); if (!r->list) return 0; memset(r->list, 0, s); return 1;}}')
go(0x4b2218,HE+'struct It148 { char p[148]; };\n'+L('Rec','28 u16 n','32 It148* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; Rec* r = &M->recs[M->cur]; {{int||u32}} n = IV(a); if (!n) return 0; r->n = n; {{u32 s = n * 148; r->list = (It148*)get(h, s); if (r->list) memset(r->list, 0, s);||u32 s = n * 148; It148* p = (It148*)get(h, s); r->list = p; if (p) memset(p, 0, s);||u32 s = n * 148; r->list = (It148*)get(h, s); if (r->list and s) memset(r->list, 0, s);}} M->k = 0; return 1;')
go(0x495dd4,HE+'struct It24 { char p[24]; };\n'+L('M_','12 void* heap','16 It24* list','20 int n','24 int cur'),V1,'M->list = 0; M->n = 0; M->cur = 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {{int||u32}} n = IV(a); if (n) { {{M->list = (It24*)fn_00031c3c(h, n * 24, 16, 0); M->n = n; M->cur = 0; memset(M->list, 0, n * 24);||u32 s = n * 24; M->list = (It24*)fn_00031c3c(h, s, 16, 0); M->n = n; M->cur = 0; memset(M->list, 0, s);}} } return 1;')
go(0x420fc8,HE+L('Rec','4 int a','8 int* list','12 int n',size=44)+L('M_','8 void* heap','12 Rec* recs','20 int cur','28 int k'),V1,'if (!stub_00420a80(M, 1)) return 0; void* h = fn_0037a39c(M->heap, 0); Rec* r = &M->recs[M->cur]; {{int||u32}} n = IV(a++); int* p = (int*)fn_00031c3c(h, n * 4, 16, 0); if (!p) return 0; memset(p, 0, n * 4); {{r->n = n; r->list = p; r->a = IV(a);||r->list = p; r->n = n; r->a = IV(a);}} M->k = 0; return 1;',st('00420a80','M_* m, int k','bool'))
go(0x461ae4,L('Rec','46 u16 a','48 u16 b','50 u16 c','52 u8 d','53 u8 e','54 u8 f')+L('M_','0 int state'),V2,'Rec* r = stub_0045e7bc(M); if (!r) return 0; {{u16 x = IV(a++); u16 y = IV(a++); u8 z = IV(a++); u8 w = IV(a++); u16 u = n > 4 ? IV(a++) : 0; u8 v = n > 5 ? IV(a++) : 0;||int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = 0; if (n > 4) u = IV(a++); int v = 0; if (n > 5) v = IV(a++);||int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = n > 4 ? IV(a++) : 0; int v = n > 5 ? IV(a++) : 0;}} r->a = x; r->b = y; r->c = u; r->d = z; r->e = w; r->f = v; return 1;',st('0045e7bc','M_* m','Rec*'))
go(0x4b2ee4,HE+L('It','8 char* a','12 char* b','16 char* c',size=148)+L('Rec','28 u16 n','32 It* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; if (!r->list) return 0; if (!r->n) return 0; It* p = &r->list[M->k - 1]; char* x = fn_00041bd0(a++); char* y = fn_00041bd0(a++); char* z = fn_00041bd0(a++); {{p->a = x; p->b = y; p->c = z;||p->c = z; p->a = x; p->b = y;}} return 1;')
go(0x433f20,L('It','44 int a','48 int b','52 int c',size=60)+'struct Rec { int z; It* list; int w; };\n'+L('M_','0 int k','28 int cur','32 Rec* recs'),V2,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; It* p = &o->list[M->k]; if (n > 0) p->a = IV(a++); if (n > 1) { p->b = IV(a++); stub_00433b1c(M, p->b); } if (n > 2) { p->c = IV(a++); stub_00433ae0(M, p->c); } return 1;',st('00433b1c','M_* m, u32 x','int')+st('00433ae0','M_* m, u32 x','int'))
