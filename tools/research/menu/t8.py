exec(open('/tmp/claude-0/rc.py').read())
s=open('build/try/ti/done/0020990c.cpp').read()
i=s.index('struct K0'); j=s.index('struct D {',i); T8=s[i:j]
D='struct D { char p[48]; u32 u48; char q[9]; u8 b61; u16 h62, h64, h66; }; '
SF='if (fl & 1) c->fl |= 4; else c->fl &= ~4; '
