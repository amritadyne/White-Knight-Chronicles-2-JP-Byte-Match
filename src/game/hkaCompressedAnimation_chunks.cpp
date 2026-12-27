// the data chunks of the delta and wavelet animations. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool { char v; operator bool() const { return v != 0; } };
struct Stream { virtual ~Stream(); virtual void a(); virtual void b(); virtual void c(); virtual void e(); virtual hkBool prefetch(const void* p, u32 n); };
struct Anim { virtual ~Anim(); virtual void a() const; virtual void b() const; virtual void c() const; virtual void e() const; virtual void f() const; virtual void g() const; virtual void h() const; virtual int getNum() const; int z[9]; int blockSize; int y; int numDofs; char zz[52]; u8* data; };
extern "C" void fn_00f7ea10(const Anim* t, Stream* s) { const int bs = t->blockSize; int n = (t->getNum() - 1) / t->blockSize + 1; u32 sz = t->numDofs * sizeof(float) * t->blockSize; for (int i = 0; i < n; i++) s->prefetch(t->data + i, sz); }
struct WaveletAnim { virtual ~WaveletAnim(); virtual void a() const; virtual void b() const; virtual void c() const; virtual void e() const; virtual void f() const; virtual void g() const; virtual void h() const; virtual int getNum() const; int z[9]; int blockSize; int y; int numDofs; char zz[44]; u8* data; };
extern "C" void fn_00f92e28(const WaveletAnim* t, Stream* s) { const int bs = t->blockSize; int n = (t->getNum() - 1) / t->blockSize + 1; u32 sz = t->numDofs * sizeof(float) * t->blockSize; for (int i = 0; i < n; i++) s->prefetch(t->data + i, sz); }
