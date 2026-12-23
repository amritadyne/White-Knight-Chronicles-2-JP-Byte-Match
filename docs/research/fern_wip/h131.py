from h69 import *
T={}
for n,f in (('ch','s_ch'),('ok','s_okb'),('fn2','s_fn2'),('g','s_g')):
    b=open(f'build/try/ke/{f}.cpp').read()
    for ty in ('int','u32','u8','s8','char'):
        c=b.replace('bool stub_0045e48c(G* m) { bool r;',f'{ty} stub_0045e48c(G* m) {{ {ty} r;')
        assert c!=b
        for k,t in enumerate(('!(u8)stub_0045e48c(m)','!stub_0045e48c(m)','(stub_0045e48c(m) & 255) == 0','!(bool)(u8)stub_0045e48c(m)')):
            T[f'{n}{ty}{k}']=c.replace('!stub_0045e48c(m)',t)
sv(0x462968,T,5)
