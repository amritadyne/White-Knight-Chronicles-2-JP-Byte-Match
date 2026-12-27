from pad import *
z=open(S+'/dl_ffi/dl.c').read()
i,j=cut(z,'00ba0988'); V=[];N=[]
H='void* fn_00ba0988(mstate m, void* oldmem, size_t bytes, size_t alignment) { if (oldmem == 0) return fn_00ba043c(m, alignment, bytes); '
W=[('dowhile','size_t oldsize = chunksize(mem2chunk(oldmem)); void* newmem; if (((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes) return fn_00ba0738(m, oldmem, bytes); newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { size_t n = oldsize; if (n > bytes) n = bytes; memcpy(newmem, oldmem, n); internal_free(m, oldmem); } return newmem;'),
('chunk p','mchunkptr p = mem2chunk(oldmem); size_t oldsize = chunksize(p); void* newmem; if (((size_t)oldmem & (alignment - 1)) == 0) { if (oldsize >= bytes) return fn_00ba0738(m, oldmem, bytes); } newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes); internal_free(m, oldmem); } return newmem;'),
('neg','size_t oldsize = chunksize(mem2chunk(oldmem)); if (((size_t)oldmem & (alignment - 1)) != 0 || oldsize < bytes) { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes); internal_free(m, oldmem); } return newmem; } return fn_00ba0738(m, oldmem, bytes);'),
('min','size_t oldsize = chunksize(mem2chunk(oldmem)); if (((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes) return fn_00ba0738(m, oldmem, bytes); { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, bytes > oldsize ? oldsize : bytes); internal_free(m, oldmem); } return newmem; }'),
('ule','size_t oldsize = chunksize(mem2chunk(oldmem)); if (((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes) return fn_00ba0738(m, oldmem, bytes); { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, oldsize <= bytes ? oldsize : bytes); internal_free(m, oldmem); } return newmem; }'),
('ge','size_t oldsize = chunksize(mem2chunk(oldmem)); if (((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes) return fn_00ba0738(m, oldmem, bytes); { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, bytes < oldsize ? bytes : oldsize); internal_free(m, oldmem); } return newmem; }')]
for n,w in W:
  for h in (H,H.replace('mstate m, void* oldmem','mspace m, size_t oldmem')):
   for q in (0,7,20):
    w2=w if h is H else w.replace('mem2chunk(oldmem)','mem2chunk((void*)oldmem)').replace('(size_t)oldmem','oldmem').replace('fn_00ba0738(m, oldmem','fn_00ba0738(m, (void*)oldmem').replace('newmem, oldmem','newmem, (void*)oldmem').replace('free(m, oldmem','free(m, (void*)oldmem')
    V.append(z[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+h+w2+' }\n'); N.append((n,h is H,q))
r=gos('00ba0988',V,300); print([(s,s2,N[k]) for s,s2,k in r][:14])
