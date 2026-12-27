// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct hkV { V4 q; void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct AC : hkReferencedObject { u32 m_8; float m_12; u32 z[6]; void* m_40; u32 m_44[3]; float m_56; AC(void* b) __asm__("fn_00f9a088"); virtual void a0(); };
struct DC : AC { float m_60, m_64; int m_68, m_72; void* m_76; hkV m_80, m_96; float m_112, m_116; int m_120; float m_124; float m_128; hkArray<int> m_132; void s1() { m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void st(int k) { m_120 = k; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void in(int) { m_120 = 1; m_12 = 1.0f; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void out(int) { m_12 = 0; m_120 = 3; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } DC(void* b, hkBool f, void* p); virtual void d0(); };
DC::DC(void* b, hkBool f, void* p) : AC(b) { m_60 = 1.0f; m_64 = 1.0f; m_40 = b; m_68 = 0; m_72 = 0; m_80.set(0, 0, 1.0f, 1.0f); m_76 = p; m_96.set(1.0f, 1.0f, 0, 0); if (f) { m_120 = 1; m_12 = 1.0f; } else { m_120 = 3; m_12 = 0; } m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; }

// as ._ZN2DCC1EPv6hkBoolS0_ 00f763dc
// as ._ZN2DCC2EPv6hkBoolS0_ 00f76ae0
