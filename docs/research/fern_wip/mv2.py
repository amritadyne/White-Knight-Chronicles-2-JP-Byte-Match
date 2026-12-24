from hc import hc
import sys
w=sys.argv[1:]
def H(ads,*r,**k):
    for a in ads.split():
        if not w or a in w: hc(a,*r,**k)
sp=lambda s:[x.strip()+';' for x in s.split(';') if x.strip()]
H('00b5b528','._ZN2DeC1Ev','struct Bf { u32 a : 4, b : 4, c : 8, d : 16; };\nstruct De { u32 w0; u16 h4; u8 b6, b7; u8 c8, c9, c10; u32 w12; union { Bf f; u32 w16; }; u32 w20; u16 h24; u8 b26; u32 w28; float f32; De(); };\nDe::De() { @@ }',sp('w0 = 0; h4 = 7808; b6 = 6; b7 = 2; *(u32*)&c8 = 0; c8 = 1; c9 = 1; c10 = 1; w12 = 0; w16 = 0; f.c = 7; f.d = 0; w16 |= 0x70000000; w20 = 0; *(u32*)&h24 = 0; h24 = 1; b26 = 1; w28 = 0; f32 = 1.0f; *(u32*)&h4 = 0'))
VT='typedef vector float vf;\nextern const vf c1 __asm__("lbl_c1"), c2 __asm__("lbl_c2");\n'
H('00b64940','._ZN2DeC1Ev',VT+'struct Ba { int x[2]; Ba() __asm__("fn_00b6960c"); virtual void v0(); };\nstruct De : Ba { char y[224]; vf a; float f; vf b; int n; vf c; bool d; virtual void v0(); De(); };\nDe::De() { @@ }',sp('a = c1; f = 1.0f; b = (vf){0, 0, 0, 0}; n = 0; c = c2; d = false'))
H('00b82d90','._ZN2DeC1Ev','struct Qa { short a, b, c, d; int e; float f, g, h; int i; float j, k, l; int m; float n; };\nstruct De { short h0, h2, h4, h6; int w8; float f12, f16, f20; int w24; float f28, f32, f36; int w40; float f44; short h48, h50, h52, h54; void* w56; int w60; void *w64, *w68, *w72, *w76; De(); };\nDe::De() { @@ }',sp('h0 = 0; h2 = 0; h4 = 4096; h6 = 4096; w8 = 0; f12 = 100000.0f; f16 = 1.0f; f20 = 1.0f; w24 = 0; f28 = 100000.0f; f32 = 1.0f; f36 = 1.0f; w40 = 0; f44 = 100000.0f; h48 = 0; h50 = 0; h52 = 4096; h54 = 4096; w56 = 0; w60 = -256; w64 = 0; w68 = 0; w72 = 0; w76 = 0'))
H('00b332a4','._Z1fP1Sjjjjjj','struct N { u32 a, b, c, d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; int k; inline void* al(u32 n) { if (hi - lo < n) return 0; hi -= n; return (char*)b + hi; } };\nvoid f(S* s, u32 a, u32 b, u32 d, u32 c, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); @@ }',sp('p->f = f; p->b = b; s->l->n = p; s->l = p; p->d = d; p->n = 0; s->k = s->k + (int)b; p->a = a; p->c = c; p->e = e'),constraint=lambda o:o.index('s->l->n = p;')<o.index('s->l = p;'))

s2='h0 = 0; c2 = -1; f12 = 0.0f; f16 = 0.0f; f20 = 0.0f; f24 = 0.0f; f28 = 0.0f; f32 = 0.0f; f36 = 0.0f; f40 = 0.0f; p1.cl(); p2.cl(); f44 = f48 == 0.0f ? 1.0f : 0.0f; c3 = 1; c4 = 4; c5 = -1; c6 = 0; c7 = 0; c8 = -128; c9 = -128; c10 = -128; c11 = -128'
T24='struct Pr { u32 a, b; void cl() { b = 0; a = 0; } };\nstruct T { short h0; signed char c2, c3, c4, c5, c6, c7, c8, c9, c10, c11; float f12, f16, f20, f24, f28, f32, f36, f40, f44, f48; Pr p1, p2; void f(); };\nvoid T::f() { @@ }'
H('00b24cc4','._ZN1T1fEv',T24,sp(s2))
