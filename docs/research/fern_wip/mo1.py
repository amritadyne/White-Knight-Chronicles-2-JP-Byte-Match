from mn1 import SC,E,CO
from mab import *; F.clear()
from mam import main
import itertools as it, subprocess
FNM=subprocess.run(['python3','%s/tocs.py'%__import__('os').environ['S'],'00b76a1c'],capture_output=True,text=True).stdout
import re
FNM=re.search(r"'(d:/project[^']*)",FNM).group(1)
CO=CO.replace('lbl_CO','lbl_01552ac0')
SI='extern "C" u32 fn_00b63da8(const char*);\n'
P1=[];P2=[]
for nw in ('u32 u = used + sizeof(N); N* n = 0; if (cap > u) { n = (N*)(buf + used); used = u; new (n) N; } return n;',):
 pass
PN='inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'
for ctor in ('N() : id(0), a(0), b(0), nx(0) {}','N() { nx = 0; id = 0; a = 0; b = 0; }'):
 for al in ('void* g(u32 s) { u32 u = used + s; if (cap <= u) return 0; char* p = buf + used; used = u; return p; }','void* g(u32 s) { u32 u = used + s; void* p = 0; if (cap > u) { p = buf + used; used = u; } return p; }'):
  for tl in ('if (t->first == 0) t->first = n; else t->last->nx = n; t->last = n; t->cnt++;','if (t->first) { t->last->nx = n; } else { t->first = n; } t->last = n; t->cnt++;','if (t->first) { t->last->nx = n; t->last = n; t->cnt++; } else { t->cnt++; t->first = n; t->last = n; }'):
   P1.append(PN+SI+'struct N { u32 id; int a, b; N* nx; %s }; struct Ar { char* buf; u32 cap, used; %s }; struct T { int x[8]; int cnt; N* first; Ar ar; N* last; };\nvoid f(T* t, const char* s) { N* n = new (t->ar.g(sizeof(N))) N; n->id = fn_00b63da8(s); %s }'%(ctor,al,tl))
  for tl in ('if (t->g->first == 0) t->g->first = n; else t->last->nx = n; t->last = n; t->g->cnt++;','G* g = t->g; if (g->first) t->last->nx = n; else g->first = n; t->last = n; g->cnt++;','if (t->g->first) t->last->nx = n; else t->g->first = n; t->last = n; t->g->cnt++;'):
   P2.append(PN+SI+'struct N { u32 id; int a, b, c, d; N* nx; %s }; struct Ar { char* buf; u32 cap, used; %s }; struct G { int x; int cnt; N* first; }; struct T { int x[10]; Ar ar; G* g; N* last; };\nvoid f(T* t, const char* s) { N* n = new (t->ar.g(sizeof(N))) N; n->id = fn_00b63da8(s); %s }'%(ctor.replace('b(0)','b(0), c(0), d(0)').replace('b = 0;','b = 0; c = 0; d = 0;'),al,tl))
C('00b5d114','P1TPKc',*P1); C('00b5d024','P1TPKc',*P2)
SC2=SC.replace('u64 a, u64 b, int k','u64 a, u64 b, int k')
C('00b31258','iiPviS_' if 0 else 'jjPvii',*[SC+'extern "C" int fn_00bcc1d0(const char*, ...); extern "C" void* fn_00bcdf30(int, int); extern "C" int fn_01059448(void*, void*, int, int, int); extern void* gs __asm__("lbl_01550c28");\nvoid f(%s a, %s b, void* c, int d, int e) { int r = %s; if (r) { fn_00bcc1d0("sys_spu_initialize(%%d, %%d) failed : %%d\\n", a, b, r); return; } gs = fn_00bcdf30(128, 4096); r = fn_01059448(gs, c, d, e, 0); if (r) fn_00bcc1d0("cellSpursInitialize() failed : %%d\\n", r); }'%(ty,ty,cl) for ty in ('u32',) for cl in ('sc4(a, b, 169)','sc4((u16)a, (u16)b, 169)')])
RG='extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*);\nstruct E { u32 v; int y; u8 b; }; struct T { u32 n; int y; E* e; u32 id; int z[2]; u32 rd, wr; int lk[4]; };\n'
C('00b33ab4','P1TPjPhS1_',*[RG+'u32 f(T* t, u32* a, u8* b, u32* i) { %s }'%b for b in (
 'fn_0105af08(t->lk, 0); *a = 0; u32 r = 0; u32 j = (t->rd + 1) % t->n; if (t->wr != j) { E* e = &t->e[j]; *i = j; *a = t->id; r = e->v; *b = e->b; e->b = 0; } fn_0105af28(t->lk); return r;',
 'fn_0105af08(t->lk, 0); *a = 0; u32 j = (t->rd + 1) % t->n; u32 r = 0; if (j != t->wr) { *i = j; *a = t->id; E& e = t->e[j]; r = e.v; *b = e.b; e.b = 0; } fn_0105af28(t->lk); return r;')])
