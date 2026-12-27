from lv import *
import re
T={}
O='struct hkFlag { char m_b; hkFlag(bool b) : m_b(b) {} };'
V={'base':O,'body':'struct hkFlag { char m_b; hkFlag(bool b) { m_b = b; } };','bool':'struct hkFlag { bool m_b; hkFlag(bool b) : m_b(b) {} };','sc':'struct hkFlag { signed char m_b; hkFlag(bool b) : m_b(b) {} };','ref':'struct hkFlag { char m_b; hkFlag(const bool& b) : m_b(b) {} };','int':'struct hkFlag { char m_b; hkFlag(int b) : m_b((char)b) {} };','chr':'struct hkFlag { char m_b; hkFlag(char b) : m_b(b) {} };','tern':'struct hkFlag { char m_b; hkFlag(bool b) : m_b(b ? 1 : 0) {} };','ass':'struct hkFlag { char m_b; hkFlag() {} hkFlag(bool b) { *this = b; } void operator=(bool b) { m_b = b; } };','cp':'struct hkFlag { char m_b; hkFlag(bool b) : m_b(b) {} hkFlag(const hkFlag& o) : m_b(o.m_b) {} };','u8':'struct hkFlag { u8 m_b; hkFlag(bool b) : m_b(b) {} };'}
for a in (0xf257d8,0xf25cd8):
    ev=events(a)
    t=H.source(o,ev,0,dict(order=1)); assert O in t
    for k,v in V.items():
        T['%08x'%a,k]=t.replace(O,v)
        T['%08x'%a,k,'raw']=re.sub(r'hkFlag\((true|false)\)',r'\1',t.replace(O,v))
import re
for x in score(T): print(x)
