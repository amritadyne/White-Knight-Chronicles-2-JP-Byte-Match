import n8; from n8 import *
o=[(l,s) for l,s in F['00b27f08'] if l[3]=='a' and l[2]!='2']; F.clear()
for l,s in o:
    s=s.replace('{ gv_a.b -= n; gv_a.c--; fn_00b2e380(p, n); }','{ if (p) { gv_a.b -= n; gv_a.c--; fn_00b2e380(p, n); } }').replace('{ gv_a.c--; gv_a.b -= n; fn_00b2e380(p, n); }','{ if (p) { gv_a.c--; gv_a.b -= n; fn_00b2e380(p, n); } }')
    s=s.replace('~El() { if (p) fr(p, n); }','~El() { fr(p, n); }').replace('if (p) { fr(p, n); p = 0; }','fr(p, n); p = 0;')
    s=s.replace('if (c == 0) __asm__ volatile ("tw 31,1,1");','if (c == 0) { __asm__ volatile ("tw 31,1,1"); return; }')
    F.setdefault('00b27f08',[]).append((l,s))
    F['00b27f08'].append((l+'c',s.replace('struct El {','struct Zz;\nstruct El {').replace('if (k.i <= 127)','if (k.i < 128)').replace('if (i <= 127)','if (i < 128)')))
    F['00b27f08'].append((l+'k',s.replace('if (k == 0xffff) return;','if (k == (u16)-1) return;').replace('u16 i = k->i;','int i = k->i;')))
    F['00b27f08'].append((l+'z',s.replace('void rs() { st = 0; g = 0; id = -1; fr(p, n);','void rs() { void* q = p; u32 m = n; st = 0; g = 0; id = -1; fr(q, m);')))
if __name__=='__main__': main()
