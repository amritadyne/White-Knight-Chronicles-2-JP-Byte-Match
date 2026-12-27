exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
SC=['static inline int sys(u64 n, u64 a, u64 b) { register u64 r11 __asm__("11") = n; register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }\n']
h='struct En { char* m_0; int z; int m_8; int m_12; }; struct Qu { En* m_0; int m_4; u32 m_8; u32 m_12; int z[2]; int m_24; int y; int m_32; int m_36; };\n'
for lk in ('sys(102, q->m_8, 0);',):
 for lp in ('for (;;) { for (q->m_32 = 0; q->m_32 < q->m_4; q->m_32++) { En* e = &q->m_0[q->m_32]; if (e->m_12 > 0) return e->m_0 + e->m_8 * q->m_24; } sys(107, q->m_12, 0); if (q->m_36) return 0; }',
  'do { for (q->m_32 = 0; q->m_32 < q->m_4; ++q->m_32) if (q->m_0[q->m_32].m_12 > 0) return q->m_0[q->m_32].m_0 + q->m_0[q->m_32].m_8 * q->m_24; sys(107, q->m_12, 0); } while (!q->m_36); return 0;',
  'while (!q->m_36) { for (q->m_32 = 0; q->m_32 < q->m_4; q->m_32++) { En* e = &q->m_0[q->m_32]; if (e->m_12 > 0) return e->m_0 + e->m_8 * q->m_24; } sys(107, q->m_12, 0); } return 0;'):
  O.append((h+SC[0],'if (!q) return 0; %s %s%s'%(lk,'if (q->m_36) return 0; ' if not lp.startswith('while') else '',lp)))
A('00aaecdc','Qu* q','P2Qu',O,'char*',900)
