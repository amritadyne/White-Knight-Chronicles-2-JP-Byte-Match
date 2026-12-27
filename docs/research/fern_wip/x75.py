from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00cc3b70').read(); 
R('00cc3b70',[('b.bp = 32; o->w(&b, 18); o->w(p, h * (w * 4));' if 'o->w(p, h * (w * 4));' in s else 'b.bp = 32; o->w(&b, 18);',
 ['Os& q2 = *o; b.bp = 32; q2.w(&b, 18); q2.w(p, w * 4 * h);','b.bp = 32; wr(o, &b, 18); wr(o, p, w * 4 * h);','b.bp = 32; wr2(*o, b); o->w(p, w * 4 * h);','b.bp = 32; o->w(&b, (int)sizeof(b)); o->w(p, w * 4 * h);','b.bp = 32; wr3(o, &b, 18); wr3(o, p, w * 4 * h);']),
 ('struct Os { void w(const void* p, int n) __asm__("fn_00ca21a0"); };',['struct Os { void w(const void* p, int n) __asm__("fn_00ca21a0"); }; void wr(Os*, const void*, int) __asm__("fn_00ca21a0"); static inline void wr3(Os* o, const void* p, int n) { o->w(p, n); } template <class T> static inline void wr2(Os& o, const T& t) { o.w(&t, sizeof(T)); }','struct Os { int w(const void* p, int n) __asm__("fn_00ca21a0"); }; int wr(Os*, const void*, int) __asm__("fn_00ca21a0"); static inline void wr3(Os* o, const void* p, int n) { o->w(p, n); } template <class T> static inline void wr2(Os& o, const T& t) { o.w(&t, sizeof(T)); }'])])
s=open(K%'00d8bec8').read()
m=re.search(r'Tr\(const Tr& o\) \{ .*? \} \};',s).group(0); print(m)
dc=['const V4 a = o.g(0).q; ','const V4 b = o.g(1).q; ','const V4 d = o.g(2).q; ','const V4 e = o.g(3).q; ']; st=['g(0).q = a; ','g(1).q = b; ','g(2).q = d; ','g(3).q = e; ']
L=['Tr(const Tr& o) { '+''.join(p)+''.join(q)+'} };' for p in itertools.permutations(dc) for q in (st,st[::-1])]
R('00d8bec8',[(m,L),('int k = n - 1; hkV* p = &v[n - 1];',['hkV* p = &v[n - 1]; int k = n - 1;','int k = n - 1; hkV* p = v + n - 1;','int k = n - 1; hkV* p = v + (n - 1);'])],show=1800)
