from pad import *
z=open(S+'/dl_ffi/dl_m5.c').read(); i,j=cut(z,'00ba0988'); H=z[:i]
SG='void* fn_00ba0988(mstate m, void* oldmem, size_t bytes, size_t alignment) { '
C='((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes'
ST='if (oldmem == 0) return fn_00ba043c(m, alignment, bytes); { size_t oldsize = chunksize(mem2chunk(oldmem)); if (%s) return fn_00ba0738(m, oldmem, bytes); '%C
V=[('inl','static void* mv(mstate m, void* n, void* o, size_t s) { if (n != 0) { memcpy(n, o, s); fn_00b9dac4(m, o); } return n; }\n'+SG+ST+'return mv(m, fn_00ba043c(m, alignment, bytes), oldmem, oldsize < bytes ? oldsize : bytes); } }'),
('inl2','static void* mv(mstate m, void* o, size_t a, size_t b, size_t s) { void* n = fn_00ba043c(m, a, b); if (n != 0) { memcpy(n, o, s < b ? s : b); fn_00b9dac4(m, o); } return n; }\n'+SG+ST+'return mv(m, oldmem, alignment, bytes, oldsize); } }'),
('volp',SG+ST+'{ void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem) { char* o = (char*)oldmem; memcpy(newmem, o, oldsize < bytes ? oldsize : bytes); fn_00b9dac4(m, o); } return newmem; } } }'),
('uncond n',SG+ST+'{ void* newmem = fn_00ba043c(m, alignment, bytes); size_t n = (oldsize < bytes) ? oldsize : bytes; if (newmem) { memcpy(newmem, oldmem, n); fn_00b9dac4(m, oldmem); } return newmem; } } }'),
('size_t p',SG.replace('void* oldmem','size_t om')+'void* oldmem = (void*)om; '+ST+'{ void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem) { memcpy(newmem, oldmem, (oldsize < bytes) ? oldsize : bytes); fn_00b9dac4(m, oldmem); } return newmem; } } }'),
('mspace',SG.replace('mstate m','mspace msp')+'mstate m = (mstate)msp; '+ST+'{ void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem) { memcpy(newmem, oldmem, (oldsize < bytes) ? oldsize : bytes); fn_00b9dac4(msp, oldmem); } return newmem; } } }')]
gos('00ba0988',[H+v+'\n' for n,v in V]+[(H+v+'\n').replace('void fn_00b9dac4(mspace msp, void* mem) {','void* memcpyX(void*,const void*,size_t);\nvoid fn_00b9dac4(mspace msp, void* mem) {') for n,v in V],300)
# outside the file: only declarations
K='#include "wkc2_dlmalloc.h"\ntypedef void* mspace; void* fn_00ba043c(mspace, size_t, size_t); void* fn_00ba0738(mspace, void*, size_t); void fn_00b9dac4(mspace, void*); void* memcpy(void*, const void*, size_t);\n'
gos('00ba0988',[K+v+'\n' for n,v in V]+[K.replace('void* memcpy(','void* fn_00b90ec8(')+v.replace('memcpy(','fn_00b90ec8(')+'\n' for n,v in V],300)
