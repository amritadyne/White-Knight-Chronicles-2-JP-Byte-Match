# lh.py: the string header for the C++ library's own code (0xb90000-0xbc8000)
def H(grow='growi',ai=True):
  return '#define GS_LIB\n'+('#define GS_AI inline __attribute__((always_inline))\n' if ai else '')+('#define GS_GROW %s\n'%grow if grow!='growi' else '')+'#include "wkc2_gstring.h"\n'
