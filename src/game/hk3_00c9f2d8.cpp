// hkOArchive::writeArrayGeneric, after momusdigital/fnv_decomp (hkoarchive.cpp)
#include "wkc2.h"
struct hkBool { char v; operator bool() const { return v != 0; } };
struct Writer { virtual ~Writer(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int write(const void* p, int n); };
extern "C" void* fn_00c86d2c(void* d, const void* s, int n);
static inline void sw1(char& a, char& b) { const char t = a; a = b; b = t; }
struct OArchive { u32 z[2]; Writer* m_8; hkBool m_12; void wa(const void* p, int size, int n) __asm__("xg"); };
void OArchive::wa(const void* data, int size, int n) { if (m_12) { char buf[512]; int bytes = size * n; const char* cur = (const char*)data; const int rem = bytes % 512; const int remn = rem / size; int chunk = 512; int cnt = 512 / size;
  while (bytes > 0) { if (bytes < 512) { cnt = remn; chunk = rem; } fn_00c86d2c(buf, cur, chunk);
    switch (size) { case 2: { char* p = buf; for (int i = 0; i < cnt; i++) { sw1(p[0], p[1]); p += 2; } break; } case 4: { char* p = buf; for (int i = 0; i < cnt; i++) { sw1(p[0], p[3]); sw1(p[1], p[2]); p += 4; } break; } case 8: { char* p = buf; for (int i = 0; i < cnt; i++) { sw1(p[0], p[7]); sw1(p[1], p[6]); sw1(p[2], p[5]); sw1(p[3], p[4]); p += 8; } break; } }
    m_8->write(buf, chunk); bytes -= chunk; cur += chunk; } } else m_8->write(data, size * n); }
// as .xg 00c9f2d8
