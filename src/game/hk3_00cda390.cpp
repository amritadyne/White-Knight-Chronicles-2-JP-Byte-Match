// Which kind of packfile a stream holds: binary (two magic words), xml (one of three opening tags) or unknown.
#include "wkc2.h"
struct StreamReader { virtual ~StreamReader(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual int setMark(int limit); virtual void rewindToMark(); };
extern "C" { void fn_00c86b30(void* p, int v, int n); int fn_00c86adc(const char* s); int fn_00c86ff0(const char* a, const char* b, int n); }
struct Header { int magic[2]; int userTag; int version; u8 rules[4]; int z[5]; char contents[16]; int pad[2]; Header() { fn_00c86b30(this, -1, sizeof(*this)); magic[0] = 0x57e0e057; magic[1] = 0x10c0c010; contents[0] = 0; } };
struct Format { int v; Format(int x) : v(x) {} };
static inline int mn(int a, int b) { return b < a ? b : a; }
static inline const char* fd(const char* p, const char* e) { for (; p != e; p++) { if (*p == '<') return p; } return 0; } static inline const char* fd2(const char* p, const char* e) { while (p != e && *p != '<') p++; return p; }
Format detect(StreamReader* s) __asm__("xg");
Format detect(StreamReader* s) { char buf[64]; s->setMark(64); const int n = s->read(buf, 64); if (n != 64) return 0; s->rewindToMark(); Header h; const Header& w = *(const Header*)buf; if (w.magic[0] == h.magic[0] && w.magic[1] == h.magic[1]) return 2; const char* pat[] = { "<?xml", "<hkpackfile", "<hksection", 0 }; const char* const e = buf + 64; for (char* p = buf; p != e; p++) { if (*p == '<') { const int rem = (int)(e - p);  for (int i = 0; pat[i] != 0; i++) { const char* const c = pat[i]; if (fn_00c86ff0(p, c, mn(rem, fn_00c86adc(c))) == 0) return 3; }  break; } } return 1; }
// as .xg 00cda390
