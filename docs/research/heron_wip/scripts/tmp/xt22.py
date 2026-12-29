exec(open('/tmp/claude-0/xt21.py').read().split("a='if (!stub")[0])
R=re.compile(r'p->f12 = 0; p->h6 = (\d);')
L=[]
for n,f in {'sw':r'p->h6 = \1; p->f12 = 0;','fl':r'float z = 0; p->f12 = z; p->h6 = \1;','f0':r'p->f12 = 0.0f; p->h6 = \1;','m':r'p->go(\1);','m2':r'p->go2(\1);','m3':r'p->go3(\1);'}.items():
    L.append((n,R.sub(f,s).replace('float f12; };','float f12; void go(int h) { h6 = h; f12 = 0; } void go2(int h) { f12 = 0; h6 = h; } void go3(u16 h) { f12 = 0; h6 = h; } };')))
best(L)
A=[m.start() for m in re.finditer(r'0; \}? ?return 0; \}|return 0; \}',s)]
open('build/heron/uk/00118cc4.cpp','w').write(s)
