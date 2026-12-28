// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include "wkc2.h"
typedef unsigned long long U8;
struct Rd { virtual ~Rd(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual Rd* setMark(int limit); virtual void rewindToMark(); };
struct Is { int z[2]; Rd* s; };
static inline int isSpace(char c) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }
static inline bool isX(char c) { return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'); }
static inline bool isD(char c) { return c >= '0' && c <= '9'; }
static inline void eat(Rd* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
static inline int digits(const char* b, int i, int n, u32 base, long long& out) { U8 v = 0;  for (; i < n; i++) { char c = b[i]; u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; v = v * base + d; } out = v; return i; }
static inline int parse(const char (&b)[256], int n, long long& out, char& neg) { int i = 0; char g = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = 1; } neg = g; u32 base = 10; if (n > i + 3 && b[i] == '0' && (b[i + 1] == 'x' || b[i + 1] == 'X') && isX(b[i + 2])) { base = 16; i += 2; } else if (n > i + 2 && b[i] == '0' && isD(b[i + 1])) { base = 8; i += 1; } return digits(b, i, n, base, out); }
static inline long long sg(long long v, char n) { return n ? -v : v; }
static inline void ng(long long& v) { v = -v; }
template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[256]; long long v = 0; char neg = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); } if (__builtin_expect(neg, 1)) v = -v; out = (T)v; }
extern "C" Is* fn_00c9d710(Is* t, int& out) { ri(t->s, out); return t; }
