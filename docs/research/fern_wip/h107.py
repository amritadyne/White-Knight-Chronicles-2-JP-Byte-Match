from h69 import *
W='#include "wkc2.h"\n'
T={}
for (i,b),(j,st),ty in itertools.product(enumerate(['if (a->playing()) a->stop();','if (a->h.playing()) a->h.stop();','if (!a->playing()) return; a->stop();']),enumerate(['if (h == -1) return; fn_00035ad4(h); h = -1;','if (h != -1) { fn_00035ad4(h); h = -1; }']),('int','u32')):
 for k,pl in enumerate(['if (h == -1) return false; return fn_00035700(h) == 5 || fn_00035700(h) == 6;','if (h == -1) return false; if (fn_00035700(h) == 5) return true; if (fn_00035700(h) == 6) return true; return false;','return h != -1 && (fn_00035700(h) == 5 || fn_00035700(h) == 6);']):
  for tt in ('int','void*'):
   s='inline bool playing() { '+pl+' } inline void stop() { '+st+' }'
   T[f'{i}{j}{k}{ty[0]}{tt[0]}']=W+'extern "C" { int fn_00035700(HT); int fn_00035ad4(HT); }\nstruct H { '.replace('HT',ty)+f'char p[24]; {ty} h; '+s+' };\nstruct A { char p[16136]; H h; inline bool playing() { return h.playing(); } inline void stop() { h.stop(); } };\nextern "C" void fn_006cee94(A* a) { '+b+' }\n'
sv(0x6cee94,T,4)
T={}
for n,(k,q) in itertools.product((128,),enumerate(['struct A { E e[128]; }; extern "C" void fn_00528a0c(A* a) { stub_00528a04(a); a->~A(); }','struct A { E e[128]; inline ~A() { stub_00528a04(this); } }; extern "C" void fn_00528a0c(A* a) { a->~A(); }','struct A { E e[128]; ~A() { stub_00528a04(this); } }; extern "C" void fn_00528a0c(A* a) { a->A::~A(); }'])):
  T[f'{k}']=W+'struct A; struct E; extern "C" { static __attribute__((noinline)) void stub_00528a04(A* a) { __asm__ volatile ("" : : "r"(a)); }\nstatic __attribute__((noinline)) void stub_00528a08(E* a) { __asm__ volatile ("" : : "r"(a)); } }\nstruct E { u32 a, b; inline ~E() { stub_00528a08(this); } };\n'+q+'\n'
sv(0x528a0c,T,3)
T={}
for rt,pt,g,(k,b) in itertools.product(('int','short'),('int','short'),('G* t = *gg;',''),enumerate(['if (G_) { fn_0004eb80(G_, fn_0003f9e4(v), fn_0003f9e4(v + 1), fn_0003f9e4(v + 2), fn_0003f9e4(v + 3), fn_0003f9e4(v + 4)); } return 0;','if (G_) { G* t = G_; int a = fn_0003f9e4(v++); int b = fn_0003f9e4(v++); int c = fn_0003f9e4(v++); CT d = fn_0003f9e4(v++); CT e = fn_0003f9e4(v++); fn_0004eb80(t, a, b, c, d, e); } return 0;','int a = fn_0003f9e4(v++); int b = fn_0003f9e4(v++); int c = fn_0003f9e4(v++); CT d = fn_0003f9e4(v++); CT e = fn_0003f9e4(v++); if (G_) fn_0004eb80(G_, a, b, c, d, e); return 0;','if (!G_) return 0; int a = fn_0003f9e4(v++); int b = fn_0003f9e4(v++); int c = fn_0003f9e4(v++); CT d = fn_0003f9e4(v++); CT e = fn_0003f9e4(v++); fn_0004eb80(G_, a, b, c, d, e); return 0;'])):
  T[f'{rt[0]}{pt[0]}{len(g)}{k}']=W+f'struct G; struct V {{ int t, v; }}; extern G* gg; extern "C" {{ int fn_0003f9e4(V*); void fn_0004eb80(G*, int, int, int, {pt}, {pt}); int fn_0005f920(V* v) {{ '+b.replace('G_','gg').replace('CT',rt)+' } }\n'
sv(0x5f920,T,4)
