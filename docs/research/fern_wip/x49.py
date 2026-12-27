from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00e64ac0').read()
ty='T ty() const { return (T)m_0_; }'
sw=s[s.index('switch (x->ty())'):]
mm=re.search(r'switch \(x->ty\(\)\) \{(.*?)\} \} \} \}',s)
cs=mm.group(1); print(cs)
R('00e64ac0',[('u16 m_0_;',['struct En { u16 v; operator T() const { return (T)v; } }; En m_0_;','struct En { u16 v; operator T() const { return (T)v; } bool operator==(T t) const { return v == t; } }; En m_0_;']),(ty,['T ty() const { return (T)(int)m_0_; }','const T ty() const { const T t = (T)m_0_; return t; }']),
 (cs,[cs.replace('case 28','case 27: break; case 28'),cs.replace('case 23','case 22: break; case 23'),cs.replace('case 23','case 0: case 23'),cs.replace('default: break;','default: ;'),cs.replace('default: break;','case 1000: default: ;'),cs.replace('default: break;','default: __asm__(""); break;'),cs.replace('case 23:','case -1: break; case 23:'),cs.replace('case 28','case 25: case 27: break; case 28'),cs.replace('case 28','case 29: break; case 28'),cs.replace('case 28','case 30: break; case 28')]),
 ('switch (x->ty())',['switch (x->ty() + 0)','switch ((int)x->ty() - 0)','int y = x->ty(); switch (y)','At::T y; y = x->ty(); switch (y)','switch (long(x->ty()))','switch ((unsigned)x->ty())','switch (((int)x->m_0_))'])])
