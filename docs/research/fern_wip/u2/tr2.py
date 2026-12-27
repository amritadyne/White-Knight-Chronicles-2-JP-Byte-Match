from pad import *
z=open(S+'/dl_ffi/dl_m2.c').read(); i,j=cut(z,'00b9d070'); H0=z[:i]
H0=H0.replace('u64 pos;','udi pos;').replace('typedef unsigned int u32; ','typedef unsigned int u32; typedef unsigned int udi __attribute__((mode(DI))); ',1); assert 'udi pos' in H0
FP='fp = (u64*)(u32)*(u64*)sp; '
W=[FP+'if (fp != 0) { u64 lim = H->size; do { if (mparams.pos + 8 > lim) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0); }',
FP+'if (fp != 0) { u64 lim = H->size, q = mparams.pos; do { if (q + 8 > lim) break; q += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0); mparams.pos = q; }',
FP+'if (fp != 0) { u64 lim = H->size; while (mparams.pos + 8 <= lim) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; if (fp == 0) break; } }',
FP+'for (; fp != 0; fp = (u64*)(u32)fp[0]) { if (mparams.pos + 8 > H->size) break; *p++ = (u32)fp[2]; mparams.pos += 4; }',
FP+'if (fp != 0) { struct trace_head* h = H; do { if (mparams.pos + 8 > h->size) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0); }']
UU='if (sys_lwmutex_unlock(&m->mutex)) ABORT;'
E=['if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled == 0) goto out; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } out: '+UU,
'if (H == 0 || g_0157f5cc_ == 0 || H->enabled == 0) goto out; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY out: '+UU,
'if (!on()) goto out; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY out: '+UU,
'if (on()) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } out: '+UU]
ON=['static int on(void) { return H != 0 && g_0157f5cc_ != 0 && H->enabled != 0; }\n','static int on(void) { if (H != 0 && g_0157f5cc_ != 0) return H->enabled != 0; return 0; }\n','static int on(void) { if (H == 0 || g_0157f5cc_ == 0) return 0; if (H->enabled == 0) return 0; return 1; }\n','static u64 on(void) { if (H == 0) return 0; if (g_0157f5cc_ == 0) return 0; return H->enabled; }\n']
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
IU='if (is_initialized(m)) { msegmentptr s = &m->seg; used = m->footprint; foot = used - (m->topsize + TOP_FOOT_SIZE); LOOP }'.replace('LOOP',LOOP)
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = old; *p++ = bytes; *p++ = mem; *p++ = used; *p++ = foot; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'.replace('IU',IU)
SRC=[];NM=[]
for wi,w in enumerate(W):
  for ei,e in enumerate(E[:2]):
    for oi,o in enumerate(ON if 'on()' in e else ON[:1]):
      if wi and ei and oi: continue
      x=(o if 'on()' in e else '')+'void fn_00b9d070(mstate a, size_t bytes, size_t mem, int op, size_t old) { mstate m = a; u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '+e.replace('BODY',B.replace('WALK',w))+' }\n'
      SRC.append(H0+re.sub(r'\bH\b','g_0157f5c8_',x)); NM.append((wi,ei,oi))
r=gos('00b9d070',SRC,400); print([(s,s2)+NM[k] for s,s2,k in r][:14])
