import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/st1.py').read())
b=V[0]; h='size_t sum = 0; if (is_initialized(m)) {'; c='if (trav(m, &total)) return 1; A(total <= m->footprint);'
A1=b.replace(c,'total = 0; if (trav(m, &total)) return 1; A(total <= m->footprint);').replace(h,'size_t sum = *r; if (is_initialized(m)) {')
A2=A1.replace('A(m->footprint <= m->max_footprint);','A(m->max_footprint >= m->footprint);')
A3=b.replace(c,'total = 0; if (trav(m, &total)) return 1; A(total <= m->footprint);').replace(h,'if (is_initialized(m)) {').replace('*r = sum; return 0; }','return 0; }').replace('sum += m->topsize','*r += m->topsize').replace('sum += chunksize(q); if (cinuse(q)) { A(!','*r += chunksize(q); if (cinuse(q)) { A(!')
A4=b.replace(c,'total = 0; if (trav(m, &total)) return 1; { size_t f = m->footprint; A(total <= f); A(f <= m->max_footprint); }').replace(' A(m->footprint <= m->max_footprint); return 0; }',' return 0; }').replace(h,'size_t sum = *r; if (is_initialized(m)) {')
open(S+'/dl_ffi/dl_sA.c','w').write(A1)
D='bindex_t i; size_t total;'
G=A1.replace('total = 0; if (trav','if (trav')
E=[('d0',G.replace(D,'bindex_t i; size_t total = 0;')),('d0b',G.replace(D,'size_t total = 0; bindex_t i;')),
('before top',G.replace('if (m->top != 0) { if (fn','total = 0; if (m->top != 0) { if (fn')),('before dv',G.replace('if (m->dvsize != 0) { if (fn','total = 0; if (m->dvsize != 0) { if (fn')),
('u',A1.replace('A(total <= m->footprint);','A(!(m->footprint < total));').replace('A(m->footprint <= m->max_footprint);','A(!(m->max_footprint < m->footprint));')),
('or',A1.replace('A(total <= m->footprint); A(m->footprint <= m->max_footprint);','if (total > m->footprint || m->footprint > m->max_footprint) return 1;')),
('ret',A1.replace('A(m->footprint <= m->max_footprint); return 0; }','return m->footprint > m->max_footprint; }')),
('ret2',A1.replace('A(m->footprint <= m->max_footprint); return 0; }','if (m->footprint <= m->max_footprint) return 0; return 1; }')),
('part',A1.replace('sum += m->topsize + TOP_FOOT_SIZE;','sum = m->topsize + TOP_FOOT_SIZE;'))]
SRC=[];NM=[]
for n,x in E:
    assert x!=A1,n
    for q in range(0,140,10):
        i,j=cut(x,'00b9d528'); SRC.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); NM.append((n,q))
r=gos('00b9d528',SRC,300); m={}
for s,s2,k in r: m.setdefault(NM[k][0],[]).append((s,s2,NM[k][1]))
print({k:v[:2] for k,v in m.items()})
if r[0][0]==0: open(S+'/dl_ffi/dl_s0.c','w').write(SRC[r[0][2]])
