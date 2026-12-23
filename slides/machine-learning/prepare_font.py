"""Generate a local static Regular subset for XeLaTeX. Requires fonttools."""
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import os
root = Path(__file__).resolve().parent
src = Path(os.environ['WINDIR'])/'Fonts'/'NotoSerifSC-VF.ttf'
font = TTFont(src)
chars = ''.join(p.read_text('utf8') for p in root.glob('*.tex'))
ss = subset.Subsetter()
ss.populate(text=chars+'　0123456789')
ss.subset(font)
instantiateVariableFont(font, {'wght':400},inplace=True,updateFontNames=True)
font.save(root/'ch11-regular.ttf')
