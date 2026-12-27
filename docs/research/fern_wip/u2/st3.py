exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/st1.py').read())
b=V[0]
c='if (trav(m, &total)) return 1; A(total <= m->footprint); A(m->footprint <= m->max_footprint);'; assert c in b
W=[('base',b),('sum in',b.replace('size_t sum = 0; if (is_initialized(m)) {','size_t sum; if (!is_initialized(m)) { *r = 0; return 0; } sum = 0; {')),
('one A',b.replace(c,'if (trav(m, &total) || total > m->footprint) return 1; A(m->footprint <= m->max_footprint);')),
('in trav',b.replace(c,'if (trav(m)) return 1; A(m->footprint <= m->max_footprint);').replace('trav(mstate m, size_t* r)','trav(mstate m)').replace('*r = sum; return 0; }','A(sum <= m->footprint); return 0; }')),
('in trav2',b.replace(c,'if (trav(m)) return 1; A(m->footprint <= m->max_footprint);').replace('trav(mstate m, size_t* r)','trav(mstate m)').replace('*r = sum; return 0; }','if (sum > m->footprint) return 1; return 0; }')),
('nested',b.replace(c,'if (trav(m)) return 1; A(m->footprint <= m->max_footprint);').replace('trav(mstate m, size_t* r)','trav(mstate m)').replace('} } *r = sum; return 0; }','} A(sum <= m->footprint); } return 0; }').replace('} } } *r = sum','XX')),
('direct',b.replace('*r = sum; return 0; }','A(sum <= m->footprint); A(m->footprint <= m->max_footprint); return 0; }').replace(c,'return trav(m, &total);')),
('used',b.replace('A(m->topsize > 0);','A(m->topsize != 0);'))]
SRC=[];NM=[]
for n,x in W:
    for q in (0,1,5,17,40,80,130):
        i,j=cut(x,'00b9d528'); SRC.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); NM.append((n,q))
r=gos('00b9d528',SRC,300); m={}
for s,s2,k in r: m.setdefault(NM[k][0],(s,s2,NM[k][1]))
print(m)
