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
G4='struct Gl { char p[4]; void* o; char q[172]; }'
CK=lambda b:f'struct C;\nstruct Gl {{ char p[180]; C* c; }};\nextern Gl G;\nstruct C {{ int a, b; u8 k; }};\n'
def two(a,nf,fldt,sz,s1):
  F=[('a','char*'),('b','int')]+[('cdefghij'[i],'float') for i in range(nf)]
  rec='struct Rec { '+' '.join(f'{t} {n};' for n,t in F)+' };\n'
  rd=' '.join(f'{t} x{n} = '+{'char*':'fn_00041bd0(a++)','int':'IV(a++)','float':'fn_00041b94(a++)'}[t]+';' for n,t in F)
  stt=' '.join(f'r->{n} = x{n};' for n,t in F)
  bb='int k = stub_00487988(G.c); Rec* l = stub_%s(G.c); int i = stub_004879c8(G.c); '%s1
  tl=rd+' '+stt+' stub_00487a08(G.c); return 1;'
  body='{{if (G.c->k) { '+bb+'if (!stub_00487454(G.c)) { Rec* r = &l[i]; if (r) { if (k) { '+tl+' } } } } return 0;||if (!G.c->k) return 0; '+bb+'if (stub_00487454(G.c)) return 0; Rec* r = &l[i]; if (!r) return 0; if (!k) return 0; '+tl+'||if (!G.c->k) return 0; '+bb+'if (stub_00487454(G.c)) return 0; Rec* r = &l[i]; if (r and k) { '+tl+' } return 0;}}'
  go(a,'struct M_;\n'+HE+CK(0).replace('{{u8||bool}}','u8')+rec,V1,body,st('00487988','C* m','int')+st(s1,'C* m','Rec*')+st('004879c8','C* m','int')+st('00487454','C* m','int')+st('00487a08','C* m','void'))
two(0x48934c,6,0,32,'004878e8'); two(0x488f24,8,0,40,'00487938')
