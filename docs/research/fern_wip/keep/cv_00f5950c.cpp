#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } extern const VB g_012268d0, g_012268e0; struct Bd { u32 z[35]; float m_140; u32 y[20]; struct Mo { u32 z[24]; hkV m_96; u32 y[24]; hkV m_208, m_224; } m_224; void pv(const hkV& p, hkV& v) const { V4 r = vec_sub(p.q, m_224.m_96.q); V4 w = m_224.m_224.q; v.q = vec_add(vec_nmsub(vec_perm(w, w, g_012268e0), vec_perm(r, r, g_012268d0), vec_madd(vec_perm(w, w, g_012268d0), vec_perm(r, r, g_012268e0), z4())), m_224.m_208.q); } }; struct Cc { u32 z[4]; s8 m_16; u8 y[7]; u8 m_24; Bd* bd() const { return m_24 == 1 ? (Bd*)((char*)this + m_16) : 0; } }; struct Ct { hkV p, n; }; struct Cp { Ct c; u32 z; u32 y; const Cc* m_40; u32 m_44; }; struct Ou { Ct c; float m_32; Bd* m_36; u32 m_40; int m_44; u32 z[6]; float m_72, m_76, m_80; }; struct Wi { u32 z[32]; hkV m_128; u32 y[20]; }; struct Su { u32 z[8]; float m_32; u32 y[3]; }; struct S5 { u32 z[2]; Su* m_8; }; struct S2 { u32 z[33]; float m_132; }; struct Ve { u32 z[6]; Bd* m_24; S2* volatile m_28; u32 y[5]; S5* m_52; u32 x[4]; Wi* m_72; }; struct Lw { void go(Ve* v, int w, const Cp& c, u64 o_) const; };
void Lw::go(Ve* v, int w, const Cp& c, u64 o_) const { Ou& o = *(Ou*)(u32)o_; const float len = v->m_52->m_8[w].m_32; const Wi& i = v->m_72[w]; o.c = c.c; Bd* b = c.m_40->bd(); o.m_36 = b; o.m_32 = b->m_140; o.m_40 = c.m_44; o.m_44 = -1; o.m_72 = len * ((const float*)&c.c.n)[3];  const float d = x0(d3(o.c.n.q, i.m_128.q)); __typeof__(v->m_28) b563 = v->m_28; if (!(-v->m_28->m_132 > d)) { o.m_76 = 0.0f; o.m_80 = 1.0f / b563->m_132; } else { hkV a, e; (v->m_24)->pv(o.c.p, a); b->pv(o.c.p, e); hkV r; r.q = vec_sub(a.q, e.q); const float pj = x0(d3(o.c.n.q, r.q)); const float iv = -1.0f / d; o.m_76 = pj * iv; o.m_80 = iv; } }
// as ._ZNK2Lw2goEP2VeiRK2Cpy 00f5950c
