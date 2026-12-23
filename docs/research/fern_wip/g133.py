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
CO='extern "C" { int fn_00041b4c(Value*); float fn_00041b94(Value*); }\nstruct M_;\nstatic inline void rgb(float* c, Value* a) { for (int i = 0; i < 3; i++) { {{c[i] = fn_00041b4c(a) / 255.0f; a++;||c[i] = fn_00041b4c(a++) / 255.0f;}} } }\nstatic inline void xyz(float* c, Value* a) { for (int i = 0; i < 3; i++) { {{c[i] = fn_00041b94(a); a++;||c[i] = fn_00041b94(a++);}} } }\n'
OO=L('Obj','180 float c[3]','196 float d[3]','212 float e','216 float f','220 float g','224 float h','228 float i','232 float j')+'struct T_ { Obj* o; };\n'
CO=CO.replace("{{c[i] = fn_00041b4c(a) / 255.0f; a++;||c[i] = fn_00041b4c(a++) / 255.0f;}}","{{c[i] = fn_00041b4c(a++) / 255.0f;||c[i] = fn_00041b4c(a) / 255.0f; a++;}}")
B='o->e = fn_00041b94(a++); o->f = fn_00041b94(a++); rgb(o->c, a); {{o->h = fn_00041b94(a + 3); o->j = fn_00041b94(a + 4); o->g = fn_00041b94(a + 5); o->i = fn_00041b94(a + 6); rgb(o->d, a + 7);||a += 3; o->h = fn_00041b94(a++); o->j = fn_00041b94(a++); o->g = fn_00041b94(a++); o->i = fn_00041b94(a++); rgb(o->d, a);}}'
V='struct Quad { float v[4]; Quad() {} Quad(float a, float b, float c, float d) { v[0] = a; v[1] = b; v[2] = c; v[3] = d; } {{Quad(const float* p) { v[0] = p[0]; v[1] = p[1]; v[2] = p[2]; v[3] = 1.0f; }||}} };\n'
SZ['Quad']=16
UQ='union Quad { struct { float x, y, z, w; }; float v[4]; u32 u[4]; };\n'
MK='static inline Quad mk(const float* p) { Quad q; q.x = p[0]; q.y = p[1]; q.z = p[2]; q.w = 1.0f; return q; }\n'
SET='static inline void set(Quad& d, const float* p) { Quad q; q.x = p[0]; q.y = p[1]; q.z = p[2]; q.w = 1.0f; d = q; }\n'
SETV='static inline void set(Quad& d, float x, float y, float z) { Quad q; q.x = x; q.y = y; q.z = z; q.w = 1.0f; d = q; }\n'
CQ='union Quad { struct { float x, y, z, w; }; float v[4]; Quad() {} Quad(const float* p) { x = p[0]; y = p[1]; z = p[2]; w = 1.0f; } };\n'
CX='union Quad { struct { float x, y, z, w; }; float v[4]; Quad() {} Quad(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };\n'
def fm(d,p,k):
  return {0:f'{d} = mk({p});',1:f'set({d}, {p});',2:f'set({d}, {p}[0], {p}[1], {p}[2]);',3:f'{d} = Quad({p});',4:f'{d} = Quad({p}[0], {p}[1], {p}[2], 1.0f);',5:f'{{ Quad q; q.x = {p}[0]; q.y = {p}[1]; q.z = {p}[2]; q.w = 1.0f; {d} = q; }}'}[k]
PRE={0:UQ+MK,1:UQ+SET,2:UQ+SETV,3:CQ,4:CX,5:UQ}
G1='struct GG { u8 a, b, on; };\nextern GG G_g;\n'
import itertools
SZ['Quad']=16
Lt='struct Light { Quad c, p; void set(const float* a, const float* b) { p = Quad(a); c = Quad(b); } void set2(const float* a, const float* b) { Quad q(a); p = q; Quad r(b); c = r; } void setp(const Quad& a) { p = a; } void setc(const Quad& a) { c = a; } void vp(Quad a) { p = a; } void vc(Quad a) { c = a; } };\n'
SA1='((Light*)&o->a1)->set(p, c); ((Light*)&o->a2)->set(p, c);'
SA2='((Light*)&o->a1)->set2(p, c); ((Light*)&o->a2)->set2(p, c);'
SA3='((Light*)&o->a1)->setp(Quad(p)); ((Light*)&o->a1)->setc(Quad(c)); ((Light*)&o->a2)->setp(Quad(p)); ((Light*)&o->a2)->setc(Quad(c));'
SA4=SA3.replace('setp','vp').replace('setc','vc')
D=[('o->b1','p'),('o->a1','c'),('o->b2','p'),('o->a2','c')]
G1=G1.replace('a, b, on','a, b; bool on').replace('u8 a, b; bool','u8 a, b; bool')
for e in ('Quad({0})',):
 PP=UQ+MK if e[0]=='m' else CQ
 al=[]
 for bits in itertools.product((0,1),repeat=4):
  al.append(' '.join(('{ Quad q = %s; %s = q; }'%(e.format(p),d) if b else f'{d} = {e.format(p)};') for b,(d,p) in zip(bits,D)))
 al.append('Quad q1 = %s; o->b1 = q1; Quad q2 = %s; o->a1 = q2; Quad q3 = %s; o->b2 = q3; Quad q4 = %s; o->a2 = q4;'%tuple(e.format(p) for d,p in D))
 al.append('Quad q1 = %s; Quad q4; Quad q3; Quad q2; o->b1 = q1; q2 = %s; o->a1 = q2; q3 = %s; o->b2 = q3; q4 = %s; o->a2 = q4;'%tuple(e.format(p) for d,p in D))
 al=[al[12]]
 for w,A in enumerate(al):
  print(e,w,end=' ')
  go1(0x523bb0,FL+PP+Lt+G1+L('Obj','3476 Quad a1','3492 Quad b1','6372 Quad a2','6388 Quad b2')+'struct T_ { Obj* o; };\n'+CO.replace('{{c[i] = fn_00041b4c(a++) / 255.0f;||c[i] = fn_00041b4c(a) / 255.0f; a++;}}','c[i] = fn_00041b4c(a++) / 255.0f;').replace('{{c[i] = fn_00041b94(a); a++;||c[i] = fn_00041b94(a++);}}','c[i] = fn_00041b94(a++);'),'Value* a, int n, T_* t','if (!G_g.on) return 0; Obj* o = t->o; float c[3]; float p[3]; xyz(p, a); rgb(c, a + 3); '+A+' return 0;')
