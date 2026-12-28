// Numbers read from a stream: skips white space, then sign, prefix 0x or 0, digits.
// The reader looks ahead (setMark), parses, rewinds and skips what it used.
#include "wkc2.h"
typedef unsigned long long Uint64;
struct StreamReader { virtual ~StreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual StreamReader* setMark(int limit); virtual void rewindToMark(); };
struct Istream { int z[2]; StreamReader* s; };
static inline bool isHexDigit(char c) { return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'); }
static inline bool isDigit(char c) { return c >= '0' && c <= '9'; }
static inline void eatWhite(StreamReader* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
static inline int digits(const char (&b)[256], int i, int n, const u32& base, long long& out) { Uint64 v = 0; const char* p = b + i; for (; i < n; i++) { char c = b[i]; u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; v = v * base + d; } out = v; return i; }
static inline int parse(const char (&b)[256], int n, long long& out, char& neg) { int i = 0; char g = 0; if (b[0] == '+') { i = 1; } else if (b[0] == '-') { i = 1; g = 1; } neg = g; u32 base = 10; if (n > i + 3 && b[i] == '0' && (b[i + 1] == 'x' || b[i + 1] == 'X') && isHexDigit(b[i + 2])) { base = 16; i += 2; } else if (n > i + 2 && b[i] == '0' && isDigit(b[i + 1])) { base = 8; i += 1; } return digits(b, i, n, base, out); }
template <class T> static inline void readNumber(StreamReader* s, T& out) { eatWhite(s); char buf[256]; long long v = 0; char neg = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { long long w; int k = parse(buf, n, w, neg); v = w; s->rewindToMark(); s->skip(k); } out = (T)(__builtin_expect(neg, 1) ? -v : v); }
extern "C" Istream* fn_00c9e8e0(Istream* t, long long& out) { readNumber(t->s, out); return t; }
