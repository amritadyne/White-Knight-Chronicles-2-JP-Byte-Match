import u2; from u2 import *
c=dict(F['00b19ab0'])['e']; b=dict(F['00b16784'])['J2']; F.clear()
m=re.search(r'while \(r->nx\(0\)\) \{ switch \(r->kd\(\)\) \{ case 14: (\{.*?break; \}) \} \}',b); w=m.group(0); B=m.group(1)
V={'0':w,'a':'for (;;) { if (!r->nx(0)) break; if (r->kd() == 14) %s }'%B.replace(' break;',''),
'b':'while (true) { if (r->nx(0) == false) break; switch (r->kd()) { case 14: %s } }'%B,
'c':'ag: if (r->nx(0)) { if (r->kd() == 14) %s goto ag; }'%B.replace(' break;',''),
'd':'while (r->nx(0)) { if (r->kd() != 14) continue; %s }'%B.replace(' break;',''),
'e':'for (bool g = r->nx(0); g; g = r->nx(0)) { switch (r->kd()) { case 14: %s } }'%B,
'f':'do { while (r->nx(0)) { if (r->kd() == 14) %s } } while (0);'%B.replace(' break;',''),
'g':'while (r->nx(0)) { if (r->kd() == 14) %s }'%B.replace(' break;',''),
'h':'bool g; while ((g = r->nx(0)) != false) { if (r->kd() == 14) %s }'%B.replace(' break;','')}
for k,v in V.items(): ad2(k,b.replace(w,v))
ad2('i',b.replace('static inline','static inline').replace(w,'rdl(t, r, q);').replace('void f(T* t','static inline void rdl(T* t, Rd* r, Q* q) { %s }\nvoid f(T* t'%w))
if __name__=='__main__': main()
