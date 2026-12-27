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
  void removeAt(int i) { m_data[i] = m_data[m_size]; m_size--; }
};
struct DI { u8 a, b, c; }; struct Wo { u8 z[805]; DI m_805; }; struct DS { u32 z[2]; u8 y; u8 m_9; u16 m_10, m_12; }; struct Di; struct SM { u32 z[2]; Wo* m_8; u32 y[49]; u32 m_208; u32 x[3]; DS m_224; void s(u32 d_); };
void SM::s(u32 d_) { __typeof__(m_224) b423 = m_224; DS& t = b423; if (((Di*)d_) == 0) { t.m_12 = 0; t.m_9 = 0xff; t.m_10 = 0; return; } if (m_8) { DI& i = m_8->m_805; const u32 k = m_208 & 15; const u32 f = i.c; u32 b = ~i.b << 14; u32 a = ~i.a << 14; t.m_9 = k; if ((f & 3) >= (k & 3)) a = i.a << 14; if (f >= k) b = i.b << 14; t.m_10 = (0x3fff & t.m_10) | a; t.m_12 = (t.m_12 & 0x3fff) | b; } else { const u32 k = m_208 & 15; t.m_9 = 0; t.m_10 = (t.m_10 & 0x3fff) | ((((k & 3) - 1) >> 17 & 0x4000) - 0x4000); t.m_12 = (t.m_12 & 0x3fff) | ((-(k == 0) & 0x4000) - 0x4000); } }
// as ._ZN2SM1sEj 00df73b8
