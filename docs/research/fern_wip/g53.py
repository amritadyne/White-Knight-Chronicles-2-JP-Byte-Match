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
go(0x444970,'struct Lst { int v[5]; void clr() { v[0] = 0; v[1] = 0; v[2] = 0; v[3] = 0; v[4] = 0; } };\nstruct Rec { int a; Lst v; u8 n; {{void clr() { a = 0; n = 0; v.clr(); }||void clr() { v.clr(); a = 0; n = 0; }||void clr() { a = 0; v.clr(); n = 0; }}} };\n'.replace('}}} };','} }} };')+L('M_','68 int cur','72 Rec* recs'),V2,'if (!stub_00442f2c(M)) return 0; if (n < 2) return 0; Rec* r = &M->recs[M->cur]; if (!r) return 0; r->clr(); r->a = IV(a++); r->n = n - 1; {{for (int i = 0; (u8)i < r->n; i++) r->v.v[(u8)i]||for (char i = 0; i < r->n; i++) r->v.v[i]||for (u8 i = 0; i != r->n; i++) r->v.v[i]||for (u32 i = 0; (u8)i < r->n; ++i) r->v.v[(u8)i]||int m = r->n; for (u8 i = 0; i < r->n; i++) r->v.v[i]||for (u8 i = 0; i < (int)r->n; i++) r->v.v[i]||for (u8 i = 0; (int)i - r->n < 0; i++) r->v.v[i]}} = IV(a++); M->cur++; return 1;',st('00442f2c','M_* m','bool'))
T='{{int||char*}}'
import itertools
F='abcdef'; of=dict(zip(F,(20,108,128,132,136,140))); V=dict(zip(F,'xyzwuv'))
for o in ('abcdef','afbcde','fabcde'):
  go(0x494c14,L('Rec',*['%d {{int||char*}} %s'%(of[f],f) for f in F],size=152)+MQ,V1,RQ+'Rec* r = &M->recs[M->cur]; int x = IV(a++); int y = IV(a++); int z = IV(a++); int w = IV(a++); int u = IV(a++); int v = IV(a); '+' '.join('r->%s = (__typeof__(r->%s))%s;'%(c,c,V[c]) for c in o)+' return 1;')
