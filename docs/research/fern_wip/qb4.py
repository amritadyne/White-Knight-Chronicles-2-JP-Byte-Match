exec(open('/tmp/claude-0/s/551377546439/scratchpad/qb3.py').read().split('print(len(L))')[0])
B=[L[i] for i in (160,164,168,172,176,297,60)]; F.clear(); L=[]
for b in B:
  m=re.search(r'if \(pri != old \|\| (\S+) < d \|\| hd == (\S+)\)',b); x,y=m[1],m[2]
  for c in ('%s < d'%x,'d > %s'%x,'!(d <= %s)'%x,'!(%s >= d)'%x,'d - %s > 0'%x,'%s - d < 0'%x):
    for p in ('pri != old','old != pri'):
      for h_ in ('hd == '+y,y+' == hd','&t->q == '+y):
        for dd in ('s64 d = tm - (*pp)->dl;','const s64 d = tm - (*pp)->dl;','s64 q = (*pp)->dl; s64 d = tm - q;','s64 d = tm; d -= (*pp)->dl;'):
          L.append(b.replace(m[0],'if (%s || %s || %s)'%(p,c,h_)).replace('s64 d = tm - (*pp)->dl;',dd))
print(len(L)); add(a,L); run(1100)
