# HKV: HK with variants of the root classes; O1: their options
from hk0 import HK
HKV=HK.replace('struct hkBaseObject { virtual ~hkBaseObject() {} virtual void __first_virtual(); };','struct hkBaseObject { @{_bc} virtual ~hkBaseObject() @{_bd} virtual void __first_virtual(); };').replace('u16 m_memSizeAndFlags; u16 m_referenceCount;','@{_ms} m_memSizeAndFlags; @{_rt} m_referenceCount;').replace('hkReferencedObject() { m_referenceCount = 1; }','hkReferencedObject() @{_rc} @{_cc}').replace('virtual ~hkReferencedObject() {}','virtual ~hkReferencedObject() @{_rd}',1)
assert HKV.count('@{')==7
O1=dict(_bc=['','hkBaseObject() {}','hkBaseObject() { }  hkBaseObject(int) {}'],_bd=['{}',';'],_ms=['u16','s16'],_rt=['u16','s16','mutable s16'],_rc=['{ m_referenceCount = 1; }',': m_referenceCount(1) {}'],_cc=['','hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }'],_rd=['{}',';','{ m_referenceCount = 0; }'])
