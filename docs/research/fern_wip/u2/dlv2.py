from dlv import *
os.system('python3 $S/dl_ffi/gen.py'); z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d384'); V=[]; N=[]
T='fn_00b9d070(m, 0, (void*)-1, 3, 0);'
calc='s = &m->seg; used = %s; while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) used -= chunksize(q); q = next_chunk(q); } s = s->next; } '
fin=['if (m == mparams.gm) return used < 16; return used < 512;','if (m == mparams.gm) { if (used < 16) return 1; } else if (used < 512) return 1; return 0;','return used < (m == mparams.gm ? 16 : 512);','if (used < 16 || (m != mparams.gm && used < 512)) return 1; return 0;','if (m == mparams.gm) { if (used >= 16) return 0; } else if (used >= 512) return 0; return 1;']
for e in ('m->footprint - (m->topsize + TOP_FOOT_SIZE)','m->footprint - m->topsize - TOP_FOOT_SIZE'):
 c=calc%e
 for k,b in enumerate(('size_t used; msegmentptr s; if (PREACTION(m)) return 1; if (!is_initialized(m)) { T return 1; } C T F','size_t used = 0; msegmentptr s; if (PREACTION(m)) return 1; if (is_initialized(m)) { C } T F','size_t used; msegmentptr s; if (PREACTION(m)) return 1; if (is_initialized(m)) { C T F } T return 1;','size_t used = 0; msegmentptr s; if (!PREACTION(m)) { if (is_initialized(m)) { C } T F } return 1;')):
  for j,f in enumerate(fin):
   V.append(z.replace(o,'int fn_00b9d384(mstate m) { '+b.replace('T',T).replace('C',c).replace('F',f).replace('S_IZE','SIZE')+' }')); N.append((k,j))
# T/C/F letters clash with macro names: use markers
V=[]; 
for e in ('m->footprint - (m->topsize + TOP_FOOT_SIZE)','m->footprint - m->topsize - TOP_FOOT_SIZE'):
 c=calc%e
 for k,b in enumerate(('size_t used; msegmentptr s; if (PREACTION(m)) return 1; if (!is_initialized(m)) { @T return 1; } @C @T @F','size_t used = 0; msegmentptr s; if (PREACTION(m)) return 1; if (is_initialized(m)) { @C } @T @F','size_t used; msegmentptr s; if (PREACTION(m)) return 1; if (is_initialized(m)) { @C @T @F } @T return 1;','size_t used = 0; msegmentptr s; if (!PREACTION(m)) { if (is_initialized(m)) { @C } @T @F } return 1;')):
  for j,f in enumerate(fin): V.append(z.replace(o,'int fn_00b9d384(mstate m) { '+b.replace('@T',T).replace('@C',c).replace('@F',f)+' }'))
r=go('00b9d384',V,1200); print([N[i] for _,i in r[:6]])
