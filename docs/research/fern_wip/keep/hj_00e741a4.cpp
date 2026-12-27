#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
extern "C" void fn_00e7a0f0();extern "C" void fn_00e7a0c4();extern "C" void fn_00e740a8();extern "C" void fn_00e74008();extern "C" void fn_00e73fdc();extern "C" void fn_00e73fb0();extern "C" void fn_00e74868();struct CF_ { void* m_112; void* m_4; void* m_8; void* m_12; void* m_16; void* m_20; void* m_24; void* m_28; void* m_32; void* m_36; void* m_40; void* m_44; hkBool m_48, m_49, m_50; u32 y[3]; CF_() { m_48 = true; m_49 = false; m_50 = false; } }; struct Ds { void rg(const CF_& f, int a, int b) __asm__("fn_00d7ad00"); };
void f(Ds& d) { CF_ s; s.m_40 = 0; s.m_112 = (void*)fn_00e7a0f0; s.m_4 = (void*)fn_00e7a0c4; s.m_8 = 0; s.m_12 = 0; s.m_16 = 0; s.m_20 = 0; s.m_24 = (void*)fn_00e740a8; s.m_28 = (void*)fn_00e74008; s.m_32 = (void*)fn_00e73fdc; s.m_36 = (void*)fn_00e73fb0; s.m_44 = (void*)fn_00e74868; s.m_50 = false; s.m_48 = true; s.m_49 = false; d.rg(s, -1, 8); }
// as ._Z1fR2Ds 00e741a4