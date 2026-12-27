from alt import *
s=open(S+'/keep/hz_00a7be34.cpp').read()
i=s.index('int a'); j=s.index(' stub_00a92520(); e->m_48'); V=[]
cl='if (e->m_140) fn_00bc80a0(e->m_140, 0, e->m_8->m_28); '
c2='if (e->m_144) fn_00bc80a0(e->m_144, 0, e->m_8->m_32); '
for a in ('int a; int c; if (on) { a = 8; c = 8; } else { %s a = 24; c = 24; %s }','int a = 8; int c = 8; if (!on) { %s a = 24; c = 24; %s }','int a = 8; int c = 8; if (!on) { %s %s a = 24; c = 24; }','int a, c; if (!on) { %s %s a = 24; c = 24; } else { a = 8; c = 8; }','if (!on) { %s %s } int a = on ? 8 : 24; int c = a;','int c = 8; if (!on) { %s %s c |= 16; } int a = c;'):
  x=s[:i]+a%(cl,c2)+s[j:]; x=re.sub(r'e->m_48 \|= \w','e->m_48 |= c',x); x=re.sub(r'm_76 \|= \w','m_76 |= a',x); V+=[x,x.replace('e->m_48 |= c','e->m_48 |= Z').replace('m_76 |= a','m_76 |= c').replace('|= Z','|= a')]
run('00a7be34',V,900)
