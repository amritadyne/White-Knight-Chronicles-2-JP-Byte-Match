exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['V4']=16; SZ['float']=4; SZ['Sub4']=4
HE='extern "C" void* fn_0037a3c4(void*, int);\n'
HX='extern "C" u32 fn_000769b4(void*, char*, int, int, int, int);\nstruct Obj_ { int x; };\nextern Obj_ H_;\n'
TAB='extern "C" int fn_0003f3ec(char*, char*);\n'
for a in (0x43beb0,):
  go1(a,TAB+'struct Rec { char p[24]; {{int h : 16; int f : 1; int l : 15;||u32 h : 16; bool f : 1; u32 l : 15;||int h : 16; bool f : 1; int l : 15;}} int id; char q[24]; void set({{bool||int||u8}} v) { {{f = v||f = v & 1||f = v != 0}}; } };\n'+L('M_','4 Rec* recs','12 int cur'),V2,'Rec* r = &M->recs[M->cur]; char* s = fn_00041bd0(a++); r->id = fn_0003f3ec(s, s); {{if (n > 1 && IV(a)) r->set(1); else r->set(0); return 1;||int v = n > 1 ? IV(a) : 0; r->set(v != 0); return 1;||r->set(n > 1 && IV(a)); return 1;}}')
def G(q,w,call,sets): return q+w+'{{TT bad = w->EE; if (bad) return 0; if (!CALL) { w->bad = 1; return 0; } SETS return 1;||TT bad = w->EE; if (bad == 1) return 0; if (!CALL) { w->bad = 1; return 0; } SETS return 1;}}'.replace('CALL',call).replace('SETS',sets).replace('TT','{{int||u8||bool||u32||signed char}}').replace('EE','{{bad||isBad()}}')
W='struct W { union { u64 v; struct { u64 bad : 1, z : 63; }; }; {{u8||signed char||int}} isBad() { return {{bad||v >> 63||bad == 1||bad != 0}}; } };\n'
for a,c,f in ((0x1a2180,'001a098c',(36,)),):
  go1(a,L('Q',*[f'{o} int f{o}' for o in f])+W+'struct M_ { int z; };\n','Value* a, int n, int k',G('Q* q = stub_0019fd0c(k); ','W* w = stub_0019fd14(k); ','stub_%s(w, IV(a))'%c,' '.join(f'q->f{o} = 0;' for o in f)),st('0019fd14','int k','W*')+st('0019fd0c','int k','Q*')+st(c,'W* w, int v','bool'))
