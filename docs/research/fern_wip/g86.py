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
SA=''
TC='union Sl { int i; float f; };\nstruct T2 { u32 r[3]; };\nstruct T_ { Obj* o; };\n'
# 0052452c
C3='{ {{o->%s[i] = fn_00041b4c(a) / 255.0f; a++;||o->%s[i] = IV(a++) / 255.0f;}} }'
go(0x52452c,FL+L('Obj','180 float c[3]','196 float d[3]','212 float e','216 float f','220 float g','224 float h','228 float i','232 float j')+'struct T_ { Obj* o; };\nstruct M_;\n','Value* a, int n, T_* t','Obj* o = t->o; if (n != 12) return 0; o->e = fn_00041b94(a++); o->f = fn_00041b94(a++); for (int i = 0; i < 3; i++) '+C3.replace('%s','c')+' o->h = fn_00041b94(a++); o->j = fn_00041b94(a++); o->g = fn_00041b94(a++); o->i = fn_00041b94(a++); for (int i = 0; i < 3; i++) '+C3.replace('%s','d')+' return {{0||1}};')
RB='r->d = IV(a++);'
def gen(a,nm,typ,cur,s1,s2,hd):
  go(a,'struct It { int a, b; void* c; int d; u16 e; u8 f, g; char p[40]; };\nstruct Rec { int id; It* list; int z; };\n'+typ,V1,hd+' {{p->a = x; p->b = y; p->c = c; p->d = f; p->e = w; p->f = z; p->g = q;||p->f = z; p->g = q; p->d = f; p->a = x; p->b = y; p->c = c; p->e = w;}} '+s1+'(M, (void*)c); '+s2+'(M, f); return 1;',st(s1[5:],'M_* m, void* x','int')+st(s2[5:],'M_* m, u32 x','int'))
VS='int x = IV(a++); int y = IV(a++); {{void* c = (void*)IV(a++);||int c_ = IV(a++); void* c = (void*)c_;}} int z = IV(a++); int q = IV(a++); int w = IV(a++); int f = IV(a++);'
SZ['It']=60
gen(0x4341b0,'',L('M_','0 u16 k','28 int cur','32 Rec* recs'),'','stub_00433b1c','stub_00433ae0','if (!M->recs[M->cur].list) return 0; It* p = &M->recs[M->cur].list[M->k]; '+VS)
# two tables
W='if (M->mode) { It* p = &M->r2[M->c2].list[M->k]; @ } else { It* p = &M->r1[M->c1].list[M->k]; @ } return 1;'
A=VS.replace('{{void* c = (void*)IV(a++);||int c_ = IV(a++); void* c = (void*)c_;}}','void* c = (void*)IV(a++);')+' p->f = z; p->g = q; p->d = f; p->a = x; p->b = y; p->c = c; p->e = w; stub_00449868(M, c); stub_0044993c(M, f);'
go(0x44c4dc,'struct It { int a, b; void* c; int d; u16 e; u8 f, g; char p[40]; };\nstruct Rec { int id; It* list; int z; };\n'+L('M_','4 u16 k','8 {{bool||int}} mode','52 int c1','56 Rec* r1','68 int c2','72 Rec* r2'),V1,'{{'+W.replace('@',A)+'||It* p; if (M->mode) p = &M->r2[M->c2].list[M->k]; else p = &M->r1[M->c1].list[M->k]; '+A+' return 1;}}',st('00449868','M_* m, void* x','int')+st('0044993c','M_* m, u32 x','int'))
