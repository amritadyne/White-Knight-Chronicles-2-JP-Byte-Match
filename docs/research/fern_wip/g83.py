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
def ar(a,o):
  go(a,HE+'struct It { char p[32]; };\n'+L('Mg',*[f'{o} void* heap',f'{o+4} It** a',f'{o+8} int* n',f'{o+12} int* k'])+'struct M_ { Mg* m; char p[2]; u8 k; };\nextern M_ G;\n',V1,'u8 i = IV(a++); int n = IV(a++); if (i >= 10) return 0; {{if (!G.m->a) return 0; if (!G.m->n) return 0; if (!G.m->k) return 0;||if (!G.m->a or !G.m->n or !G.m->k) return 0;}} {{G.m->n[i] = 0; G.m->a[i] = 0; G.m->k[i] = 0;||G.m->a[i] = 0; G.m->n[i] = 0; G.m->k[i] = 0;}} if (!G.m->heap) return 0; void* h = fn_0037a39c(G.m->heap, 0); if (!h) return 0; G.m->n[i] = n; if (n) { {{u32 s = n * sizeof(It); G.m->a[i] = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(G.m->a[i], 0, s);||G.m->a[i] = (It*)fn_00031c3c(h, n * sizeof(It), 16, 0); fn_00bc2f30(G.m->a[i], 0, n * sizeof(It));}} } G.k = i; return 1;')
for a,o in ((0x4af6a0,32),(0x4af83c,16),(0x4af9d8,0)): ar(a,o)
go(0x470194,HE+'struct It { char p[104]; };\n'+L('M_','0 It* ca','4 int* cn','8 int* ck','12 void* heap','16 int* n','20 int* k','24 It** a'),V1,'M_* m = M; if (!m) return 0; if (!m->heap) return 0; if (!m->n) return 0; if (!m->k) return 0; if (!m->a) return 0; u32 i = IV(a++); int n = IV(a++); if (n <= 0) return 0; if (i >= 18) return 0; void* h = fn_0037a39c(m->heap, 0); if (!h) return 0; {{u32 s = n * sizeof(It); m->a[i] = (It*)fn_00031c3c(h, s, 16, 0); if (!m->a[i]) return 0; fn_00bc2f30(m->a[i], 0, s);||m->a[i] = (It*)fn_00031c3c(h, n * sizeof(It), 16, 0); if (!m->a[i]) return 0; fn_00bc2f30(m->a[i], 0, n * sizeof(It));}} m->n[i] = n; m->k[i] = 0; '+perm('m->ca = m->a[i];','m->cn = &m->n[i];','m->ck = &m->k[i];')+' return 1;')
go(0x2a31dc,HX+FL+'struct Rec { u32 id; float a, b, c, d, e; };\nstruct M_ { char p[4]; int cur; Rec* recs; };\nextern M_ G;\n',V2,'{{if (n < 6) return 0; @ return 1;||int ret = 0; if (n > 5) { @ ret = 1; } return ret;||if (n > 5) { @ return 1; } return 0;}}'.replace('@','G.recs[G.cur].id = fn_000769b4(&H_, fn_00041bd0(&a[0]), 0, -1, 0, 0); G.recs[G.cur].a = FV(&a[2]); G.recs[G.cur].b = FV(&a[3]); G.recs[G.cur].c = FV(&a[4]); G.recs[G.cur].d = FV(&a[5]); G.recs[G.cur].e = -1.0f; G.cur++;'.replace('FV(','fn_00041b94(')))
nw(0x47a9a8,152,('0 Any a','4 int b','8 int n','12 It* list'),16,4,0,'r->a.s = s_; r->b = y; {{if (z) { u32 s = z * sizeof(It); It* p = (It*)fn_00031c3c(h, s, 16, 0); r->n = z; r->list = p; fn_00bc2f30(p, 0, s); } else { r->n = 0; r->list = 0; }||u32 s = z * sizeof(It); It* p = (It*)get(h, s); r->n = z; r->list = p; if (s) fn_00bc2f30(p, 0, s);||It* p; u32 s = z * sizeof(It); if (z) { p = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); } else p = 0; r->n = z; r->list = p;||if (z) { u32 s = z * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); r->n = z; fn_00bc2f30(r->list, 0, s); } else { r->n = 0; r->list = 0; }}}'.replace('0; }}}','0; } }}'))
go(0x47af2c,HE+SA+'struct It { char p[8]; };\nstruct Rec { {{Any a; int b, n;||Any a, b; int n;||char* a; int b, n;||char* a; Any b; int n;}} It* list; };\n'+L('M_','4 int k','92 void* heap','96 int n','100 int cur','108 Rec* recs'),V1,'if (!M->heap) return 0; if (!M->recs) return 0; if (!M->n) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; Rec* r = &M->recs[M->cur]; {{char* s_ = fn_00041bd0(a++); int y = IV(a++); int z = IV(a++);||int y; char* s_ = fn_00041bd0(a++); y = IV(a++); int z = IV(a++);}} {{*(int*)&r->b = y; *(char**)&r->a = s_;||*(char**)&r->a = s_; *(int*)&r->b = y;}} r->n = 0; r->list = 0; if (z) { r->n = z; u32 s = z * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } M->k = 0; return 1;')
