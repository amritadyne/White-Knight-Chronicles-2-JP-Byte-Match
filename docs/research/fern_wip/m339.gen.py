import os,re
S=os.environ['S']; b=open(S+'/m338.body').read()
i=b.index("F('00cde030'"); j=b.index('\n',i); b=b[:i]+b[j+1:]
b=b.replace("void* Tm::a1(int n, Cl cl) { return ac(n, cl); }","void* Tm::a1(int n, Cl cl) { if (n <= 8192) { @{ac} } return m_4->al(n, cl); }").replace("@{fi}void* ac(int n, Cl cl) { if (n <= 8192) { @{ac} } return m_4->al(n, cl); }","@{ax}")
b=b.replace("TO=dict(","TO=dict(ax=['@{fi}void* ac(int n, Cl cl) { if (n <= 8192) { @{ac} } return m_4->al(n, cl); }','@{fi}void* ac(int n, Cl cl) { if (n > 8192) return m_4->al(n, cl); @{ac} }','@{fi}void* ac(int n, Cl cl) { if (n <= 8192) return as(n, cl); return m_4->al(n, cl); } @{fi}void* as(int n, Cl cl) { @{ac} }'],")
ac=re.search(r"ac=\[(.*?)\]\)",b[b.index("TO=dict("):]).group(1)
b=b.replace("fi=['','inline '],","fi=['inline '],")
# in-place variants for c8fc00
b=b.replace("bo=['const int s = al + n; char* p","bo=['const int s = al + n; const int t = s + 16; char* p; if (t <= 8192) { const int r = rw(t); Fl& l = m_40[r]; p = (char*)l.m_0; if (p) { l.m_4--; l.m_0 = ((Fe*)p)->m_n; } else p = (char*)re(r, cl); } else p = (char*)m_4->al(t, cl); char* q = (char*)((u32)(p + al + 15) & -al); Hd* h = (Hd*)q - 1; @{hs} return q;','const int s = al + n; char* p = (char*)a1(s + 16, cl); char* q = (char*)((u32)(p + al + 15) & -al); Hd* h = (Hd*)q - 1; @{hs} return q;','const int s = al + n; char* p")
b=b.replace("}; '\nTO=dict(","}; inline void* Tm::a1(int n, Cl cl) { @{a1b} } '\nTO=dict(") 
i=b.index("F('00c8f588'"); 
b=b.replace("; inline void* Tm::a1(int n, Cl cl) { @{a1b} } '","; '")
b=b.replace("TMC+'struct Hd { u32 m_0; int m_4, m_8, m_12; }; void* Tm::aa","TMC+'inline void* Tm::a1(int n, Cl cl) { if (n <= 8192) { @{ac} } return m_4->al(n, cl); } struct Hd { u32 m_0; int m_4, m_8, m_12; }; void* Tm::aa")
# fe78
i=b.index("F('00c8fe78'"); l=b[i:]; b=b[:i]
import itertools
st=['h->m_0 = 0x2345656;','h->m_4 = n;','h->m_8 = cl;']
bo=['Hd* h = (Hd*)ac(n + 16, cl); '+' '.join(p)+' return h + 1;' for p in itertools.permutations(st)]
bo+=['char* q = (char*)ac(n + 16, cl); Hd* h = (Hd*)q; '+' '.join(p)+' return q + 16;' for p in itertools.permutations(st)]
bo+=['Hd* h; if (n + 16 > 8192) h = (Hd*)m_4->al(n + 16, cl); else h = (Hd*)as(n + 16, cl); '+' '.join(p)+' return h + 1;' for p in itertools.permutations(st)]
k=l.index(',bo='); l=l[:k]+',bo='+repr(bo)+',**TO)\n'
l=l.replace("TMC.replace(","TMC.replace('@{ax}','@{fi}void* ac(int n, Cl cl) { @{ay} } @{fi}void* as(int n, Cl cl) { @{ac} }').replace(").replace("**TO)","ay=['if (n <= 8192) return as(n, cl); return m_4->al(n, cl);','if (n > 8192) return m_4->al(n, cl); return as(n, cl);'],**TO)")
b+=l
# reader
b=b.replace("char m_40[16]; u32 y[2];","char m_40[16]; u32 y[2]; const char* ve() const { @{vb} }").replace("@{ve} sv(v);","@{sv}")
i=b.index(",ve=["); j=b.index("][1:]",i); b=b[:i]+",sv=['sv(m_28->ve());','sv(q->ve());','sv(((Hd*)b)->ve());'],vb=['if (m_40[0] != (char)-1) return m_40; if (m_12 == 1) return \"Havok-3.0.0\"; if (m_12 == 2) return \"Havok-3.1.0\"; return 0;','if (m_40[0] == (char)-1) { if (m_12 == 1) return \"Havok-3.0.0\"; if (m_12 == 2) return \"Havok-3.1.0\"; return 0; } return m_40;','if (m_40[0] == (char)-1) { switch (m_12) { case 1: return \"Havok-3.0.0\"; case 2: return \"Havok-3.1.0\"; default: return 0; } } return m_40;']"+b[j+5:]
b=b.replace("m_40[0] = 0; }'],","m_40[0] = 0; }','Hd() { fn_00c86b30(this, -1, 64); m_0 = 0x57E0E057; m_4 = 0x10C0C010; m_40[0] = false; }'],")
# control
i=b.index("F('00f9a4e0'"); j=b.index("\nF('00c8fe78'",i) if "\nF('00c8fe78'" in b[i:] else len(b); 
k=b.index("CA='"); 
b=b[:k]+b[k:].replace("{ @{rs} re(q, 1); }","{ @{rs} }")
i=b.index("F('00f9a4e0'"); j=b.index("\n",i); l=b[i:j]
l=re.sub(r"rs=\[.*?\],ss","rs=['const int m = 2 * cp(); re(m < k ? k : m, 1);','const int m = 2 * cp(); if (m >= k) { re(m, 1); } else { re(k, 1); }','const int m = 2 * cp(); re(k > m ? k : m, 1);','int q = 2 * cp(); if (q < k) q = k; re(q, 1);','if (2 * cp() < k) re(k, 1); else re(2 * cp(), 1);','re(mx(2 * cp(), k), 1);','re(mx(k, 2 * cp()), 1);'],ss",l)
l=re.sub(r"'?in'?: ?\[.*?\]|\*\*\{'in':\[.*?\]\}","mx=['static inline int mx(int a, int b) { return a > b ? a : b; }','static inline int mx(int a, int b) { return a < b ? b : a; }']",l)
l=l.replace(": @{in} {",": m_40(b) { m_12 = 1.0f; m_8 = 0; m_56 = 1.0f; ").replace("CA+'","'@{mx} '+CA+'")
b=b[:i]+l+b[j:]
open(S+'/m339.body','w').write(b)
