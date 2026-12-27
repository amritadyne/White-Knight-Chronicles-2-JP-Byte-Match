from dlv import *
z=open(S+'/dl_ffi/dl.c').read()
o=fun(z,'fn_00ba0be8'); V=[]
for a,b in (('mstate m = 0;','else m = 0; return m;'),('mstate m;','return m; } return 0; }#'),('mstate m = 0;','return m;')):
  for ini in (0,1,2):
    x=o.replace('mstate m = 0;',a).replace('else m = 0; return m; }',b+' }').replace('} return m; } return 0; }# }','return m; } return 0; }')
    if ini==1: x='static mstate ini(char* tbase, size_t tsize) { size_t msize = pad_request(sizeof(struct malloc_state)); '+re.search(r'mchunkptr mn;.*ABORT; ?',x)[0]+' return m; }\n'+'mstate fn_00ba0be8(char* tbase, size_t tsize) { mstate m = 0; size_t msize = pad_request(sizeof(struct malloc_state)); init_mparams(); if (tsize > msize + TOP_FOOT_SIZE && tsize < (size_t)-(msize + TOP_FOOT_SIZE + mparams.page_size)) m = ini(tbase, tsize); return m; }'; x=x.replace('m = (mstate)(chunk2mem','mstate m = (mstate)(chunk2mem',1)
    if ini==2: x='static mstate ini(char* tbase, size_t tsize) { size_t msize = pad_request(sizeof(struct malloc_state)); '+re.search(r'mchunkptr mn;.*?TOP_FOOT_SIZE\); check_top_chunk\(m, m->top\);',x)[0]+' return m; }\n'+'mstate fn_00ba0be8(char* tbase, size_t tsize) { mstate m = 0; size_t msize = pad_request(sizeof(struct malloc_state)); init_mparams(); if (tsize > msize + TOP_FOOT_SIZE && tsize < (size_t)-(msize + TOP_FOOT_SIZE + mparams.page_size)) { m = ini(tbase, tsize); if (sys_lwmutex_create(&m->mutex, g_011bf108_)) ABORT; } return m; }'; x=x.replace('m = (mstate)(chunk2mem','mstate m = (mstate)(chunk2mem',1)
    V.append(z.replace(o,x))
go('00ba0be8',V,900)
