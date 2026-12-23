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
FV=lambda v:f'fn_00041b94({v})'; SV=lambda v:f'fn_00041bd0({v})'
SZ['Ent']=12
go(0x440ee0,'extern "C" void fn_00bc2ee0(void*, void*, u32);\n'+HE+'struct Ent { int id; u8 on, a, b; s8 c; u16 first, num; void init() { id = 0; on = 0; a = 0; b = 0; c = -1; first = 0; num = 0; } };\nstruct M2_;\nstatic __attribute__((noinline)) bool stub_0043ffbc(M2_* m) { asm(""); return (bool)1; }\n\nstruct M2_ { char p[4]; u32 max; u32 cur; Ent* e; char q[12]; int* pool; u32 pmax; u32 pcur; bool ok() { return stub_0043ffbc(this) and cur < max; } Ent* get() { if (!stub_0043ffbc(this)) return 0; if (cur >= max) return 0; Ent* e = &this->e[cur]; e->init(); return e; } };\nstruct M_ { int z; M2_* m; };\nextern M_ G_;\n',V2,'{{M2_* m = G_.m; if (!stub_0043ffbc(m)) return 0; if (m->cur >= m->max) return 0; Ent* e = &m->e[m->cur]; e->init();||Ent* e = G_.m->get(); if (!e) return 0; e->init(); M2_* m;||Ent* e = G_.m->get(); if (!e) return 0; M2_* m;||if (!G_.m->ok()) return 0; Ent* e = &G_.m->e[G_.m->cur]; e->init(); M2_* m;}} e->on = IV(a++) != 0; e->id = IV(a++); if (!e->id) e->a = IV(a); a++; e->b = IV(a++); if (!e->on) e->c = IV(a); a++; if (n <= 5) return 0; n -= 5; int buf[4] = { 0, 0, 0, 0 }; int k = 0; for (int i = 0; i < n; i++) { int v = IV(a++); if (v) {{buf[k++] = v;||buf[k] = v, k++;}} } if (!k) return 0; {{m = G_.m; if (m->pcur + k > m->pmax) return 0; fn_00bc2ee0(m->pool + m->pcur, buf, k * 4); m = G_.m;||if (G_.m->pcur + k > G_.m->pmax) return 0; fn_00bc2ee0(&G_.m->pool[G_.m->pcur], buf, k * sizeof(int)); m = G_.m;}} e->num = k; e->first = m->pcur; m->cur++; m->pcur += k; return 1;')