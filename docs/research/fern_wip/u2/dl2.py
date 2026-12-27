from dl1 import *
import dl1
F.clear()
t='int f(mstate m, mchunkptr p) { msegmentptr sp = fn_00b9c634(m, (char*)p); %s A((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD)); A(ok_address(m, p)); A(sz == m->topsize); A(sz > 0); A(sz == ((sp->base + sp->size) - (char*)p) - TOP_FOOT_SIZE); A(pinuse(p)); A(!next_pinuse(p)); return 0; }'
add('00b9c6bc','._Z1fP12malloc_stateP12malloc_chunk',[t%x for x in ('if (sp == 0) return 1; size_t sz = chunksize(p);','size_t sz; A(sp != 0); sz = chunksize(p);')]+[(t%'A(sp != 0);').replace('A(sz == m->topsize)','size_t sz = chunksize(p); A(sz == m->topsize)')])
fr2=fr.replace(' size_t sz =',' %s size_t sz =').replace('sz); %s','sz);')
add('00b9c854','._Z1fP12malloc_stateP12malloc_chunk',[fr2%'if (fn_00b9c668(m, p)) return 1;']+[(fr2%'if (fn_00b9c668(m, p)) return 1;').replace('A(!cinuse(p)); A(!next_pinuse(p));','A(!cinuse(p)); A(!pinuse(next));')])
al=['((sbinptr)((char*)(m)->smallbins + ((i)<<3)))','((sbinptr)((char*)&((m)->smallbins[(i)<<1])))','((sbinptr)&((m)->smallbins[(i)*2]))','((sbinptr)((char*)&(m)->smallbins[0] + ((i)<<3)))','((sbinptr)((mchunkptr(*)[2])(m)->smallbins + (i)))']
mk=['((M)->treemap & idx2bit(i))','((M)->treemap >> (i) & 1)','(((M)->treemap & idx2bit(i)) != 0)']
sm=['((M)->smallmap & idx2bit(i))']
B=[]
for x in al:
  for y in mk:
    for z in (bf,bf.replace('do { if (p == x) return 1; } while ((p = p->fd) != b);','if (p == x) return 1; for (p = b->fd; p != b; p = p->fd) if (p == x) return 1;')):
      B.append('#undef smallbin_at\n#define smallbin_at(m, i) %s\n#undef treemap_is_marked\n#define treemap_is_marked(M, i) %s\n'%(x,y)+z)
add('00b9cd24','._Z1fP12malloc_stateP12malloc_chunk',B)
if __name__=='__main__':
  for a,V in F.items(): go2(a,V,['-O2'],'u2',1500)
