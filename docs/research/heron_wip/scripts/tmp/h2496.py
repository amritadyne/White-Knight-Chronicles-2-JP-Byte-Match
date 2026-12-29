exec(open('/tmp/claude-0/hd3.py').read()); exec(open('/tmp/claude-0/gc.py').read())
AL=[('@@r',RR),('@@m',[''])]
P='#include "wkc2.h"\n'
if k=='0': W('0031d988',P+GC+'''struct V { char c[208]; }; struct S { char p[16]; Cache<V, u32> c; }; extern "C" int fn_@A(S* s) { s->c.clear_used(); return 1; }''',alts=AL)
if k=='1': W('00328b7c',P+GC+'''struct V { char c[80]; }; struct S { char p[20]; Cache<V, u32> c; }; extern "C" int fn_@A(S* s) { s->c.clear_used(); return 1; }''',alts=AL)
AR=[('@@r',RA),('@@m',[''])]
if k=='2': W('005191f8',P+GC+'''typedef u32 V; struct S { char p[36]; Cache<V, u32> c; }; extern "C" void fn_@A(S* s) { s->c.clear_used(); }''',alts=AR)
if k=='3': W('0031cff0',P+GC+'''struct V { char c[208]; }; struct R { char p[28]; }; struct S248 { char p[24]; R a, b, c; }; extern "C" { void fn_000368d4(R*, int); void fn_005246f0(u32); }
struct S { int z[3]; u32 k12; Cache<V, u32> c; union { struct { S248* k248; u8 k252; char z1[127]; u8 k380; char z2[127]; u8 k508; char z3[127]; u8 k636; char z4[127]; u8 k764; char z5[127]; u8 k892; char z6[127]; u32 k1020; u8 k1024; u32 k1028; s8 k1032; u32 k1036; }; char zz[3360]; }; u8 k3608; u32 k3612; };
extern "C" void fn_@A(S* s) { s->k1024 = 0; s->k12 = 0x10000010; s->c.clear_used(); S248* q = s->k248; fn_000368d4(&q->a, 1); fn_000368d4(&q->b, 1); fn_000368d4(&q->c, 1); fn_005246f0(s->k1020); @@z }''',alts=AL+[('@@z',['s->k892 = 0; s->k1032 = -1; s->k252 = 0; s->k380 = 0; s->k508 = 0; s->k636 = 0; s->k764 = 0; s->k3612 = 0; s->k1036 = 0; s->k1028 = 0; s->k3608 = 0;'])])
if k=='4': W('00234edc',P+GC+'''struct V { char c[224]; }; struct G3 { char p[20]; void* k20; }; struct O { u32 a, b; }; struct EV { u32 z[2]; O o; }; extern "C" { extern G3* g_014fae3c; void fn_00bc5ed0(void*, O*, int); }
extern "C" void fn_@A(Cache<V, u32>* c) { void* w = g_014fae3c->k20; if (!w) return; CE<V, u32>* e = c->entry(c->used.first); if (!e) return; do { O* o = &((EV*)e)->o; if (o->a) { fn_00bc5ed0(w, o, 0); o->b = 0; o->a = 0; } } while ((e = c->entry(e->next))); c->clear_used(); }''',alts=AL)
if k=='5': W('00228078',P+GC+'''struct V { u32 a[6]; }; typedef CE<V, u32> E;'''+stub('void','00227488','void*, u32, E*')+'''
extern "C" void fn_@A(Cache<V, u32>* c) { E* e = c->entry(c->used.first); while (e) { E* n = c->entry(e->next); stub_00227488(c, e->key, e); e = n; } c->clear_used(); }''',alts=AR)
if k=='6': W('001cf23c',P+GC+'''struct V { u32 a, b, c; u16 d, e; u8 f; u32 g, h; }; struct S { Cache<V, u32> c[19]; char p[820]; s16 a[19], b[19]; };
extern "C" void fn_@A(S* s) { @@l }''',alts=AR+[('@@l',['for (int i = 0; i < 19; i++) { s->c[i].clear_used(); s->a[i] = -1; s->b[i] = -1; }','for (int i = 0; i != 19; i++) { s->c[i].clear_used(); s->a[i] = -1; s->b[i] = -1; }'])])
if k=='7': W('0027274c',P+'#include "wkc2_ppu.h"\n'+GC+'''struct V { int a; u8 b, c; @@t f:1; vec_float4 v; }; struct W2 { char p[120]; void* k120; }; extern "C" { extern W2* g_014a54b8; void fn_0001d83c(void*, int, int); }
extern "C" void fn_@A(Cache<V, u32>* c, int f) { if (f) { void* w = g_014a54b8->k120; for (CE<V, u32>* e = c->entry(c->used.first); e; e = c->entry(e->next)) fn_0001d83c(w, e->value.a, 1); } c->clear_used(); }''',alts=AR+[('@@t',['u64','bool'])])
