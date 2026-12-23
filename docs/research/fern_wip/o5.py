import o1; from o1 import *
s=dict(F['00b27f08'])['a0i']; F.clear()
s=s.replace('struct Ky { u16 i; u16 g; };','union Ky { struct { u16 i; u16 g; }; u32 w; };')
for nm in ('fn_00b2ac1c','fn_00b2e380'):
    t=s.replace('extern "C" void fn_00b2ac1c(void*, u32);',nt('void','fn_00b2ac1c','void*, u32') if nm=='fn_00b2ac1c' else 'extern "C" void fn_00b2ac1c(void*, u32);')
    F.setdefault('00b27f08',[]).append((nm,t))
if __name__=='__main__': main()
