import os
from PIL import Image,ImageDraw,ImageFont,features
from fontTools.ttLib import TTFont
from pathlib import Path
ui=os.environ.get('AMINI_UI_FONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
def f(n,size):return ImageFont.truetype('output/Amini-Hand'+n+'-Personal.ttf',size)
test=["It's, it’s, that's, isn’t, don't, won’t, we've.","I'm Amir. It's a beautiful day!","Hello! My name's Amir. Let's go.","The quick brown fox jumps over the lazy dog.","I'm writing the letter with all the words in it.","The beauty of life lies in the little things we often forget."]
im=Image.new('RGB',(2400,1500),'white');d=ImageDraw.Draw(im)
for i,s in enumerate(test):
 y=35+i*235
 d.text((20,y),"V1",font=ImageFont.truetype(ui,23),fill="#666")
 d.text((80,y),s,font=f('',78),fill='#22243b')
 d.text((20,y+105),"V2",font=ImageFont.truetype(ui,23),fill="#666")
 d.text((80,y+105),s,font=f('-V2',78),fill='#22243b')
 d.line((20,y+220,2380,y+220),fill='#ddd',width=1)
im.save('work/v2-comparison.png')
for n in ['','-V2']:
 ft=f(n,100)
 for s in ["it's","it’s","I'm","don't","the","theoretical","Hello","Alas!","letter"]:
  print(n or 'v1',s,round(ft.getlength(s),2),round(ft.getlength(s,features=['-kern']),2))
