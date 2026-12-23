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
XP=perm('r->n = n;','r->d = 1;','r->e = 1;')
go(0x4ad954,HE+'struct P { int a, b; };\nstruct Rec { int a, b, c; int n; u16 d, e; P* list; };\n'+L('M_','4 u16 k','72 void* heap','76 Rec* recs','84 int cur'),V1,'M_* m = M; if (!stub_004aaec8(m)) return 0; Rec* r = &m->recs[m->cur]; void* h = fn_0037a39c(m->heap, 0); {{u32||int}} n = IV(a++); '+XP+' r->a = 0; r->b = 0; r->list = 0; r->a = IV(a++); r->b = IV(a++); {{r->list = (P*)fn_00031c3c(h, n * 8, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, n * 8);||u32 s = n * 8; r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);}} {{m||M}}->k = 0; return 1;',st('004aaec8','M_* m','bool'))
go(0x490294,HE+'struct It { char p[20]; };\nstruct Rec { {{u16||short}} n; It* list; {{int||Any}} c; int z; };\n'.replace('||Any','||float')+L('M_','0 int k','40 void* heap','44 int n','48 {{int||u32}} cur','52 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; IV(a++); int y = IV(a++); {{int||u16}} z = IV(a++); {{Rec* l = M->recs; Rec* r = &l[M->cur++];||Rec* r = &M->recs[M->cur++];||int k = M->cur++; Rec* r = &M->recs[k];}} r->c = y; r->n = z; {{u32 s = r->n * sizeof(It); if (r->n) { r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;||if (r->n) { u32 s = r->n * sizeof(It); r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(r->list, 0, s); } else r->list = 0;}} M->k = 0; return 1;')
