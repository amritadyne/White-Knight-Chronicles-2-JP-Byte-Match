import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n451 import *
x='_0102938c'; Q=lambda s:s.replace('@',x)
t=ios2(x,'wchar_t','s').replace('g_01552cc8','g_01552f40').replace('g_01557128','g_0157f48c').replace('g_0122dc10','g_0122dda8')
t=t.replace(Q('struct Li@ { u32 z[36];'),Q('struct Cv@ { u32 a, b; }; extern "C" { u32 fn_00b95b68(); u32 fn_00b97b68(); }\nstruct Li@ { u32 z[36]; Cv@ gc() const { Cv@ c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; }'))
t=t.replace(Q('Tv@ t; virtual'),Q('Tv@ t; Cv@ v; virtual void i1(); virtual void i2(); virtual void i3(); virtual void i4(); virtual')).replace(Q('void init(const Li@&) { t = gt@();'),Q('void init(const Li@& i) { t = gt@(); v = i.gc();'))
s='_ZN11Io%sI%sE4initEPvb'%(x,'w'); r=run('0102938c',s,[(t,'')],['-O2']); print(r[0][0],r[0][1][:500]); open(S+'/dn/sg_0102938c.cpp','w').write(t+'// as .%s 0102938c\n'%s)
