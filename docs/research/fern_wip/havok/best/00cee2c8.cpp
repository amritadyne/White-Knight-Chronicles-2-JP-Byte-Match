#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject_L0 : hkBaseObject { virtual ~hkReferencedObject_L0() {} }; struct hkReferencedObject_L1 : hkReferencedObject_L0 { virtual ~hkReferencedObject_L1() {} }; struct hkReferencedObject : hkReferencedObject_L1 {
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
struct Rg; struct S1 : hkReferencedObject { virtual void a0(); virtual void ad(const char* s); virtual void q0(); virtual void q1(); virtual void q2(); virtual void q3(); virtual void q4(); virtual void q5(); virtual void mg(Rg& r); }; extern S1* lbl_0157f404; extern S1* lbl_0157f3e4; extern S1* lbl_0157f3f4; extern Rg lbl_01579058; extern const char* const lbl_01355248[]; extern const u32 lbl_013557f4[]; extern "C" void fn_01056a74(S1* a, const char* const* t, const void* b); struct BR : hkReferencedObject { virtual void k(); void* operator new(__SIZE_TYPE__ n) { BR* b = (BR*)TM->allocateChunk(n, 22); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} };
BR* f() { if (!lbl_0157f404 || !lbl_0157f3e4 || !lbl_0157f3f4) return 0; { BR* b = new BR; lbl_0157f3e4->mg(lbl_01579058); const char* const* t = lbl_01355248; for (; *t; ++t) (lbl_0157f3f4)->ad(*t); fn_01056a74(lbl_0157f404, lbl_01355248, lbl_013557f4); return b; } }
// as ._Z1fv 00cee2c8