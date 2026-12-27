from pad import *
z=open(S+'/dl_ffi/dl.c').read()
a='fm->dvsize = psize;\n                set_free_with_pinuse(p, psize, next);'; assert a in z
z=z.replace(a,'set_free_with_pinuse(p, psize, next);\n                fm->dvsize = psize;')
open(S+'/dl_ffi/dl_f.c','w').write(z)
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for s,l in sweep(z,'00b9dac4',range(lo,hi))[:4]: print(s,l[:20])
