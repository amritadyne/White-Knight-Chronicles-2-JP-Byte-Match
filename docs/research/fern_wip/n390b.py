import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381b as n381; from n381b import *
W=INI[0].replace(n381.PF,''); x='_00bb41b4'; c='wchar_t'
t=mk(W,x=x,c=c)
for a,b in (('fn_010264c0','fn_01029e3c'),('fn_01025564','fn_0102938c'),('g_0141e3b8','g_0141e420')): assert a in t; t=t.replace(a,b)
i=t.index('Fb%s<wchar_t> fin'%x); j=t.index('W%s::W%s()'%(x,x),i)
o='Fb@<wchar_t> fin@(noinit@), fout@(noinit@), ferr@(noinit@); In@<wchar_t> cin@(noinit@); Os@<wchar_t> cout@(noinit@), cerr@(noinit@), clog@(noinit@);\n'
t=t[:i]+('struct Ii@ { Ii@() __asm__("fn_00baf4d4"); ~Ii@() __asm__("fn_00baf2b4"); };\nstatic Ii@ ii@; static W@ wi@;\n'+o).replace('@',x)+t[j:]
f=('new (&ferr@) Fb@<wchar_t>(&g_01435080[2]); ').replace('@',x); assert f in t; t=t.replace(f,'')
k=('new (&cin@) In').replace('@',x); t=t.replace(k,f+k)
J=[(t,('b',))]
SW=(('00bb3d74','_ZN10W_00bb41b4D2Ev'),('00bb3f94','_ZN10W_00bb41b4D1Ev'),('00bb41b4','_ZN10W_00bb41b4C1Ev'),('00bb46bc','_ZN10W_00bb41b4C2Ev'),('00bb4bc4','_Z41__static_initialization_and_destruction_0ii'))
if __name__=='__main__':
  for a,sy in SW:
    R=run(a,sy,J,['-O2']); print([(x[0],J[x[2]][1],x[1][:600] if x[0]>9000 else '') for x in R])
  open(S+'/w42.cpp','w').write(J[0][0])
