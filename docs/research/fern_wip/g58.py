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
go(0x42871c,'struct Rec { u16 z; u16 y : 12, bits : 4; u16 q[4]; };\n'+L('M_','2892 Rec* recs','2898 u16 cur'),V2,'Rec* r = &M->recs[M->cur]; {{int i = 0; while (i < n) { if (IV(a++)) r->bits |= 1 << i; i++; }||for (int i = 0; i < n; i++) if (IV(a++)) r->bits |= 1 << i;}} return 1;')
P='struct P { int a, b, c; };\nstruct Rec { char p[8]; P v[9]; };\n'+L('M_','64 int cur','68 Rec* recs')
go(0x448964,P,'Value* a, {{int||u32}} n','if (!M->recs) return 0; {{Rec* r = &M->recs[M->cur]; for ({{int||u32}} i = 0; i != n; i++) r->v[i].a = IV(a++);||int c = M->cur; P* p = M->recs[c].v; for ({{int||u32}} i = 0; i != n; i++) { p->a = IV(a++); p++; } }} return 1;'.replace('{{int||u32}} i','II i')) if 0 else None
for t in ('int','u32'):
 for i in ('int','u32'):
  for b in ('Rec* r = &M->recs[M->cur]; for (%s i = 0; i != n; i++) r->v[i].a = IV(a++);','int c = M->cur; P* p = M->recs[c].v; for (%s i = 0; i != n; i++) { p->a = IV(a++); p++; }'):
   print(t,i,end=' '); go1(0x448964,P,'Value* a, %s n'%t,'if (!M->recs) return 0; '+b%i+' return 1;')
SETS=L('Rec','24 int v[5]',size=60)+'struct Set { char p[4]; Rec* recs; char p1[4]; };\n'+L('M_','0 u16 cur','28 int n','32 Set* sets')
for t in ('int','u32'):
 for i in ('int','u32'):
  for b in ('i < n && i < 5||r->v[i] = IV(a++);','i < n||if (i >= 5) break; r->v[i] = IV(a++);','i < n||if ((u32)i >= 5) break; r->v[i] = IV(a++);'):
   c,d=b.split('||'); print(t,i,c,end=' '); go1(0x434060,SETS,'Value* a, %s n'%t,f'if (!M->sets[M->n].recs) return 0; Rec* r = &M->sets[M->n].recs[M->cur]; for ({i} i = 0; {c}; i++) {{ {d} }} return 1;')
go(0x4309ac,U+'struct P { Any id; Any q; };\n'+L('M_','4 int cur','16 int pool','20 P v[9]'),'Value* a','int x = IV(a++); int y = IV(a); M_* m = M; {{P* p = &m->v[m->cur]; ||P* p = m->v + m->cur; }}{{p->q.i = m->pool + x{{||*4}}; p->id.i = y;||p->id.i = y; p->q.i = m->pool + x;}} m->cur++; return 1;'.replace('{{||*4}}',''))
go(0x421b58,U+L('Rec','8 Any* list',size=44)+L('M_','12 Rec* recs','20 int cur','28 int k'),V1,'if (!stub_00420a80(M, 1)) return 0; Any* p = &M->recs[M->cur].list[M->k]; {{p->i = 0;||*(int*)p = 0;||*(void**)p = 0;}} {{p->i = IV(a);||*(int*)p = IV(a);}} M->k++; return 1;',st('00420a80','M_* m, int k','bool'))
