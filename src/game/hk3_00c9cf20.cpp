// "true" or "false" read from a stream.
#include "wkc2.h"
struct StreamReader { virtual ~StreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual StreamReader* setMark(int limit); virtual void rewindToMark(); };
struct Istream { int z[2]; StreamReader* s; };
static inline bool isDigit(char c) { return c >= '0' && c <= '9'; }
static inline void eatWhite(StreamReader* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
extern "C" int fn_00c86ff0(const char* a, const char* b, int n);
static inline bool isWhite(char c) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }
static inline bool mt(StreamReader* st, const char* b, int n, const char* s, int L) { if (n >= L && fn_00c86ff0(b, s, 4) == 0) { if (n == L || isWhite(b[L])) return true; } return false; }
Istream& rd(Istream& t, hkBool& o) __asm__("xg"); Istream& rd(Istream& t, hkBool& o) { eatWhite(t.s); char b[6]; t.s->setMark(6); const int n = t.s->read(b, 6); if (mt(t.s, b, n, "true", 4)) { o = true; t.s->rewindToMark(); t.s->skip(4); return t; } if (mt(t.s, b, n, "false", 5)) { o = false; t.s->rewindToMark(); t.s->skip(5); return t; } t.s->rewindToMark(); return t; }
// as .xg 00c9cf20
