import sys
from rj import *
go('00ae1b24','''struct St { @{bb} ok; u32 bi; u32 zi; @{ot} off; u32 nz; u32 last; }; struct T { u32 z[6]; u32 te; u32 nt; u32 bs; u32 z1[5]; u8 bw; };
extern "C" { static __attribute__((noinline)) @{ot} fn_00ae1940(const u8* a, @{wt} n) { @{ot} r; __asm__("" : "=r"(r) : "r"(a), "r"(n)); stub_any(); return r; } static __attribute__((noinline)) s64 fn_00ae1970(const u8* a) { s64 r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
static inline bool sm(const St* s, u32 bi, u32 idx) { if (s->ok && s->bi == bi && idx >= s->zi) return true; return false; } static inline bool sm2(const St* s, u32 bi, u32 idx) { return s->ok && s->bi == bi && idx >= s->zi; }
static inline bool sm3(const St* s, u32 bi, u32 idx) { if (!s->ok) return false; if (s->bi != bi) return false; return idx >= s->zi; }
''','''int f(T* t, const u8* base, const u8* e, St* s, u32 idx, @{ot}* osz, @{ot}* ooff, @{bb}* cmp) { u32 bi = @{BI}; @{K}
if (@{NS}) { u64 n = fn_00ae1940(e + 20, 5); @{I} }
@{Z} if (unlikely(zi == -1)) { @{V} return 1; }
@{P} @{W}
@{ot} sz = fn_00ae1940(p, t->bw); if (sz == 0) { *cmp = false; sz = full; } else @{C}
*osz = sz; *ooff = s->off; return 1; }''',dict(bb=['bool'],wt=['u8','int','u32'],ot=['s64','u64'],BI=['(u32)(e - base) / t->te','((u32)e - (u32)base) / t->te'],NS=['unlikely(!same)','!same'],
 K=['bool same = sm(s, bi, idx);','bool same = sm2(s, bi, idx);','bool same = sm3(s, bi, idx);','bool same = false; if (s->ok && s->bi == bi) same = idx >= s->zi;','bool same = s->ok && s->bi == bi && idx >= s->zi;','int same = s->ok && s->bi == bi && idx >= s->zi;'],
 O=['s->ok = true; s->bi = bi; s->zi = 0;','s->zi = 0; s->bi = bi; s->ok = true;','s->bi = bi; s->zi = 0; s->ok = true;'],
 I=['@{O} s->off = fn_00ae1940(e + 25, 5); s->nz = (n + t->bs - 1) / t->bs; if (s->nz != 0) s->nz--; s->last = n % t->bs;','@{O} s->off = fn_00ae1940(e + 25, 5); s->nz = (n + t->bs - 1) / t->bs; if (s->nz) s->nz -= 1; s->last = n - n / t->bs * t->bs;'],
 Z=['s64 zi = fn_00ae1970(e);','u32 tb = t->nt * t->te; s64 zi = fn_00ae1970(e);','u32 te = t->te, nt = t->nt; s64 zi = fn_00ae1970(e);','const u8* b = base + t->nt * t->te; s64 zi = fn_00ae1970(e);'],
 V=['*cmp = false; *osz = t->bs; *ooff = fn_00ae1940(e + 25, 5) + idx * t->bs;','*osz = t->bs; *cmp = false; *ooff = fn_00ae1940(e + 25, 5) + idx * t->bs;'],
 P=['const u8* p = @{TB} + zi * t->bw + s->zi * t->bw;','const u8* p = @{TB} + zi * t->bw; p += s->zi * t->bw;','const u8* p = @{TB} + zi * t->bw + t->bw * s->zi;'],
 TB=['base + t->nt * t->te','base + tb','base + te * nt','b','base + nt * te'],
 C=['if (unlikely(s->nz == idx) && unlikely((u32)s->last == sz)) *cmp = false; else *cmp = true;','if (unlikely(s->nz == idx && s->last == sz)) *cmp = false; else *cmp = true;','if (s->nz == idx && s->last == sz) *cmp = false; else *cmp = true;','*cmp = !(unlikely(s->nz == idx) && unlikely(s->last == sz));'],
 full=['(u64)1','(s64)1'],
 W=['const @{ot} full = @{full} << (t->bw * 8); '+x for x in ('while (s->zi < idx) { @{ot} z = fn_00ae1940(p, t->bw); s->off += z; s->off += full * (z == 0); s->zi++; p += t->bw; }','while (s->zi < idx) { @{ot} z = fn_00ae1940(p, t->bw); s->off += z + (z == 0) * full; s->zi++; p += t->bw; }','for (; s->zi < idx; s->zi++) { @{ot} z = fn_00ae1940(p, t->bw); s->off += z + full * (z == 0); p += t->bw; }','for (; s->zi < idx; s->zi++, p += t->bw) { @{ot} z = fn_00ae1940(p, t->bw); s->off += z; if (z == 0) s->off += full; }','while (idx > s->zi) { @{ot} z = fn_00ae1940(p, t->bw); s->off += z; if (z == 0) s->off += full; s->zi++; p += t->bw; }')]),float(sys.argv[1]))
