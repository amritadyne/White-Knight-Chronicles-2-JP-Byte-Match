from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00f9bd90.cpp').read()
d=re.search(r'const [a-z0-9]* pt = [^;]*;',s).group(0)
R('00f9bd90',[(d,['const int pt = v & 0x3ffff;','const u32 pt = v & 0x3ffff;','const int pt = (int)v & 0x3ffff;','const float fpt = (float)(int)(v & 0x3ffff); const int pt = v & 0x3ffff;','const int pt = *p & 0x3ffff;']),('(float)pt',['(float)(int)pt','(float)(s32)(v & 0x3ffff)','(float)(s64)(int)pt']),('const u32 v = *p;',['const int v = *p;'])])
E='En* e = (En*)cur;'
R('00e7a508',[(E,['En* e = (En*)(u32)cur;','En& e_ = *(En*)cur; En* e = &e_;']),('m_0, m_4 * 4, a','m_0, m_4 * 4, a') if 0 else ('m_0, m_4 * 4, a',['(const void*)m_0, (int)(m_4 * sizeof(void*)), a']),('ac(int t, const char* n, const void* p,',['ac(int t, const char* n, void* p,','ac(int t, const char* n, u32 p,']),('n = 32; goto L;',['n = 32; goto L;'])])
