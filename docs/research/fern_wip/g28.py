exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['float']=4
s='struct Rec { int x, y, z; };\n'
T='int x = IV(a++); int y = IV(a++); int z = IV(a); '; sz='r->x = x; r->y = y; r->z = z;'
b='Rec* r = (Rec*)(M->cur * 12 + (u32)M->recs);'
g='if (!M->ok) return 0; if (!M->recs) return 0; if (!M->n) return 0; '
for g in (g,'if (M->ok) if (M->recs) if (M->n) goto go; return 0; go: ;','if (!M->ok or !M->recs or !M->n) return 0; '):
 go1(0x49912c,s+L('M_','0 {{int||void*||u32||bool||u8}} ok','56 {{Rec*||int||u32}} recs','60 {{int||void*||u32}} n','64 {{int||u32}} cur'),V1,g+b+T+sz+' M->cur++; return 1;')
