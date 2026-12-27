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
struct Dp; struct Rf { void* m_0; void* m_4; void* m_8; void* m_12; void* m_16; void* m_20; void* m_24; void* m_28; void* m_32; void* m_36; void* m_40; void* m_44; hkBool m_48, m_49, m_50; }; extern "C" { void fn_00d7cff4(); void fn_00d7cf44(); void fn_00d7cdcc(); void fn_00d7cd84(); void fn_00d7cd3c(); void fn_00d7cef0(); void fn_00d7cea4(); void fn_00d7ce5c(); void fn_00d7ce14(); void fn_00d7cf8c(); int fn_00d7ad00(Dp* d, const Rf& r, int a, int b); } int f(Dp* d) { Rf r; r.m_16 = (void*)fn_00d7cd84; r.m_20 = (void*)fn_00d7cd3c; r.m_12 = (void*)fn_00d7cdcc; r.m_36 = (void*)fn_00d7ce14; r.m_24 = (void*)fn_00d7cef0; r.m_28 = (void*)fn_00d7cea4; r.m_32 = (void*)fn_00d7ce5c; r.m_0 = (void*)fn_00d7cff4; r.m_44 = (void*)fn_00d7cf8c; r.m_4 = (void*)fn_00d7cf44; r.m_8 = 0; r.m_40 = 0; r.m_48 = true; r.m_49 = false; r.m_50 = false; return fn_00d7ad00(d, r, -1, -1); }
// as ._Z1fP2Dp 00d7cc68