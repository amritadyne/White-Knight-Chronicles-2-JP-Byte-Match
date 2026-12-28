#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; u32 m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (0x3fffffff & m_capacityAndFlags) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { V4 z = {0,0,0,0}; return z; } static inline V4 dt4(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(s, s, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct hW { V4 q; float& operator[](int i) { return ((float*)this)[i]; } }; static inline float dx(const hW& a, const hW& b) { return x0(dt4(a.q, b.q)); } static inline float dy(const hW& a, const hW& b) { hW r; r.q = dt4(a.q, b.q); return r[0]; } static inline float dz(const hW& a, const hW& b) { union { V4 q; float r[4]; } u; V4 m = vec_madd(a.q, b.q, z4()); m = vec_add(m, vec_sld(m, m, 8)); u.q = vec_add(m, vec_sld(m, m, 4)); return u.r[0]; } struct M4 { hW c[4]; float& o(int r, int k) { return ((float*)c)[k * 4 + r]; } }; static inline void sw(float& a, float& b) { const float& t = b; b = a; a = t; } static inline void tr(M4& m) { sw(m.o(0,2), m.o(2,0)); sw(m.o(0,3), m.o(3,0)); sw(m.o(0,1), m.o(1,0)); sw(m.o(1,2), m.o(2,1)); sw(m.o(1,3), m.o(3,1)); sw(m.o(2,3), m.o(3,2)); }
void f(M4& o, const M4& a, const M4& b) { M4 t; { V4 a0 = a.c[0].q; V4 a1 = a.c[1].q; V4 a2 = a.c[2].q; t.c[0].q = a0; t.c[1].q = a1; t.c[3].q = a.c[3].q; t.c[2].q = a2; } tr(t); for (int i = 0; i < 4; i++) { hW& r = o.c[i]; const hW& v = b.c[i]; for (int j = 0; j < 4; j++) r[j] = dx(t.c[j], v); } }
// as ._Z1fR2M4RKS_S2_ 00fcf3c8