#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ct_01028b74 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual u16 widen(char c); virtual void v11(); virtual char narrow(u16 c, char d); char p[16 - 4]; const short* m_16; };
extern "C" const u16* fn_01028b74(Ct_01028b74* s, u16* a, const u16* b) { for (; a != b; ++a) { unsigned char c = s->narrow(*a, 0); if ((char)c != 0) *a = s->widen((char)s->m_16[(unsigned char)c]); } return b; }
struct Ct_01028d40 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual u16 widen(char c); virtual void v11(); virtual char narrow(u16 c, char d); char p[12 - 4]; const short* m_16; };
extern "C" const u16* fn_01028d40(Ct_01028d40* s, u16* a, const u16* b) { for (; a != b; ++a) { unsigned char c = s->narrow(*a, 0); if ((char)c != 0) *a = s->widen((char)s->m_16[(unsigned char)c]); } return b; }
