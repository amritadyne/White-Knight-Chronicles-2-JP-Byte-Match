import sys; from beam import *; import check
a=int(sys.argv[1],16); t=open(sys.argv[2]).read(); o=Original(); F=load_functions()
b=compile_texts({'0':t},{'0':P.flags_at(a)})['0']; ob=Object(b)
for n,sec,st,sz in ob.functions():
    if n==f'.fn_{a:08x}':
        x=ob.section_bytes(sec)[st:st+sz]; y=o.read(a,F[a]); m=reloc_masks(ob,sec,st,sz)
        print(sz,F[a],check.aligned_match(x,y,m),check._pads([int.from_bytes(y[i:i+4],'big') for i in range(0,len(y),4)]))
        i=j=0
        while i<sz and j<F[a]:
            p,q=int.from_bytes(x[i:i+4],'big'),int.from_bytes(y[j:j+4],'big')
            if q==0x60000000 and p!=q: j+=4; continue
            k=m.get(i,(0,None))
            if (p&~k[0])!=(q&~k[0]): print(hex(i),hex(j),'%08x %08x'%(p,q),k)
            i+=4;j+=4
