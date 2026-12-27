exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='typedef long long s64; '+'extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
I='''static inline s64 gt(const u16* p) { return ((s64)p[2] << 32) | (p[1] << 16) | p[0]; }
static inline void st(u16* p, s64 m) { p[0] = m; p[1] = m >> 16; p[2] = m >> 32; }
'''
I2='''struct Mk { u16 w[3]; }; static inline s64 gt(const u16* p) { return ((s64)p[2] << 32) | p[0] | (p[1] << 16); }
static inline void st(u16* p, s64 m) { p[0] = m; p[1] = m >> 16; p[2] = m >> 32; }
'''
I3='struct Mk { u16 a, b, c; s64 g() const { return ((s64)c << 32) | a | (b << 16); } void s(s64 m) { a = m; b = m >> 16; c = m >> 32; } };\n'
I4='static inline s64 gt(const u16& a, const u16& b, const u16& c) { return ((s64)c << 32) | a | (b << 16); } static inline void st(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n'
I5='#define MK(p) (((s64)*((p) + 2) << 32) | *(p) | (*((p) + 1) << 16))\n#define SK(p, m) (*(p) = (m), *((p) + 1) = (m) >> 16, *((p) + 2) = (m) >> 32)\n'
B='if ((u32)(n - 6) <= 31) { fn_00a92520(); %s fn_00a91634(); }'
O=[(H+I,B%'st(p, gt(p) | (1LL << n));'),(H+I2,B%'st(p, gt(p) | (1LL << n));'),(H+I2,B%'s64 m = gt(p); m |= 1LL << n; st(p, m);'),
(H+I4,B%'st(p[0], p[1], p[2], gt(p[0], p[1], p[2]) | (1LL << n));'),(H+I5,B%'s64 m = MK(p) | (1LL << n); SK(p, m);'),
(H+I5,B%'s64 m = MK(p); m |= (1LL << n); SK(p, m);'),(H+I3,B%'((Mk*)p)->s(((Mk*)p)->g() | (1LL << n));')]
SR='struct Mk { u16 a, b, c; };\n'
for f in ('u16 *q = &((Mk*)p)->b, *r = &((Mk*)p)->c; ','u16 *q = p, *r = p; q++; r += 2; ',):
  O.append((H+SR,B%(f+'s64 m = ((s64)*r << 32) | p[0] | (*q << 16) | (1LL << n); p[0] = m; *q = m >> 16; *r = m >> 32;')))
G('00aa6dcc','u16* p, int n','Pti',O,w=1200)