C('00b33998','P1TPjS1_',*[RG+'u32 f(T* t, u32* a, u32* i) { %s }'%b for b in (
 '*a = 0; fn_0105af08(t->lk, 0); u32 r = 0; E* e = &t->e[t->wr]; u32 j = (t->wr + 1) % t->n; if (j != t->rd) { *i = t->wr; r = e->v; *a = t->id; t->e[t->wr].b = 0; } fn_0105af28(t->lk); return r;',
 '*a = 0; fn_0105af08(t->lk, 0); u32 w = t->wr; u32 r = 0; u32 j = (w + 1) % t->n; if (j != t->rd) { *i = w; *a = t->id; r = t->e[w].v; t->e[t->wr].b = 0; } fn_0105af28(t->lk); return r;',
 '*a = 0; fn_0105af08(t->lk, 0); u32 w = t->wr; u32 r = 0; u32 j = (w + 1) % t->n; if (j != t->rd) { *i = w; r = t->e[w].v; *a = t->id; t->e[t->wr].b = 0; } fn_0105af28(t->lk); return r;')])
C('00b59ccc','P1T',*[CO+'extern "C" int fn_00b79c10(void*, int, u32); extern "C" int fn_00b82fa0(char*);\nstruct H { int x[25]; char* p; }; struct T { int a; H* h; int y[242]; u32 z[1]; };\nstruct T2 { int a; H* h; int y; u32 st[31][32]; }; struct T3 { int a; H* h; u32 q[2]; int st[7][32]; u32 zz[%d]; int n; };\n'%22+'void f(T3* t) { }' ]) if 0 else None
ME='struct H { int x[25]; char* p; }; struct St { u32 v[32]; }; struct T { int a; H* h; int q; int y[22]; St s[7]; int w; int n; };\n'
for w in ():
 pass
P=[]
for pre in ('t->n--; if (t->n < 0) { ER t->n = 0; }','if (--t->n < 0) { ER t->n = 0; }','t->n--; if (t->n < 0) { ER }'):
 for lp in ('H* h = t->h; for (int i = 0; i < 32; i++) fn_00b79c10(h, i, t->s[t->n].v[i]); fn_00b82fa0(h->p + 24);','for (int i = 0; i < 32; i++) fn_00b79c10(t->h, i, t->s[t->n].v[i]); fn_00b82fa0(t->h->p + 24);'):
  P.append(CO+'extern "C" int fn_00b79c10(void*, int, u32); extern "C" int fn_00b82fa0(char*);\nstruct H { int x[25]; char* p; }; struct St { u32 v[32]; }; struct T { int a; H* h; int y[25 - 3 + 4 - 2]; char z[0]; }; struct T2 { int a; H* h; int w; St s[7]; int k[14]; int m[9]; int n; };\n'.replace('int k[14]; int m[9];','int k[15];')+'void f(T2* t) { %s }'%(pre.replace('ER','fn_00c6b7a8(fn_00c61740(fn_00c61740(co, "[me] meRenderEngine::PopRenderState error : "), "stack under flow"));')+lp))
