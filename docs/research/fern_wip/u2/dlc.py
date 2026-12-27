from pad import *
z=open(S+'/dl_ffi/dl.c').read()
i,j=cut(z,'00ba0be8'); V=[];N=[]
BODY='mchunkptr mn; mchunkptr msp = align_as_chunk(tbase); mstate m = (mstate)(chunk2mem(msp)); memset(m, 0, msize); msp->head = (msize|PINUSE_BIT|CINUSE_BIT); m->seg.base = m->least_addr = tbase; m->seg.size = m->footprint = m->max_footprint = tsize; m->magic = mparams.magic; m->mflags = mparams.default_mflags | USE_NONCONTIGUOUS_BIT; init_bins(m); mn = next_chunk(mem2chunk(m)); init_top(m, mn, (size_t)((tbase + tsize) - (char*)mn) - TOP_FOOT_SIZE); check_top_chunk(m, m->top); '
INL='static mstate init_user_mstate(char* tbase, size_t tsize) { size_t msize = pad_request(sizeof(struct malloc_state)); '+BODY+' return m; }\n'
INL2=INL.replace(' return m; }',' if (sys_lwmutex_create(&m->mutex, g_011bf108_)) ABORT; return m; }')
C='tsize > msize + TOP_FOOT_SIZE && tsize < (size_t)-(msize + TOP_FOOT_SIZE + mparams.page_size)'
L='if (sys_lwmutex_create(&m->mutex, g_011bf108_)) ABORT; '
M='size_t msize = pad_request(sizeof(struct malloc_state)); init_mparams(); '
X=[('ret in',INL+'mstate F(void* base, size_t tsize) { '+M+'if ('+C+') { mstate m = init_user_mstate((char*)base, tsize); '+L+'return m; } return 0; }'),
('ret in2',INL2+'mstate F(void* base, size_t tsize) { '+M+'if ('+C+') return init_user_mstate((char*)base, tsize); return 0; }'),
('m=0',INL2+'mstate F(void* base, size_t tsize) { mstate m = 0; '+M+'if ('+C+') m = init_user_mstate((char*)base, tsize); return m; }'),
('m=0 L',INL+'mstate F(void* base, size_t tsize) { mstate m = 0; '+M+'if ('+C+') { m = init_user_mstate((char*)base, tsize); '+L+'} return m; }'),
('not',INL2+'mstate F(void* base, size_t tsize) { '+M+'if (!('+C+')) return 0; return init_user_mstate((char*)base, tsize); }'),
('mspace',INL+'mspace F(void* base, size_t tsize) { mstate m = 0; '+M+'if ('+C+') { char* tbase = (char*)base; m = init_user_mstate(tbase, tsize); '+L+'} return (mspace)m; }'),
('direct','mstate F(void* base, size_t tsize) { '+M+'if ('+C+') { char* tbase = (char*)base; '+BODY+L+'return m; } return 0; }'),
('else','mstate F(void* base, size_t tsize) { mstate r; '+M+'if ('+C+') { char* tbase = (char*)base; '+BODY+L+'r = m; } else r = 0; return r; }')]
for n,x in X:
    x=x.replace('F(','fn_00ba0be8(')
    for ab in ('abort','noret'): V.append(z[:i]+x+'\n'); N.append((n,)); break
    y=x.replace('void* base','size_t base'); V.append(z[:i]+y+'\n'); N.append((n,'szt'))
r=gos('00ba0be8',V,300); print([(s,N[k]) for s,_,k in r])
i,j=cut(z,'00ba0988'); V=[];N=[]
for sig,mm in (('void* oldmem',''),('void* old','void* oldmem = old; '),('size_t old','void* oldmem = (void*)old; ')):
  for cond in ('((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes','!((size_t)oldmem & (alignment - 1)) && bytes <= oldsize'):
    for b in ('if (oldmem == 0) return fn_00ba043c(m, alignment, bytes); { size_t oldsize = chunksize(mem2chunk(oldmem)); if (%s) return fn_00ba0738(m, oldmem, bytes); { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem == 0) return 0; memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes); internal_free(m, oldmem); return newmem; } }',
     'mchunkptr p = mem2chunk(oldmem); if (oldmem == 0) return fn_00ba043c(m, alignment, bytes); if (%s) return fn_00ba0738(m, oldmem, bytes); { void* newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes); internal_free(m, oldmem); } return newmem; }'.replace('oldsize','chunksize(p)'),
     'if (oldmem != 0) { size_t oldsize = chunksize(mem2chunk(oldmem)); void* newmem; if (%s) return fn_00ba0738(m, oldmem, bytes); newmem = fn_00ba043c(m, alignment, bytes); if (newmem != 0) { memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes); internal_free(m, oldmem); } return newmem; } return fn_00ba043c(m, alignment, bytes);'):
      c=cond.replace('oldsize','chunksize(p)') if 'p = mem2' in b else cond
      for ms in ('mstate m','mspace m'):
        V.append(z[:i]+'void* fn_00ba0988(%s, %s, size_t bytes, size_t alignment) { %s%s }\n'%(ms,sig,mm,b%c)); N.append((sig,cond[:3],b[:12],ms))
r=gos('00ba0988',V,300); print([(s,s2,N[k]) for s,s2,k in r][:10])
