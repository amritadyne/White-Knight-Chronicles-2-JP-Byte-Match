exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/st1.py').read())
b=V[0]
c='if (trav(m, &total)) return 1;'
body=re.search(r'static int trav\(mstate m, size_t\* r\) \{ size_t sum = 0; (.*?) \*r = sum; return 0; \}\n',b)
tb=body[1]
nb=b.replace(body[0],'')
W=[('inline',nb.replace(c,'total = 0; '+tb.replace('sum +=','total +='))),
('inline ms',nb.replace(c,'{ size_t sum = 0; '+tb+' total = sum; }')),
('for',b.replace('while (s != 0) { mchunkptr q = align_as_chunk(s->base); mchunkptr lastq','for (; s != 0; s = s->next) { mchunkptr q = align_as_chunk(s->base); mchunkptr lastq').replace('q = next_chunk(q); } s = s->next; } } *r','q = next_chunk(q); } } } *r')),
('do',b.replace('msegmentptr s = &m->seg; sum +=','msegmentptr s; sum +=').replace('while (s != 0) { mchunkptr q = align_as_chunk(s->base); mchunkptr lastq','for (s = &m->seg; s != 0; s = s->next) { mchunkptr q = align_as_chunk(s->base); mchunkptr lastq').replace('q = next_chunk(q); } s = s->next; } } *r','q = next_chunk(q); } } } *r')),
('state in F',b.replace('if (chk_state(m)) return 1;','if (chk_state(m) != 0) return 1;')),
('state inlined',re.sub(r'static int chk_state\(mstate m\) \{ (bindex_t i; size_t total;)(.*) return 0; \}\n','',b).replace('if (chk_state(m)) return 1;','{ '+re.search(r'static int chk_state\(mstate m\) \{ (.*) return 0; \}\n',b)[1]+' }')),
('expect',b.replace('size_t sum = 0; if (is_initialized(m)) {','size_t sum = 0; if (__builtin_expect(is_initialized(m), 1)) {'))]
SRC=[];NM=[]
for n,x in W:
    for q in (0,5,40,60,70,75,80,90,130):
        i,j=cut(x,'00b9d528'); SRC.append(x[:i]+''.join('extern int d%d;'%k for k in range(q))+'\n'+x[i:j]); NM.append((n,q))
r=gos('00b9d528',SRC,300); m={}
for s,s2,k in r: m.setdefault(NM[k][0],(s,s2,NM[k][1]))
print(m)
