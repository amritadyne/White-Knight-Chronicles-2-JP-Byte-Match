import os,sys,re
sys.path.insert(0,os.environ['S'])
from so import *
from s31x import *
w=sys.argv[1]
VB='''struct Hf { u32 z[8]; int ty; }; struct Wo { u32 z[29]; Hf* f; Hf* g; }; struct Sem; struct Jq; struct Cd { V4 q[5]; }; struct Rs { V4 q[5]; }; struct Jh { int n; u32 z[3]; }; struct Ve; struct Wc { '''+V(13)+''' virtual int bd(const Ve* v, const Hf* f, int fs, Cd* c, Rs* r); }; struct Ve { u32 z[15]; Wc* c; };
struct Jb { u8 ty, st, sp; u16 sz; short af; Jb(u8 t, u8 s, u16 z) : ty(t), st(s), sz(z), af(-1) {} };
'''
if w=='1':
  solve('00f55ff8','_ZN2Vm2bdEPK2WoijP2JqP3SemPv',TMQ+'''/* after momusdigital/fnv_decomp, hkpVehicleRayCastBatchingManager::buildAndAddCastJobs */
'''+VB+'''struct Qj : Jb { Sem* s; Jh* h; Qj(u8 st, u16 z) : Jb(0, st, z) {} };
struct Rj : Qj { int fl; Hf* in; int per; const Cd* c; int n; Rj(Hf* i, Jh* jh, const Cd* cs, int k, Sem* sm, int pr = 90) : Qj(3, 48) { <SP><CT> } void sr() __asm__("fn_00fe1d00"); };
extern "C" int adj(Jq* q, Jb& j, int p) __asm__("fn_01057304");
struct Bt { Cd* c; Rs* r; u8* e; Jh* h; }; struct Ob { virtual ~Ob(); u32 m_4; }; struct Vm : Ob { Ar<Ve*> v; u16 nw; int sz(int n) const; <GB>
int bd(const Wo* w, int fs, u32 nj, Jq* q, Sem* s, void* b); };
static inline int mi1(int a, int b) { return a < b ? a : b; } static inline int mi2(int a, int b) { return a > b ? b : a; } static inline int mi3(int a, int b) { return b < a ? b : a; } static inline int mi4(const int& a, const int& b) { return a < b ? a : b; } static inline int mi5(const int& a, const int& b) { return b < a ? b : a; }
static inline int bc(<PA>) { <LC> <LP> { <VE> const int k = ve->c->bd(ve, hf, fs, c, r); <KB> } return tot; }
int Vm::bd(const Wo* w, int fs, u32 nj, Jq* q, Sem* s, void* b) { tm("TtBuildAndAddRaycastJobs"); <GC> const int tot = bc(<CA>);
<MN> <DV> tm("Et"); <JF> tm("Et"); return m; }''',
  SP=['','sp = 1; '],
  CT=['sp = 1; s = sm; h = jh; fl = 0; in = i; per = pr; c = cs; n = k; h->n = 1 + (k - 1) / pr;','in = i; h = jh; c = cs; s = sm; n = k; fl = 0; sp = 1; per = pr; h->n = 1 + (k - 1) / pr;','s = sm; h = jh; fl = 0; sp = 1; in = i; per = pr; c = cs; n = k; h->n = (k - 1) / pr + 1;'],
  GB=['void gb(char* b, int nj, Bt& o) const { const int n = nw; o.c = (Cd*)b; b += AL(n * sizeof(Cd)); o.r = (Rs*)b; b += AL(n * sizeof(Rs)); o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b; } static inline int AL(int n) { return (n + 15) & ~15; }','static inline u32 AL(u32 n) { return (n + 15) & ~15; } void gb(char* b, int nj, Bt& o) const { o.c = (Cd*)b; b += AL(nw * sizeof(Cd)); o.r = (Rs*)b; b += AL(nw * sizeof(Rs)); o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b; }'],
  GC=['Bt t; gb((char*)b, nj, t);'],
  PA=['const Ar<Ve*>& v, const Hf* hf, int fs, Cd* c, Rs* r, u8* e'],CA=['v, w->g, fs, t.c, t.r, t.e'],LC=['const int nv = v.n; tm("TtBuildCommands"); int tot = 0;','const int nv = v.n; int tot = 0; tm("TtBuildCommands");','int tot = 0; const int nv = v.n; tm("TtBuildCommands");'],
  LP=['for (int i = 0; i < nv; i++)'],
  VE=['Ve* const ve = v[i];','Ve* const ve = v.d[i];'],
  KB=['if (k > 0) { e[i] = (u8)k; c += k; r += k; tot += k; } else e[i] = 0;','tot += k; if (k > 0) { e[i] = (u8)k; c += k; r += k; } else { e[i] = 0; }','if (k > 0) { e[i] = (u8)k; tot += k; c += k; r += k; } else { e[i] = 0; }','if (k > 0) { tot += k; c += k; r += k; e[i] = (u8)k; } else { e[i] = 0; }'],
  MN=['const int m = tot < (int)nj ? tot : (int)nj;', 'const int nn = nj; int m = nn; if (tot < nn) m = tot;', 'const int nn = nj; const int m = nn < tot ? nn : tot;', 'nj = mi1(tot, nj); const int m = nj;', 'nj = mi1(nj, tot); const int m = nj;', 'nj = mi2(tot, nj); const int m = nj;', 'nj = mi2(nj, tot); const int m = nj;', 'nj = mi4(nj, tot); const int m = nj;', 'int m = nj; if (tot < m) m = tot; ', 'const int m = mi1(nj, tot);', 'const int m = mi4(nj, tot);', 'const int m = mi1(tot, nj);'],
  DV=['const int pj = tot / (m > 0 ? m : 1); const int rem = tot - pj * m;','int pj = 0, rem = 0; if (m > 0) { pj = tot / m; rem = tot % m; }','const int pj = tot / m; const int rem = tot % m;','const int pj = tot / m; const int rem = tot - pj * m;'],
  CN=['const int k = pj + (i < rem ? 1 : 0);','const int k = pj + (rem > i ? 1 : 0);','const int k = pj + (i < rem);','int k = pj; if (i < rem) k++;'],
  JF=['{ Cd* c = t.c; Jh* h = t.h; for (int i = 0; i < m; i++) { <CN> <JO> j.sr(); adj(q, j, 1); c += k; <HI> } }','Cd* c = t.c; Jh* h = t.h; for (int i = 0; i < m; i++) { <CN> <JO> j.sr(); adj(q, j, 1); c += k; <HI> }','{ const Cd* c = t.c; for (int i = 0; i < m; i++) { <CN> <JI> j.sr(); adj(q, j, 1); c += k; } }','{ const Cd* c = t.c; int i = 0; while (i < m) { <CN> <JI> j.sr(); adj(q, j, 1); c += k; i++; } }','{ int o = 0; for (int i = 0; i < m; i++) { <CN> <JK> j.sr(); adj(q, j, 1); o += k; } }'],JI=['Rj j(w->f, &t.h[i], c, k, s);'],JK=['Rj j(w->f, &t.h[i], &t.c[o], k, s);'],
  JO=['Rj j(w->f, &h[i], c, k, s);','Rj j(w->f, h, c, k, s);'],HI=['h++;'])
