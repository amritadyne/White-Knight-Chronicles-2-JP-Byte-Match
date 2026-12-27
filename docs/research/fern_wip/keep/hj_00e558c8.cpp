#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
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
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
typedef __vector unsigned char VB; extern const VB g_012202d0, g_012202e0;struct Mo { hkV m_0; u32 z[16]; const hkV* m_80; }; static inline V4 rt(const hkV* m, const V4& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v, 0), m[0].q, z); a = vec_madd(vec_splat(v, 1), m[1].q, a); return vec_madd(vec_splat(v, 2), m[2].q, a); } static inline V4 cr(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_nmsub(vec_perm(a, a, g_012202e0), vec_perm(b, b, g_012202d0), vec_madd(vec_perm(a, a, g_012202d0), vec_perm(b, b, g_012202e0), z)); } struct SP { hkV z[2]; hkV m_32, m_48; void a(void*, Mo* a, hkV* b, Mo* c, hkV* d) const; };
void SP::a(void*, Mo* a, hkV* b, Mo* c, hkV* d) const { V4 p = rt(a->m_80, m_32.q); V4 q = rt(c->m_80, m_48.q); a->m_0.q = vec_sub(a->m_0.q, p); c->m_0.q = vec_sub(c->m_0.q, q); b[0].q = vec_sub(b[0].q, cr(p, b[1].q)); d[0].q = vec_sub(d[0].q, cr(q, d[1].q)); }
// as ._ZNK2SP1aEPvP2MoP3hkVS2_S4_ 00e558c8