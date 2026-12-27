exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/st1.py').read())
b=V[0]; h='size_t sum = 0; if (is_initialized(m)) {'; assert h in b
t='*r = sum; return 0; }'; c='if (trav(m, &total)) return 1;'
W=[('goto',b.replace(h,'size_t sum = 0; if (!is_initialized(m)) goto end; {').replace(t,'end: '+t)),
('do',b.replace(h,'size_t sum = 0; do { if (!is_initialized(m)) break; ').replace('} } '+t,'} } while (0); '+t)),
('int',b.replace(h,'size_t sum = 0; if ((int)m->top != 0) {')),
('while',b.replace(h,'size_t sum = 0; while (is_initialized(m)) {').replace('s = s->next; } } *r','s = s->next; } break; } *r')),
('retsum',b.replace(h,'size_t sum = 0; if (!is_initialized(m)) { *r = sum; return 0; } {')),
('neg',b.replace(h,'size_t sum = 0; if (!is_initialized(m)) { } else {')),
('init r',b.replace(h,'size_t sum = 0; *r = 0; if (is_initialized(m)) {')),
('r in',b.replace(h,'size_t sum = 0; *r = 0; if (is_initialized(m)) {').replace('s = s->next; } } *r = sum;','s = s->next; } *r = sum; }')),
('r in ret',b.replace(h,'size_t sum = 0; *r = 0; if (!is_initialized(m)) return 0; {').replace('s = s->next; } } *r = sum;','s = s->next; } *r = sum; }')),
('call',b.replace(h,'size_t sum = 0; if (is_initialized(m)) {').replace(c,'if (is_initialized(m)) { if (trav(m, &total)) return 1; } else total = 0;'))]
SRC=[];NM=[]
for n,x in W:
    assert x!=b,n
    for q in (0,40,60,80,130):
        i,j=cut(x,'00b9d528'); SRC.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); NM.append((n,q))
r=gos('00b9d528',SRC,300); m={}
for s,s2,k in r: m.setdefault(NM[k][0],(s,s2,NM[k][1]))
print(m)