C('00b59ccc','P2T2',*P)
AS='''fn_00c61740(co, "************Debug assertion Failure************\\n"); fn_00c61740(fn_00c61740(co, "Equation [ "), "GetSize() >= p_cmd->GetUsedSize() ]\\n"); fn_00c61740(fn_00c61740(fn_00c61740(co, "File [ "), FN), " ]\\n"); fn_00c61740(fn_00c6d290(fn_00c61740(co, "Line [ "), 29), " ]\\n");'''.replace('FN)','%s)'%('"'+FNM+'"')).replace('@@','"%s"'%FNM)
C('00b76a1c','P1TS0_',*[CO+'extern "C" int fn_00bc8580(void*, void*, u32); extern "C" void* fn_00c6d290(void*, int);\nstruct R { u32 b, e, c; }; struct T { int x[5]; R* r; %s };\nvoid f(T* t, T* s) { %s }'%(m,b) for m in ('u32 siz() { return r->e - r->b; } u32 use() { return r->c - r->b; }',) for b in ('u32 n = s->r->c - s->r->b; if (t->r->e - t->r->b < n) { '+AS+' } fn_00bc8580((void*)t->r->b, (void*)s->r->b, n);','if (t->siz() < s->use()) { '+AS+' } fn_00bc8580((void*)t->r->b, (void*)s->r->b, s->use());')])
VT='extern int va[] __asm__("lbl_013668f0"); extern int vb[] __asm__("lbl_013668c8");\n'
C('00b25fc0','P1Tjh',*[ 'struct I { u32 n; u32 off; }; struct E { u8 b; int x[4]; }; struct Rt { char x[1]; };\nstruct Rl { u32 h; int o; }; extern "C" int fn_00b2efcc(void*);\nstruct T { int x[2]; Rl r; };\nvoid f(T* t, u32 i, u8 v) { %s }'%b for b in ('char* p = (char*)fn_00b2efcc(&t->r); I* q = (I*)(p + t->r.o); if (i < q->n) ((E*)(p + q->off))[i].b = v;','int p = fn_00b2efcc(&t->r); I* q = (I*)(p + t->r.o); if (q->n > i) ((E*)(p + q->off))[i].b = v;','char* p = (char*)fn_00b2efcc(&t->r); I* q = (I*)(p + t->r.o); if (i < q->n) (p + q->off)[i * 20] = v;')])
FL='extern "C" float fn_00bcd260(char*); extern "C" int fn_00bc9020(char*);\n'
HD='struct Nd { char x[7]; signed char k0; }; struct Dt { signed char a0, a1; signed char ty; char p[5]; u8 b[4]; char q[32]; float u, v; char tail[16]; }; struct Bk { int x[7]; char* d; }; struct Tb { int x[6]; Bk** b; }; struct Ix { Tb* t; int b; int i; }; struct En { char x[68]; };\n'
gg=['Bk* k = (*x)->t->b[(*x)->b]; Dt* d = (Dt*)(k->d + (*x)->i * 68);','Ix* p = *x; Dt* d = (Dt*)(p->t->b[p->b]->d + p->i * 68);','Ix* p = *x; Dt* d = &((Dt*)p->t->b[p->b]->d)[p->i];']
HD=HD.replace('char tail[16];','int tail[4];')
C('00b241a4','PciPP2Ix',*[FL+HD+'int f(char* s, int n, Ix** x) { %s %s return 1; }'%(g,b) for g in gg for b in ('if (n > 0) d->b[0] = fn_00bc9020(s); if (n > 1) d->b[1] = fn_00bc9020(s + 8); if (n > 2) d->b[2] = fn_00bc9020(s + 16); if (n > 3) d->b[3] = fn_00bc9020(s + 24);',)])
C('00b2429c','PciPP2Ix',*[FL+HD+'extern "C" int fn_00bcdc80(const char*, ...); extern char er[] __asm__("lbl_0120b2d8");\nint f(char* s, int n, Ix** x) { %s %s }'%(g,b) for g in gg for b in ('switch (d->ty) { case 1: fn_00bcdc80(er); return 0; case 2: d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); return 1; } return 0;','int r = 0; switch (d->ty) { case 1: fn_00bcdc80(er); r = 0; break; case 2: d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); r = 1; break; } return r;')])
if __name__=='__main__': main()
