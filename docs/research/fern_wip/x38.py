from alt2 import R
import re
KD='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(KD%'00f5b724').read(); i=s.index('struct WC :'); j=s.index('static void* operator new',i)
r=re.search(r'RC\(\) : m_16\(0\) \{[^}]*\}|RC\(\) \{[^}]*\}|RC\(\) :[^{]*\{[^}]*\}',s).group(0)
A='struct WC : hkReferencedObject { u8 m_8; u8 m_9; %s virtual void w0(); }; struct RC : WC { void* m_12; Ph* m_16; RL m_20; '
B=['RC() : m_12(0), m_16(0) { %s}','RC() : m_16(0) { m_12 = 0; %s}','RC() : m_12(0), m_16(0) { m_16 = 0; %s}']
R('00f5b724',[(s[i:j],[A%'WC() {}',A%'WC() : m_8(0) {}',A%'WC() { m_8 = 0; m_9 = 1; }',A%'WC(int t) : m_8(0), m_9(t) {}'.replace('int t','int t = 1')]),(r,[b%c for b in B for c in ('m_8 = 0; m_9 = 1; ','m_9 = 1; ','')])])
