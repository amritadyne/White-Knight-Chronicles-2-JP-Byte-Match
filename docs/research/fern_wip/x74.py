from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00cc3b70').read()
R('00cc3b70',[('b.w = sw(w); b.h = sw(h);',['b.h = sw(h); b.w = sw(w);','const u16 w2 = sw(w); const u16 h2 = sw(h); b.w = w2; b.h = h2;','const u16 h2 = sw(h); const u16 w2 = sw(w); b.w = w2; b.h = h2;']),
 ('b.c = 2;',['']),('b.bp = 32; o->w(&b, 18);',['b.bp = 32; void* bb = &b; o->w(bb, 18);']),('fn_00c86b30(&b, 0, 18);',['fn_00c86b30(&b, 0, 18); b.c = 2;'])])
s=open(K%'00d8bec8').read()
o='Tr(const Tr& o) { g(0) = o.g(0); g(1) = o.g(1); g(2) = o.g(2); g(3) = o.g(3); }'
print(o in s)
R('00d8bec8',[(o,['Tr(const Tr& o) { const V4 a = o.g(0).q; const V4 b = o.g(1).q; const V4 d = o.g(2).q; const V4 e = o.g(3).q; g(0).q = a; g(1).q = b; g(2).q = d; g(3).q = e; }',
 'Tr(const Tr& o) { const hkV a = o.g(0), b = o.g(1), d = o.g(2), e = o.g(3); g(0) = a; g(1) = b; g(2) = d; g(3) = e; }',
 'Tr(const Tr& o) { const V4* p = (const V4*)&o; V4* w = (V4*)this; const V4 a = p[0]; const V4 b = p[1]; const V4 d = p[2]; const V4 e = p[3]; w[0] = a; w[1] = b; w[2] = d; w[3] = e; }',
 'Tr(const Tr& o) { const V4 e = o.g(3).q; const V4 d = o.g(2).q; const V4 b = o.g(1).q; const V4 a = o.g(0).q; g(0).q = a; g(1).q = b; g(2).q = d; g(3).q = e; }']),
 ('t.c3.q',['t.g(3).q']),('extern const vector unsigned int g_01217390;',['extern const vector unsigned int g_01217390; ']),
 ],show=1800)
