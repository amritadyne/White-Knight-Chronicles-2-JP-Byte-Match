exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
G1='static inline u64 g48(const u16* a, const u16* b, const u16* c) { return ((u64)*c << 32) | (*b << 16) | *a; }\nstatic inline void s48(u16* a, u16* b, u16* c, u64 v) { *a = v; *b = v >> 16; *c = v >> 32; }\n'
G2=G1.replace('static inline u64 g48(const u16* a, const u16* b, const u16* c) { return ((u64)*c << 32) | (*b << 16) | *a; }','static inline s64 g48(const u16* a, const u16* b, const u16* c) { return *a | (*b << 16) | ((s64)*c << 32); }').replace('u64 v','s64 v')
G3='struct F3 { u16 a, b, c; };\nstatic inline u64 g48(const u16* a, const u16* b, const u16* c) { u64 v = *c; v <<= 32; v |= *a; v |= *b << 16; return v; }\nstatic inline void s48(u16* a, u16* b, u16* c, u64 v) { *a = v; *b = v >> 16; *c = v >> 32; }\n'
bs=stub('void','stub_00a92520','')+stub('void','stub_00a91634','')
for g in (G1,G2,G3,G1.replace('((u64)*c << 32) | (*b << 16) | *a','((u64)*c << 32) | *a | (*b << 16)'),G2.replace('*a | (*b << 16) | ((s64)*c << 32)','(s64)(((u64)*c << 32) | *a) | (*b << 16)'),G1.replace('const u16*','const u16&').replace('u16* a','u16& a').replace('u16* b','u16& b').replace('u16* c','u16& c').replace('*c','c').replace('*b','b').replace('*a','a')):
 amp='&' not in g.split('return')[0]
 a1='p, p + 1, p + 2' if amp else 'p[0], p[1], p[2]'
 for bit in ('(u64)1 << n','(s64)1 << n'):
  for b in ('s48(%s, g48(%s) | (%s));'%(a1,a1,bit),'s48(%s, (%s) | g48(%s));'%(a1,bit,a1),'u64 v = g48(%s); v |= %s; s48(%s, v);'%(a1,bit,a1)):
   O.append((bs+g,'if ((u32)(n - 6) <= 31) { stub_00a92520(); %s stub_00a91634(); }'%b))
A('00aa6dcc','u16* p, int n','Pti',O,'void',900)
