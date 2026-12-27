import os,re
s=open(os.environ['S']+'/u2/qx7.py').read()
s=s.replace("(u8)d->m_22 * 16)","d->m_22 * 16)").replace("(d->m_22 & 255) * 16)","(d->m_22 << 4))").replace("At* a = (At*)((char*)(d + 1)","char* a0 = (char*)d + 32; At* a = (At*)(a0")
s=s.replace("for (u32 j = 0; j < n; j++) { switch (a[j].k)","for (u32 j = 0; j < n; j++, a++) { switch (a->k)").replace("u32 j = 0; j < n; j++) { u16 k = a[j].k","u32 j = 0; j < n; j++, a++) { u16 k = a->k")
s=s.replace("M2='","M2='u32 m = 0; for (u32 j = 0; j < n; j++, a++) { u16 k = a->k; u16 q = k - 13; if (q <= 10) m |= 1 << (k - 13); } '\nM5='",1)
s=s.replace("'Sg* s = (Sg*)el(t, l->m_8); for (u32 i = 0; i < l->m_4; i++, s++) { '","'u32 c = l->m_4; u32 o8 = l->m_8; Sg* s = (Sg*)el(t, o8); for (u32 i = 0; i != c; i++, s++) { ','u32 c = l->m_4; if (c) { Sg* s = (Sg*)((char*)t + l->m_8 + t->m_16); u32 i = 0; do { '")
s=s.replace("O.append((h,'u32 r = 0; '+lp+ms+dc+an+M+'r |= m; } return r;'))","O.append((h,'u32 r = 0; '+lp+ms+dc+an+M+('r |= m; } return r;' if 'do {' not in lp else 'r |= m; i++; if (i == c) break; s++; } while (1); } return r;')))")
s=s.replace('for M in (M2,M3,M4)','for M in (M2,M3)')
exec(s)
