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

for nn in ('int c = n; if (c > 30) c = 30;','int c = n > 29 ? 30 : n;','int c = n; if (c >= 30) c = 30;','int c = MIN(n, 30);','int c; if (n > 29) c = 30; else c = n;'):
  go(0x45a1f8,'static inline int MIN(int a, int b) { return a < b ? a : b; }\nstruct Rec { int v[30]; };\n'+L('M_','0 void* ok','24 Rec* recs','68 int cur'),V2,'if (!M->ok) return 0; if (!M->recs) return 0; Rec* r = &M->recs[M->cur]; '+nn+' for (int i = 0; {{i < c||c > i}}; i++) { u32 v = IV(a++); r->v[i] = stub_0045a01c(M, v); } M->cur++; return 1;',st('0045a01c','M_* m, u32 v'))
go(0x422894,L('Rec','0 int a','4 char* p','8 u16 c','10 u8 b',size=12)+L('M_','16 Rec* recs','24 int cur','28 char* base','64 int k'),V2,'if (!stub_00421d20(M)) return 0; Rec* r = &M->recs[M->cur]; r->a = IV(a++); r->b = IV(a++); {{r->c = 100; r->p = M->base + M->k * 8;||r->p = M->base + M->k * 8; r->c = 100;}} if (n > 2) r->c = IV(a); return 1;',st('00421d20','M_* m','bool'))
go(0x4373bc,'struct Col { {{char* v[3];||union { char* v[3]; int i[3]; };}} };\n'+L('Rec','24 Col c',size=104)+L('M_','32 Rec* recs','40 int cur'),V2,'if (!stub_00436534(M, -1)) return 0; Rec* r = &M->recs[M->cur]; {{Col c = {0}; ||Col c; __builtin_memset(&c, 0, 12); ||Col c = {{0}}; }}c.v[0] = fn_00041bd0(a++); if (n > 1) c.v[1] = fn_00041bd0(a++); if (n > 2) c.v[2] = fn_00041bd0(a); r->c = c; return 1;'.replace('||Col c = {{0}}; ',''),st('00436534','M_* m, int k','bool'))
SO='struct Snd { u8 z, on, busy, y; int id; {{u8||bool}} st; };\nstruct G_ { char p[180]; Snd* s; };\nextern G_ GG;\nstruct M_ { int z; };\n'
ss=st('00487454','Snd* s','Snd*')+'static __attribute__((noinline)) void stub_004873f8(Snd* s, u32 id) { asm(""); }\nstatic __attribute__((noinline)) void stub_00488148(Snd* s, {{u32||int}} v) { asm(""); }\n'.replace('{{u32||int}}','u32')
H_='GG.s->id = -1; {{GG.s->st = 0; if (!stub_00487454(GG.s)) return 0;||Snd* s = GG.s; s->st = 0; if (!stub_00487454(s)) return 0;}} u32 v = IV(a++); u32 id = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); stub_004873f8(GG.s, id); '
for a in (0x48a7d8,0x48a8f4):
  go(a,HX+SO,V1,H_+'{{Snd* q = GG.s; q->st = 0; if (q->on) { q->st = 1; return 0; } if (q->busy) { q->st = 1; return 0; }||Snd* q = GG.s; q->st = 0; if (q->on or q->busy) { q->st = 1; return 0; }||GG.s->st = 0; Snd* q = GG.s; if (q->on) { q->st = 1; return 0; } if (q->busy) { q->st = 1; return 0; }}} stub_00488148(q, v); return 1;',ss)
go(0x48b45c,HX+SO,V1,H_+'{{Snd* q = GG.s; q->st = 0; if (q->id == 3 && !q->busy) { q->st = 1; return 0; }||Snd* q = GG.s; q->st = 0; if (q->id == 3) if (!q->busy) { q->st = 1; return 0; }}} stub_00488148(q, v); return 1;',ss)
go(0x49b050,TAB.replace('int fn','void* fn')+U+L('Rec','0 int a','4 int b','8 void* c',size=12)+L('M_','0 void* ok','44 Rec* recs','48 int n','52 int cur'),V1,'if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; Rec* r = {{&M->recs[M->cur]||(Rec*)(M->cur * 12 + (u32)M->recs)}}; int x = IV(a++); int y = IV(a++); char* s = fn_00041bd0(a); r->a = x; r->b = y; r->c = fn_0003f3ec(s, s); M->cur++; return 1;')
go(0x4b2b3c,HE+U+L('Sub','0 Any a','4 u16 b',size=148)+L('Rec','28 u16 n','32 Sub* list',size=36)+L('M_','0 int k','8 void* heap','12 int n','16 int cur','20 Rec* recs'),V1,'if (!M->recs) return 0; if (!M->n) return 0; if (!M->heap) return 0; if (!fn_0037a3c4(M->heap, 1)) return 0; if (!M->recs[M->cur].list) return 0; if (!M->recs[M->cur].n) return 0; {{int k = M->k++; Sub* r = &M->recs[M->cur].list[k];||Sub* r = &M->recs[M->cur].list[M->k]; M->k++;}} {{int x = IV(a++); int y = IV(a); r->a.i = x; r->b = y;||int x = IV(a); int y = IV(a + 1); r->a.i = x; r->b = y;||int x = IV(&a[0]); int y = IV(&a[1]); r->a.i = x; r->b = y;}} return 1;')
FX='{{for (int i = 0; i < 3; i++) c[i] = IV(a++) / 255.0f;||for (int i = 0; i < 3; i++) c[i] = (float)IV(&a[i]) / 255.0f;||float* p = c; for (int i = 0; i < 3; i++) p[i] = IV(a++) / 255.0f;||for (int i = 0; i < 3; i++) *(c + i) = IV(a++) / 255.0f;||int i = 0; do { c[i] = IV(a++) / 255.0f; } while (++i != 3);}}'
go(0x522b7c,'struct V4 { float v[4]; V4(float a, float b, float c, float d) { v[0] = a; v[1] = b; v[2] = c; v[3] = d; } };\n'+'struct Q { char p[3140]; {{V4 c;||float c[4];}} };\n'+'struct T_ { Q* q; };\nstruct G_ { char p[2]; u8 on; };\nextern G_ GG;\nstruct M_ { int z; };\n','Value* a, int n, T_* t','if (!GG.on) return 0; Q* q = t->q; float c[3]; '+FX+' {{V4 v(c[0], c[1], c[2], 1.0f); *(V4*)&q->c = v;||*(V4*)&q->c = V4(c[0], c[1], c[2], 1.0f);}} return 0;')
