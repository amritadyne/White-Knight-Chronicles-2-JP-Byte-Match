// 00c9d710 00c9dd10 00c9e108 00c9e8e0 00c9ecd8: number parsers, 90% of the instructions right;
// value, position and sign must stay real variables.
#include "wkc2.h"
typedef unsigned long long hkUint64_;
struct hkStreamReader { virtual ~hkStreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual void setMark(int limit); virtual void rewindToMark(); };
struct hkIstream { int z[2]; hkStreamReader* s; };
static inline int isSpace(char c) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }
static inline bool isXDigit(char c) { return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'); }
static inline bool isDigit(char c) { return c >= '0' && c <= '9'; }
static inline void eatWhite(hkStreamReader* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
static inline int digits(const char* b, int i, int n, u32 base, long long& out) { hkUint64_ v = 0; for (; i < (int)n; i++) { char c = b[i]; u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; v = v * base + d; } out = v; return i; }
static inline int parse(const char* b, int n, long long& out, char& neg) { int i = 0; neg = 0; if (b[0] == '+') i = 1; else if (b[0] == '-') { i = 1; neg = 1; } u32 base; if (n > i + 3 && b[i] == '0' && (b[i + 1] == 'x' || b[i + 1] == 'X') && isXDigit(b[i + 2])) { base = 16; i += 2; } else if (n > i + 2 && b[i] == '0' && isDigit(b[i + 1])) { base = 8; i += 1; } else base = 10; i = digits(b, i, n, base, out); return i; }
static inline void eatW2(hkStreamReader* s, char* buf) { int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
template <class T> static inline void readInt(hkStreamReader* s, T& out) { char ws[64]; char buf[256]; eatW2(s, ws); long long v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { int k; char neg; k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); if (neg) v = -v; } out = (T)v; }
extern "C" hkIstream* fn_00c9d710(hkIstream* t, int& out) { hkStreamReader* s = t->s; readInt(s, out); return t; }
extern "C" hkIstream* fn_00c9dd10(hkIstream* t, short& out) { hkStreamReader* s = t->s; readInt(s, out); return t; }
extern "C" hkIstream* fn_00c9e108(hkIstream* t, u16& out) { hkStreamReader* s = t->s; readInt(s, out); return t; }
extern "C" hkIstream* fn_00c9e8e0(hkIstream* t, long long& out) { hkStreamReader* s = t->s; readInt(s, out); return t; }
extern "C" hkIstream* fn_00c9ecd8(hkIstream* t, u32& out) { hkStreamReader* s = t->s; readInt(s, out); return t; }
