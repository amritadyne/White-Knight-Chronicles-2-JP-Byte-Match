from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00e7a508.cpp').read()
m=re.search(r'if \(m_8 >= 0\) \{.*?\} (?=for)',s); m=m or re.search(r'if \(m_8 >= 0\) \{.*?\}',s)
R('00e7a508',[
 ('for (int i = 0; ; i++) {',['int i = 0; for (;;) {','for (int i = 0; true; ++i) {']),
 ('do { En* e = (En*)cur;',['while (true) { En* e = (En*)cur;','do { const u8* h = (const u8*)cur; En* e = (En*)h;','for (; cur < end; ) { En* e = (En*)cur;'])])
