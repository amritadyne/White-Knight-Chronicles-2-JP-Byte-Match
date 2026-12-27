from pad import *
z=open(S+'/dl_ffi/dl_m3.c').read(); i,j=cut(z,'00b9d070'); H0=z[:i].replace('extern u32 g_0157f5cc_','extern char* g_0157f5cc_')
H0=H0.replace('typedef unsigned int u32; ','typedef unsigned int u32; typedef unsigned int udi __attribute__((mode(DI))); ',1)
FP='fp = (u64*)(u32)*(u64*)sp; '
W=[FP+'while (fp != 0 && mparams.pos + 8 <= H->size) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
FP+'while (fp != 0 && mparams.pos + 8 <= H->size) { *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; mparams.pos += 4; }',
FP+'while (fp != 0) { if (mparams.pos + 8 > H->size) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
FP+'while (fp != 0) { mparams.pos += 4; if (mparams.pos + 4 > H->size) { mparams.pos -= 4; break; } *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }']
UU='if (sys_lwmutex_unlock(&m->mutex)) ABORT;'

X='if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY '
X2='if (mparams.pos + 32 >= H->size && H->wrap == 0) goto out; if (mparams.pos + 32 >= H->size) mparams.pos = 0; BODY '
X3='if (mparams.pos + 32 < H->size || H->wrap != 0) { if (mparams.pos + 32 >= H->size) mparams.pos = 0; BODY } '
X4='if (mparams.pos + 32 >= H->size) { if (H->wrap) mparams.pos = 0; else goto out; } BODY '
E=['if (H != 0 && g_0157f5cc_ != 0 && H->enabled != 0) { '+X+'} out: '+UU,
'if (H != 0) if (g_0157f5cc_ != 0) if (H->enabled != 0) { '+X+'} out: '+UU,
'if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled != 0) { '+X4+'} } out: '+UU,
'if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled == 0) { out: '+UU+' return; } '+X+' goto out; } goto out;',
'if (H == 0 || g_0157f5cc_ == 0) goto out; if (H->enabled == 0) { out: '+UU+' return; } '+X+' goto out;',
'if (H != 0 && g_0157f5cc_ != 0 && H->enabled > 0) { '+X+'} out: '+UU,
'if (H != 0 && g_0157f5cc_ != 0 && (int)H->enabled) { '+X+'} out: '+UU,
'rec(m, bytes, mem, op, old); '+UU,
'int en = 0; if (H != 0 && g_0157f5cc_ != 0) en = H->enabled != 0; if (en) { '+X+'} out: '+UU,
'if (H != 0 && g_0157f5cc_ != 0) { struct trace_head* h = H; if (h->enabled != 0) { '+X+'} } out: '+UU,
'do { if (H == 0 || g_0157f5cc_ == 0) break; if (H->enabled == 0) break; '+X.replace('goto out','break')+'} while (0); '+UU]
ON=['static int on(void) { return H != 0 && g_0157f5cc_ != 0 && H->enabled != 0; }\n','static int on(void) { if (H != 0 && g_0157f5cc_ != 0) return H->enabled != 0; return 0; }\n','static int on(void) { if (H == 0 || g_0157f5cc_ == 0) return 0; if (H->enabled == 0) return 0; return 1; }\n','static u64 on(void) { if (H == 0) return 0; if (g_0157f5cc_ == 0) return 0; return H->enabled; }\n']
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
IU='if (is_initialized(m)) { msegmentptr s = &m->seg; used = m->footprint; foot = used - (m->topsize + TOP_FOOT_SIZE); LOOP }'.replace('LOOP',LOOP)
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = old; *p++ = bytes; *p++ = mem; *p++ = used; *p++ = foot; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'.replace('IU',IU)
SRC=[];NM=[]
REC=['static void rec(mstate m, size_t bytes, size_t mem, int op, size_t old) { u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '+c+' }\n' for c in ('if (H == 0 || g_0157f5cc_ == 0) return; if (H->enabled == 0) return; '+X.replace('goto out','return'),'if (H != 0 && g_0157f5cc_ != 0 && H->enabled != 0) { '+X.replace('goto out','return')+'}','if (H == 0) return; if (g_0157f5cc_ == 0) return; if (!H->enabled) return; '+X.replace('goto out','return'))]
for ei,e in enumerate(E):
    for ri,rr in enumerate(REC if 'rec(' in e else ['']):
      x=rr+'void fn_00b9d070(mstate a, size_t bytes, size_t mem, int op, size_t old) { mstate m = a; '+('' if rr else 'u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; ')+e+' }\n'
      x=x.replace('BODY',B.replace('WALK',W[2]))
      SRC.append(H0+re.sub(r'\bH\b','g_0157f5c8_',x)); NM.append((ei,ri))
r=gos('00b9d070',SRC,300); print([(s,s2)+NM[k] for s,s2,k in r][:14])
