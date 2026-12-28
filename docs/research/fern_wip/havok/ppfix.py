def fix(b):
  b=b if 'wkc2.h' in b else '#include "wkc2.h"\n'+b
  if 'ppu_intrinsics' not in b: b=b.replace('#include "wkc2.h"','#include <altivec.h>\n#include <ppu_intrinsics.h>\n#include "wkc2.h"',1)
  return b
