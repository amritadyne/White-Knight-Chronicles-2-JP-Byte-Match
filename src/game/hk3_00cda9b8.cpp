#include "wkc2.h"
struct hkBool_00cda9b8 { char m_bool; hkBool_00cda9b8(bool b) : m_bool(b) {} };
struct W_00cda9b8 { virtual int w0(); virtual int w1(); virtual int w2(); virtual int w3(); virtual int w4(); virtual int w5(); virtual int w6(); virtual int w7(const void*, const void*); }; struct T_00cda9b8 { virtual int v0(); virtual int v1(); virtual int v2(); virtual int v3(); virtual int v4(); virtual int v5(); virtual int v6(); virtual const void* v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual void v13(); u32 z[5]; W_00cda9b8* m_24; };
static inline bool nt(bool b) { return b ? 0 : 1; }static inline bool nt(int b) { return b ? 0 : 1; }typedef enum { R0, R1 } R; u32 f_00cda9b8(T_00cda9b8* t, const void* b) { t->v13(); bool q = t->m_24->w7(t->v7(), b); return !q; }
// as ._Z10f_00cda9b8P10T_00cda9b8PKv 00cda9b8
