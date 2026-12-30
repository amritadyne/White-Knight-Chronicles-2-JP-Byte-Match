// A floating point number read from a stream: skips white space, collects the characters of a number, rewinds, skips them and converts.
#include "wkc2.h"
struct StreamReader { virtual ~StreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual StreamReader* setMark(int limit); virtual void rewindToMark(); };
struct Istream { int z[2]; StreamReader* s; };
static inline bool isDigit(char c) { return c >= '0' && c <= '9'; }
static inline void eatWhite(StreamReader* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
extern "C" double fn_00bcdc30(const char* s, char** e, int k);
static inline bool isStart(char c) { return isDigit(c) || c == '+' || c == '-' || c == '.' || c == ','; }
static inline bool isPart(char c) { return isDigit(c) || c == '+' || c == '-' || c == 'E' || c == 'e' || c == '.' || c == ','; }
static inline int scan(char* b, int n) { int i; if (n == 0 || !isStart(b[0])) return 0; for (i = 1; i < n; i++) { const char c = b[i]; if (!isPart(c)) return i; if (c == '.' || c == ',') b[i] = '.'; } return i; }
static inline void readFloat(StreamReader* s, float& o) { eatWhite(s); char b[256]; s->setMark(255); const int n = s->read(b, 255); const int i = scan(b, n); s->rewindToMark(); s->skip(i); b[i] = 0; o = -1.0f; if (i > 0) o = (float)fn_00bcdc30(b, 0, 0); }
Istream& rd(Istream& t, double& o) __asm__("xg"); Istream& rd(Istream& t, double& o) { float v; readFloat(t.s, v); o = v; return t; }
// as .xg 00c9c6c0
