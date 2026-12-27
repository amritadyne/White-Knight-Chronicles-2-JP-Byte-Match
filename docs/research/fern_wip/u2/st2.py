exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/st1.py').read())
b=V[0]
W=[('base',b),('noinit',b.replace('static int trav(mstate m, size_t* r) { size_t sum = 0; if (is_initialized(m)) {','static int trav(mstate m, size_t* r) { size_t sum = 0; if (m->top != 0) {')),
('total0',b.replace('bindex_t i; size_t total;','bindex_t i; size_t total = 0;')),
('ret',b.replace('*r = sum; return 0; }','*r = sum; return 0; }').replace('size_t sum = 0; if (is_initialized(m)) {','size_t sum = 0; if (!is_initialized(m)) { *r = 0; return 0; } {')),
('direct',b.replace('size_t sum = 0; if (is_initialized(m)) {','*r = 0; if (is_initialized(m)) {').replace('sum += m->topsize','*r += m->topsize').replace('sum += chunksize(q); if','*r += chunksize(q); if').replace('*r = sum; return 0;','return 0;')),
('outer',b.replace('if (trav(m, &total)) return 1;','total = 0; if (is_initialized(m)) if (trav(m, &total)) return 1;')),
('top nested',b.replace('A(fn_00b9cd24(m, m->top) == 0); } if (trav(m, &total)) return 1;','A(fn_00b9cd24(m, m->top) == 0); } if (trav(m, &total) != 0) return 1;'))]
SRC=[];NM=[]
for n,x in W:
    for q in range(0,12):
        i,j=cut(x,'00b9d528'); SRC.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); NM.append((n,q))
r=gos('00b9d528',SRC,300); print([(s,s2,NM[k]) for s,s2,k in r][:12])
