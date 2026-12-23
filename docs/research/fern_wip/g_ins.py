B=open('build/try/ik/a004.cpp').read()
def gen(R):
    t=B
    def rp(o,opts):
        nonlocal t
        assert o in t,o
        t=t.replace(o,R([o]+opts))
    rp('u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;',[ ' '.join(p) for p in __import__('itertools').permutations(['u32 hi = count - 1;','u32 lo = 0;','int mid = 0;'])]+['u32 lo = 0; u32 hi = count; hi--; int mid = 0;','u32 lo = 0, hi; int mid = 0; hi = count - 1;','int mid; u32 lo, hi; mid = 0; lo = 0; hi = count - 1;','u32 hi, lo; int mid = 0; hi = count - 1; lo = 0;','int lo = 0; u32 hi = count - 1; int mid = 0;','u32 lo = 0; int hi = count - 1; int mid = 0;'])
    rp('while (lo <= hi) {',['while (hi >= lo) {','while (!(lo > hi)) {','while (!(hi < lo)) {','for (;;) { if (lo > hi) break;','for (;;) { if (hi < lo) break;'])
    rp('{ u32 half = (hi - lo) >> 1; mid = lo + half; }',['mid = lo + ((hi - lo) >> 1);','mid = ((hi - lo) >> 1) + lo;','mid = lo + (hi - lo) / 2;','mid = lo; mid += (hi - lo) >> 1;','mid = (hi - lo) / 2; mid += lo;','{ u32 half = (hi - lo) >> 1; mid = half + lo; }','{ u32 half = hi - lo; mid = lo + (half >> 1); }','{ u32 half = hi - lo; mid = (half >> 1) + lo; }','{ int half = (hi - lo) >> 1; mid = lo + half; }'])
    rp('static u32 find(cache_entry* base, u16* t, const u32& count, u32 key, u32* at)',['static u32 find(cache_entry* base, u16* t, u32 count, u32 key, u32* at)','static u32 find(cache_entry* base, u16* t, int count, u32 key, u32* at)','static u32 find(cache_entry* base, u16* t, u16 count, u32 key, u32* at)','static u32 find(cache_entry* base, u16* t, const u16& count, u32 key, u32* at)','static u32 find(cache_entry* base, u16* t, const int& count, u32 key, u32* at)'])
    rp('static u32 upper(cache_entry* base, u16* t, u32 count, u32 key)',['static u32 upper(cache_entry* base, u16* t, const u32& count, u32 key)','static u32 upper(cache_entry* base, u16* t, u16 count, u32 key)','static u32 upper(cache_entry* base, u16* t, int count, u32 key)','static u32 upper(cache_entry* base, u16* t, const u16& count, u32 key)','static u32 upper(cache_entry* base, u16* t, const int& count, u32 key)'])
    rp('while (count > pos) {',['while (pos < count) {','for (; pos < count; ) {','for (; count > pos; ) {'])
    rp('u32 m = count;',['int m = count;','u16 m = count;','const u16& m = count;','const u32 m = count;','u32 m = used.count;'])
    rp('(u16)m > pos',['m > pos','count > pos','pos < count','pos < m','pos < (u16)m','used.count > pos','(u32)count > pos','(int)count > (int)pos'])
    rp('if (m != 0) { pos',['if (count != 0) { pos','if (count > 0) { pos','if (used.count != 0) { pos'])
    rp('upper(block->base, t, m, key)',['upper(block->base, t, count, key)','upper(block->base, t, used.count, key)'])
    rp('if (m >= pos) {',['if (pos <= m) {','if (count >= pos) {','if (pos <= count) {'])
    rp('(m - pos)',['(count - pos)'])
    rp('i <= m;',['i <= count;'])
    rp('for (int i = 0; i < size - 1; i++) {\n            reset(e);\n            e++;',['int i; for (i = 0; i < size - 1; i++) {\n            reset(e);\n            e++;','for (int i = 0; size - 1 > i; i++) {\n            reset(e);\n            e++;','for (int i = 0; i < (int)size - 1; i++) {\n            reset(e);\n            e++;','for (int i = 0; i < size - 1; i++) {\n            reset(e++);','for (int i = 0; i < size - 1; ++i) {\n            reset(e);\n            ++e;','int i = 0; while (i < size - 1) {\n            reset(e);\n            e++; i++;'])
    pad=R([0]*6+list(range(1,480)))
    if pad: t=t.replace('#include "wkc2.h"\n','#include "wkc2.h"\ntemplate<int N> struct header_decls { header_decls<N-1> a; }; template<> struct header_decls<0> {}; \n' if 0 else '#include "wkc2.h"\n'+''.join(f'struct h_{i};' for i in range(pad))+'\n',1)
    return t
