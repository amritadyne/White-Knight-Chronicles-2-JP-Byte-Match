// A word read from a stream into a string: skips white space, then collects characters up to white space or the end.
#include "wkc2.h"
struct StreamReader { virtual ~StreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual StreamReader* setMark(int limit); virtual void rewindToMark(); };
struct Istream { int z[2]; StreamReader* s; };
static inline bool isWhite(char c) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }
static inline void eatWhite(StreamReader* s) { char buf[64]; int n; while (true) { s->setMark(64); n = s->read(buf, 64); if (n == 0) return; for (int i = 0; i < n; i++) { const char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
struct Memory { void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int size); void fn_00c86700(void* a, int n, int size); int fn_00c86adc(const char* s); void* fn_00c86d2c(void* d, const void* s, int n); int fn_00ca330c(StreamReader* s); }
struct CharArray { char* d; int n; int c; CharArray() : d(0), n(0), c(0x80000000) {} ~CharArray() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(char), 24); }
  int cap() const { return c & 0x3fffffff; } void reserve(int k) { if (cap() < k) { const int m = 2 * cap(); fn_00c86700(this, k < m ? m : k, sizeof(char)); } } void setSize(int k) { reserve(k); n = k; }
  void pushBack(const char& x) { if (n == cap()) fn_00c86620(this, sizeof(char)); d[n++] = x; } };
struct String : CharArray { void set(const char* s) { if (s && *s) { const int k = fn_00c86adc(s) + 1; setSize(k); fn_00c86d2c(d, s, k); } else { setSize(1); d[0] = 0; } } };
Istream& rd(Istream& t, String& o) __asm__("xg"); Istream& rd(Istream& t, String& o) { CharArray a; fn_00c86700(&a, 64, 1); eatWhite(t.s); while (true) { t.s->setMark(1); const int c = fn_00ca330c(t.s); if (c == -1 || c == ' ' || c == '\t' || c == '\r' || c == '\n') { t.s->rewindToMark(); break; } a.pushBack(c); } a.pushBack(0); o.set(a.d); return t; }
// as .xg 00c9cb48
