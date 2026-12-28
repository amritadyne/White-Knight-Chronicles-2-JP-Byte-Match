// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} };
struct W { virtual int w0(); virtual int w1(); virtual int w2(); virtual int w3(); virtual int w4(); virtual int w5(); virtual int w6(); virtual int w7(const void*, const void*); }; struct T { virtual int v0(); virtual int v1(); virtual int v2(); virtual int v3(); virtual int v4(); virtual int v5(); virtual int v6(); virtual const void* v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual void v13(); u32 z[5]; W* m_24; };
static inline bool nt(bool b) { return b ? 0 : 1; }static inline bool nt(int b) { return b ? 0 : 1; }bool f_00cda9b8(T* t, const void* b) { t->v13(); bool q = t->m_24->w7(t->v7(), b); return !q; }
