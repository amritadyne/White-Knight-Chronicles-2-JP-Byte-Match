from hv1 import *; import gmk,itertools
def mk(tm='HK_TIMER(*hkMonitorStream__m_instance, "%s", 12);',ref=1,lk=0,cl='cleanupNullPointers(reinterpret_cast<%s<void*>&>(%s));',up='a->sz()'):
  A='''template <typename T> struct %s { T* m_data; %s m_size; %s m_capacityAndFlags; T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; } int getSize() const { return m_size; }
  void removeAtAndCopy(int index) { m_size--; for (int i = index; i < m_size; i++) m_data[i] = m_data[i + 1]; } };
template <typename T> inline void cleanupNullPointers(%s<T>& a) { for (int i = a.getSize() - 1; i >= 0; i--) { if (a[i] == 0) a.removeAtAndCopy(i); } }
'''
  s='#include "wkc2.h"\n#define HK_N __null\n#include "wkc2_hktimer.h"\n'+A%('sA','u16','u16','sA')+A%('hA','int','int','hA')
  s+='''extern __thread hk_mon_stream* hkMonitorStream__m_instance;
struct En; struct Ph; struct L1 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void cb(void* e); }; struct L2 { virtual void v0(); virtual void v1(); virtual void cb(En* e); };
struct Ext { sA<L2*> m_0; }; struct En { u32 p[55]; Ext* m_dc; }; struct Is { u32 p[18]; hA<En*> m_48; };
struct Wo { u32 p[34]; int m_88; int m_8c; int m_90; int m_94; hkBool_ m_98; int m_9c; int m_a0; u32 q[42]; hA<L1*> m_14c; void f0() __asm__("fn_00e05df0"); void f1() __asm__("fn_00e05e24");
  void lock() { m_90++; } void unlock() { if (--m_90 == 0 && !m_98) { if (m_88) f1(); if (m_a0 == 1 && m_8c) f0(); } } };
extern "C" void fn_00e394b0(Wo* w, Is* a) { LK
  { hA<L1*>& l = w->m_14c; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i] != 0) { T1 l[i]->cb(a); T2 } } CL1 }
  for (int k = 0; k < a->m_48.getSize(); k++) { Ext* x = a->m_48[k]->m_dc; if (x) { sA<L2*>& l = x->m_0; for (int i = l.getSize() - 1; i >= 0; i--) { if (l[i] != 0) { T3 l[i]->cb(a->m_48[k]); T2 } } CL2 } }
  UL }
// as .fn_00e394b0 00e394b0
'''.replace('hkBool_','char').replace('T1',tm%'TtislDeacCb').replace('T2',tm%'Et').replace('T3',tm%'TtentDeacCb').replace('CL1',cl%('hA','l')).replace('CL2',cl%('sA','l')).replace('LK','w->lock();').replace('UL','w->unlock();')
  return s
if __name__=='__main__':
  s=mk(); open(S+'/hp/is1.cpp','w').write(s); init('00e394b0',s); ev([(s,'0')],out='hp/is1'); show(s,w=170); raw(s,n=0,m=60)
