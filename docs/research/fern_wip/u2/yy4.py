from alt import *
s=open(S+'/keep/hz_00a7be34.cpp').read(); print(s[-900:])
i=s.index('int a'); j=s.index(' stub_00a92520(); e->m_48'); V=[]
cl='if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28); '
c2='fn_00bc80a0(e->m_144, 0, e->m_8->m_32); '
for a in ('int a; int c; if (on) { a = 8; c = 8; } else { %s if (e->m_144) { a = 24; c = 24; %s } else { a = 8; c = 8; } }','int a = 8; int c = 8; if (on) goto x; %s if (e->m_144) { %s a = 24; c = 24; } x:','int a; if (on) { a = 8; } else { %s a = 24; if (e->m_144) { %s } else a = 8; } int c = a;','int a, c; if (on) a = c = 8; else { %s a = c = 24; if (e->m_144) { %s } else a = c = 8; }','int a = 8, c = 8; if (__builtin_expect(!on, 0)) { %s if (e->m_144) { a = c = 24; %s } }'):
  x=s[:i]+a%(cl,c2)+s[j:]; x=re.sub(r'e->m_48 \|= \w','e->m_48 |= c',x); V.append(x)
  V.append(x.replace('if (e->m_140) fn','if (e->m_140 != 0) fn').replace('void* m_140; void* m_144;','int m_140; int m_144;').replace('fn_00bc80a0(e->m_14','fn_00bc80a0((void*)e->m_14'))
run('00a7be34',V,900)
