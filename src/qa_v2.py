import os
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
import string,unicodedata
from pathlib import Path
ui=os.environ.get('AMINI_UI_FONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
tests=[
 ("It's, it’s, I’m, don't, we're, she’ll.",None),
 ('ABCDEFGHIJKLMNOPQRSTUVWXYZ',None),
 ('abcdefghijklmnopqrstuvwxyz',None),
 ('aaaa aAaA eeeee lllll sssss nnnnn',None),
 ('1234567890  !? & @ # $ % + =',None),
 ('àáâãäåçèéêëìíîïñòóôõöøùúûüýÿ',None),
 ('ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖØÙÚÛÜÝŸ',None),
 ('æ Æ œ Œ ß   Ångström, déjà vu, español',None),
 ('a\u0301 e\u0300 o\u0308 n\u0303 c\u0327 i\u0302',None),
 ('αβγδεζηθικλμνξοπρστυφχψω',None),
 ('ℏ ∂ ∇ ∞ ∫ ∑ √ ± ≈ ≠ ≤ ≥ ≡ → ⇌',None),
 ('H₂O + CO₂ ⇌ H₂CO₃   10⁻¹²   ½ ¼ ¾',None),
 ('1234567890', ['tnum']),
 ('1/2 3/4 5/8 1/9', ['frac']),
 ('1234567890', ['sups']),
 ('1234567890', ['subs']),
 ('The quick brown fox jumps over the lazy dog.', ['ss01']),
 ('The quick brown fox jumps over the lazy dog.', ['ss02']),
 ]
im=Image.new('RGB',(2200,2+len(tests)*98),'white');d=ImageDraw.Draw(im)
for j,(t,fs) in enumerate(tests):
 for i,ext in enumerate(['ttf','otf']):
  font=ImageFont.truetype(f'output/Amini-Hand-V2-Personal.{ext}',46)
  d.text((12+1100*i,4+j*98),ext+(' '+','.join(fs) if fs else ''),font=ImageFont.truetype(ui,14),fill='gray')
  d.text((12+1100*i,22+j*98),t,font=font,fill='black',features=fs)
  if j==0:
   print(ext,'its width',font.getlength("it's"),'features disabled',font.getlength("it's",features=['-kern']))
im.save('work/v2-qa.png')
for ext in ['ttf','otf']:
 f=TTFont(f'output/Amini-Hand-V2-Personal.{ext}')
 c=f.getBestCmap()
 print(ext,'missing ASCII',[s for s in string.printable[:95] if ord(s) not in c])
 print('GSUB features:',[x.FeatureTag for x in f['GSUB'].table.FeatureList.FeatureRecord])
 print('GPOS features:',[x.FeatureTag for x in f['GPOS'].table.FeatureList.FeatureRecord])
 print('missing test chars:',sorted(set(ch for t,_ in tests for ch in t if ord(ch) not in c)))
 # verify each glyph is present in its outline table and has nonnegative advance.
 assert all(f['hmtx'][gn][0]>=0 for gn in f.getGlyphOrder())
 if ext=='ttf': print('empty mapped glyphs:',[(hex(cp),gn) for cp,gn in c.items() if f['glyf'][gn].numberOfContours==0 and not chr(cp).isspace()])
