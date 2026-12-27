from alt2 import R
import re,os
S=os.environ['S']
for a in ['00d15d30','00d15fa0']:
    t=open(S+'/keep/hj_%s.cpp'%a).read()
    i=t.index('struct hkContainerResourceMap_L0'); j=t.index('struct hkContainerResourceMap :'); L=t[i:j]
    h='struct hkContainerResourceMap : hkContainerResourceMap_L1 {'
    b='struct hkResourceMap { virtual ~hkResourceMap() {} virtual void* fo(const char*) const = 0; };'
    bb=['struct hkResourceMap { hkResourceMap() {} virtual ~hkResourceMap() {} virtual void* fo(const char*) const = 0; };','struct hkResourceMap { virtual ~hkResourceMap(); virtual void* fo(const char*) const = 0; };','struct hkResourceMap { virtual void* fo(const char*) const; };']
    V=[(L+h,x) for x in ['struct hkContainerResourceMap : hkResourceMap {','struct hkContainerResourceMap_L0 : hkResourceMap { }; struct hkContainerResourceMap : hkContainerResourceMap_L0 {','struct hkContainerResourceMap_L0 : hkResourceMap { hkContainerResourceMap_L0() {} }; struct hkContainerResourceMap : hkContainerResourceMap_L0 {','struct hkContainerResourceMap_L0 : hkResourceMap { virtual ~hkContainerResourceMap_L0() {} }; struct hkContainerResourceMap : hkContainerResourceMap_L0 {']]
    R(a,[(L+h,[x for _,x in V]),(b,bb),('Rc* c) { Aq<Rh*> a;',['Rc* c) : m_4() { Aq<Rh*> a;'])],show=400)
