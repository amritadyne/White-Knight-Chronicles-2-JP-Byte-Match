exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='typedef __builtin_va_list va; extern "C" { int fn_01056944(char*, const char*, va); extern void (*g_01431574_[])(const char*); }\n'
for n in (1024,1032,1040):
 O.append((h,'char b[%d]; va v; __builtin_va_start(v, p); fn_01056944(b, p, v); __builtin_va_end(v); g_01431574_[0](b);'%n)); O.append((h,'va v; char b[%d]; __builtin_va_start(v, p); fn_01056944(b, p, v); __builtin_va_end(v); g_01431574_[0](b);'%n))
A('00aa5b28','const char* p, ...','PKcz',O,'void',500)
O=[]
for n in (1024,1032,1040):
 for fp in ('const char*',):
  h='typedef __builtin_va_list va; extern "C" int fn_01056944(char*, const char*, va);\n'+stub('int','stub_00aa1e24','int, const char*, int')
  O.append((h,'char b[%d]; va v; __builtin_va_start(v, c); fn_01056944(b, p, v); __builtin_va_end(v); return stub_00aa1e24(a, b, c);'%n));O.append((h,'va v; char b[%d]; __builtin_va_start(v, c); fn_01056944(b, p, v); __builtin_va_end(v); return stub_00aa1e24(a, b, c);'%n))
A('00aa1f14','int a, const char* p, int c, ...','iPKciz',O,'int',500)
O=[('','while (*s && n-- > 1) *d++ = *s++; *d = 0;'),('','while (*s && --n > 0) *d++ = *s++; *d = 0;'),('','for (int i = 1; *s && i < n; i++) *d++ = *s++; *d = 0;'),('','int i = 0; while (*s && i < n - 1) { *d++ = *s++; i++; } *d = 0;'),('','char c; while ((c = *s) && n > 1) { *d++ = c; s++; n--; } *d = 0;'),('','for (; *s; s++, n--) { if (n <= 1) break; *d++ = *s; } *d = 0;'),('','while (*s) { if (n <= 1) break; *d++ = *s++; n--; } *d = 0;')]
A('00aa483c','char* d, const char* s, int n','PcPKci',O,'void',500)
A('00aa483c','u8* d, const u8* s, int n','PhPKhi',O,'void',500)
O=[]
LG='extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; int fn_00aa5d44(void*, const char*, int, const char*, ...); }\n'
for t in ('s64','u64','void*'):
 h=LG+stub('int','stub_00a95398','%s, %s, int'%(t,t))+stub('int','stub_00aa150c','int, %s, %s, int, int, int'%(t,t))
 e='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1109, "unknown wave (%d,%d)\\n", a, b); return -2;'
 O.append((h,'if (stub_00a95398(a, b, 0)) return stub_00aa150c(0, a, b, 0, c, 0); '+e)); O.append((h,'if (!stub_00a95398(a, b, 0)) { %s } return stub_00aa150c(0, a, b, 0, c, 0);'%e))
 globals()['t_']=t
O1=O[:2];
A('00aa2204','s64 a, s64 b, int c','lli',O[:2],'int',500)
A('00aa2204','void* a, void* b, int c','PvS_i',O[4:],'int',500)
O=[]
for vt in ('u64','s64'):
 for w in ('v |= 1 << n;','v |= (u64)1 << n;','v = v | (1ULL << n);','u64 m = 1; m <<= n; v |= m;'):
  for rd in ('%s v = ((%s)p[2] << 32) | (p[1] << 16) | p[0];'%(vt,vt),'%s v = p[0] | ((%s)p[1] << 16) | ((%s)p[2] << 32);'%(vt,vt,vt),'%s v = p[0] | (p[1] << 16) | ((%s)p[2] << 32);'%(vt,vt)):
   O.append((stub('void','stub_00a92520','')+stub('void','stub_00a91634',''),'if ((u32)(n - 6) <= 31) { stub_00a92520(); %s %s p[0] = v; p[1] = v >> 16; p[2] = v >> 32; stub_00a91634(); }'%(rd,w)))
A('00aa6dcc','u16* p, int n','Pti',O,'void',900)
