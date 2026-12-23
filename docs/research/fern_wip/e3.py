S='/tmp/claude-0/s/551377546439/scratchpad/'
for f in ('p27.py','p25.py'):
    t=open(S+f).read()
    t=t.replace("void* fn_00525adc(void* m, u32 id);","int fn_00525adc(void* m, u32 id);")
    open(S+f,'w').write(t)
t=open(S+'p26.py').read()
t=t.replace("(0051387c|0016820c|00525adc)","(0051387c|0016820c)")
open(S+'p26.py','w').write(t)
t=open(S+'p27.py').read()
t=t.replace("k=b.rfind('extern \"C\" int F(')","return r; k=0").replace('void* t = fn_00525adc','int t = fn_00525adc')
open(S+'p27.py','w').write(t)
