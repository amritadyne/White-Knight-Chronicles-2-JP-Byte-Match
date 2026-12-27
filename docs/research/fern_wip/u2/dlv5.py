from dlv import *
z=open(S+'/dl_ffi/dl.c').read(); i=z.index('void fn_00b9dac4(mspace msp, void* mem) {'); j=z.index('\n}\n',i)+3; o=z[i:j]; V=[]; N=[]
D=[('',''),('size_t psize = chunksize(p);','psize = chunksize(p);')]
hd='mchunkptr p  = mem2chunk(mem);'; assert hd in o
def add(n,x): V.append(z[:i]+x+z[j:]); N.append(n)
add('base',o)
add('psize first',o.replace(hd,'size_t psize; '+hd).replace('size_t psize = chunksize(p);','psize = chunksize(p);'))
add('psize,next first',o.replace(hd,'size_t psize; mchunkptr next; '+hd).replace('size_t psize = chunksize(p);','psize = chunksize(p);').replace('mchunkptr next = chunk_plus','next = chunk_plus'))
add('p2',o.replace('size_t psize = chunksize(p);\n        mchunkptr next = chunk_plus_offset(p, psize);','size_t psize = chunksize(p0);\n        mchunkptr next = chunk_plus_offset(p0, psize); mchunkptr p = p0;').replace(hd,'mchunkptr p0 = mem2chunk(mem);').replace('check_inuse_chunk(fm, p)','check_inuse_chunk(fm, p0)').replace('ok_address(fm, p) && ok_cinuse(p)','ok_address(fm, p0) && ok_cinuse(p0)').replace('USAGE_ERROR_ACTION(fm, p);\n',';'))
add('fm first',o.replace('    mstate fm = (mstate)msp;\n','').replace(hd,'mstate fm = (mstate)msp; '+hd))
add('assign p late',o.replace(hd,'size_t psize; mchunkptr p; p = mem2chunk(mem);').replace('size_t psize = chunksize(p);','psize = chunksize(p);'))
r=go('00b9dac4',V,900); print([N[k] for _,k in r])
