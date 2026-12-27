t=open(__import__('os').environ['S']+'/u2/z14.py').read()
t=t.replace("for x in ('v = c0(v);',","for x in ('v = v > -1 ? (v > 3 ? 3 : v) : 0;','v = v <= -1 ? 0 : (v > 3 ? 3 : v);','{ int q = 0; if (v > -1) q = v > 3 ? 3 : v; v = q; }','if (v > -1) v = v > 3 ? 3 : v; else v = 0;','if (v <= -1) v = 0; else v = v > 3 ? 3 : v;',")
exec(t)
