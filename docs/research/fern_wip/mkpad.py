"PADn: always_inline dead code of about n statements, written compactly"
def pad(blocks,rest):
  s='#define P1_ x = x * 3 + (x >> 1);\n#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_\n#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_\n'
  return s
def stm(n): return ' '.join(['P64_']*(n//64)+['P8_']*(n%64//8)+['P1_']*(n%8))
