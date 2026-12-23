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
go(0x42871c,'struct B4 { u16 y : 12, bits : 4; };\nstruct Rec { u16 z; B4 b; int q, w; };\n'+L('M_','2892 Rec* recs','2898 u16 cur'),V2,'Rec* r = &M->recs[M->cur]; {{int i = 0; while (i < n) { if (IV(a++)) r->b.bits |= 1 << i; i++; }||for (int i = 0; i < n; i++) if (IV(a++)) r->b.bits |= 1 << i;}} return 1;')
P='struct P { int a, b, c; };\nstruct Rec { char p[8]; P v[9]; };\n'+L('M_','64 int cur','68 Rec* recs')
go(0x448964,P,V2,'if (!M->recs) return 0; {{Rec* r = &M->recs[M->cur]; for (int i = 0; {{n != i||i != n}}; i++) r->v[i].a = IV(a++);||P* p = M->recs[M->cur].v; for (int i = 0; {{n != i||i != n}}; i++) { p->a = IV(a++); p++; }||int c = M->cur; P* p = M->recs[c].v; for (int i = 0; {{n != i||i != n}}; i++) { p->a = IV(a++); p++; }}} return 1;'.replace('{{n != i||i != n}}','n != i').replace('p++; }}}','p++; } }}'))
go(0x4309ac,U+'struct P { Any id; Any q; };\n'+L('M_','4 int cur','16 {{int*||int}} pool','20 P v[9]'),'Value* a','int x = IV(a++); int y = IV(a); {{P* p = &M->v[M->cur]; ||M_* m = M; P* p = &m->v[m->cur]; }}{{p->q.i = (int)&((int*)M->pool)[x]; p->id.i = y;||p->id.i = y; p->q.i = (int)&((int*)M->pool)[x];||p->q.i = (int)&((char*)M->pool)[x]; p->id.i = y;||p->id.i = y; p->q.i = (int)&((char*)M->pool)[x];}} M->cur++; return 1;')
go(0x421b58,U+L('Rec','8 {{Any||u32||int}}* list',size=44)+L('M_','12 Rec* recs','20 int cur','28 int k'),V1,'if (!stub_00420a80(M, 1)) return 0; {{*(int*)&M->recs[M->cur].list[M->k] = 0; int v = IV(a); *(int*)&M->recs[M->cur].list[M->k] = v; M->k++;||*(int*)&M->recs[M->cur].list[M->k] = IV(a); M->k++;||int* p = (int*)&M->recs[M->cur].list[M->k]; *p = IV(a); M->k++;||int* p = (int*)&M->recs[M->cur].list[M->k++]; *p = IV(a);}} return 1;',st('00420a80','M_* m, int k','bool'))
go(0x434060,L('Rec','24 int v[5]',size=60)+'struct Set { char p[4]; Rec* recs; char p1[4]; };\n'+L('M_','0 u16 cur','28 int n','32 Set* sets'),'Value* a, {{int||u32}} n','if (!M->sets[M->n].recs) return 0; Rec* r = &M->sets[M->n].recs[M->cur]; {{for (int i = 0; i < n; i++) { if ({{(u32)i >= 5||i >= 5}}) break; r->v[i] = IV(a++); }||for (u32 i = 0; i < n and i < 5; i++) r->v[i] = IV(a++);||for (int i = 0; i < n and i < 5; i++) r->v[i] = IV(a++);||for (u32 i = 0; i < n; i++) { if (i < 5) r->v[i] = IV(a++); else break; }}} return 1;'.replace('{{(u32)i >= 5||i >= 5}}','i >= 5').replace('break; }}}','break; } }}'))
go(0x4946d0,U+L('Rec','120 u8 a','121 u8 b','122 u8 c','124 Any d',size=152)+L('M_','28 void* ok','32 Rec* recs','36 int n','40 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a); {{r->a = x; r->b = y; r->c = z; r->d.i = w;||r->a = x; r->d.i = w; r->b = y; r->c = z;||r->d.i = w; r->a = x; r->b = y; r->c = z;}} return 1;')
