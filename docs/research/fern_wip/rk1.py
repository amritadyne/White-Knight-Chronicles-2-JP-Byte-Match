import sys
from rj import *
go('00ae67fc','''typedef u32 sz_; extern "C" { bool fn_00bcde30(void*, u32, bool); void fn_00bc8190(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
struct St { u32 al; union { char bf[16]; char* pt; }; sz_ n; sz_ rs; char* mp() { return 16 <= rs ? pt : bf; } void eos(sz_ k) { @{EO} } void tidy(bool b) { if (!b) ; else if (16 <= rs) fn_00bc8190(pt); rs = 15; eos2(0); } void eos2(sz_ k) { @{EO} }
 St& asg(sz_ k, char c) { if (fn_00bcde30(this, k, false)) { @{CH} eos(k); } return *this; } @{CT} ~St() { tidy(true); } };
struct Ia { char c; @{IA} ~Ia() { fn_00bc8080(this); } }; struct Ib { char c; Ib() { fn_00bc8060(this); } ~Ib() { fn_00bc8070(this); } };
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
@{GL} extern "C" char* stub_gz() { return (char*)&ia; }
''','''@{it} f(int a, int p) { @{BD} }''',dict(it=['void'],IA=['Ia() { fn_00bc8050(this); }'],EO=['mp()[n = k] = 0;','n = k; mp()[k] = 0;','char z = 0; mp()[n = k] = z;'],CH=['mp()[0] = c;','char* q = mp(); *q = c;'],CT=['St(sz_ k, char c) { tidy(false); asg(k, c); }','St(sz_ k, char c) { rs = 15; n = 0; bf[0] = 0; asg(k, c); }'],
 GL=['static u8 ia, ib; static u32 ss[7];'],
 BD=['if (a == 1) { if (p == 0xffff) { @{N} } } else if (a == 0) { if (p == 0xffff) { @{K} } }','if (a == 1 && p == 0xffff) { @{N} } if (a == 0 && p == 0xffff) { @{K} }','if (p == 0xffff && a == 1) { @{N} } if (p == 0xffff && a == 0) { @{K} }'],
 N=["new (&ia) Ia; new (&ib) Ib; new (ss) St(1, 47);"],K=['((St*)ss)->~St(); ((Ib*)&ib)->~Ib(); ((Ia*)&ia)->~Ia();']),float(sys.argv[1]))
