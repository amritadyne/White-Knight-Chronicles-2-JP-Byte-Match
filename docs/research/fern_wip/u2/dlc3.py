from pad import *
import itertools
z=open(S+'/dl_ffi/dl.c').read()
i,j=cut(z,'00ba0988'); V=[];N=[]
grab=[l for l in z.split('\n') if 'internal_free(' in l][:2]; print(grab)
C1='((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes'
P=[('a','mspace msp','mstate m = (mstate)msp; '),('b','mstate m','')]
MC=['memcpy(newmem, oldmem, n);','memcpy((char*)newmem, (const char*)oldmem, n);','mchunkptr q = mem2chunk(oldmem); memcpy(newmem, chunk2mem(q), n);']
FR=['internal_free(m, oldmem);','fn_00b9dac4(m, oldmem);','fn_00b9dac4(msp, oldmem);']
NL=['if (oldmem == 0) return fn_00ba043c(m, alignment, bytes); ','if (oldmem == 0) goto al; ']
RE=['return fn_00ba0738(m, oldmem, bytes);','return fn_00ba0738(m, (void*)oldmem, bytes);']
for (n,s,d),(ai,mc),(bi,fr),(ci,nl),st in itertools.product(P,enumerate(MC),enumerate(FR),enumerate(NL),(0,1)):
    if 'msp' in fr and n!='a': continue
    dc='void* newmem; size_t oldsize; ' if st else ''
    b=d+dc+nl+('{ ' if not st else '')+('oldsize' if st else 'size_t oldsize')+' = chunksize(mem2chunk(oldmem)); if (%s) %s '%(C1,RE[0])+('newmem' if st else '{ void* newmem')+' = fn_00ba043c(m, alignment, bytes); if (newmem == 0) return 0; { size_t n = oldsize < bytes ? oldsize : bytes; %s %s } return newmem;'%(mc if 'mchunk' not in mc else mc,fr)+('' if st else ' } }')+(' al: return fn_00ba043c(m, alignment, bytes);' if ci else '')
    if 'mchunkptr q' in b: b=b.replace('{ size_t n = oldsize < bytes ? oldsize : bytes; mchunkptr q','{ size_t n = oldsize < bytes ? oldsize : bytes; mchunkptr q')
    V.append(z[:i]+'void* fn_00ba0988(%s, void* oldmem, size_t bytes, size_t alignment) { %s }\n'%(s,b)); N.append((n,ai,bi,ci,st))
r=gos('00ba0988',V,300); print([(s,s2,N[k]) for s,s2,k in r][:14])
