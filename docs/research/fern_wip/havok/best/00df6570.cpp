#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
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
struct Sh; extern const float ft[] __asm__("g_012103b8"); struct Mo { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void il(hkV* o) const; float ma() const __asm__("fn_00dfcea8"); }; struct Co { const Sh* m_0; u32 z[6]; u32 m_28; }; struct Ci { u32 m_0; const Sh* m_4; u32 m_8; u8 m_12; u16 m_14; hkV m_16, m_32, m_48, m_64, m_80[3], m_128; float m_144, m_148, m_152; u32 m_156; float m_160, m_164, m_168, m_172, m_176; u8 m_180; hkBool m_181; u8 m_182, m_183, m_184, m_185; hkBool m_186; };
#define A(T, o) (*(const T*)((const char*)this + o))
struct RB { const Mo* gm() const { return &A(Mo, 224); } float ma() const { return gm()->ma(); } void il(hkV* o) const { gm()->il(o); } const hkV& ps() const { return A(hkV, 352); } u32 v0[4]; Co m_16; void gc(Ci& o) const; };
void RB::gc(Ci& o) const { o.m_186 = (A(u8, 33) & 1) != 0; o.m_184 = A(u8, 204); o.m_185 = A(u8, 205); o.m_14 = A(u16, 166); o.m_181 = A(signed char, 233) != -1; o.m_8 = A(u32, 528); o.m_160 = A(float, 140); const Co& c = m_16; o.m_12 = A(u8, 136); o.m_164 = A(float, 144); o.m_148 = A(float, 404); o.m_152 = A(float, 408); o.m_48 = A(hkV, 432); o.m_64 = A(hkV, 448); o.m_144 = ma(); il(o.m_80); o.m_180 = A(u8, 232); o.m_182 = A(u8, 414); o.m_168 = ft[A(u8, 412)]; o.m_172 = ft[A(u8, 413)]; o.m_16 = A(hkV, 288); o.m_32 = A(hkV, 352); o.m_128 = A(hkV, 368); o.m_4 = c.m_0; o.m_0 = c.m_28; o.m_176 = A(float, 92); o.m_183 = A(u8, 42); o.m_156 = A(u16, 510) << 16; o.m_4 = c.m_0; }
// as ._ZNK2RB2gcER2Ci 00df6570