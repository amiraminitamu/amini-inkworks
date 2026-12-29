import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
import contourpy
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont
from fontTools.agl import UV2AGL

root=Path('sources')
Path('work').mkdir(exist_ok=True)
Path('output').mkdir(exist_ok=True)
spec={}
def add(src, ch, box, h, bot=0, name=None, ref=1000):
    spec[name or ch]=(src,box,h,bot,ref)
def row(src,chars,boxes,heights,bots=None,ref=1000):
    for i,(ch,b) in enumerate(zip(chars,boxes)):
        add(src,ch,b,heights[i] if isinstance(heights,list) else heights, (bots[i] if bots else 0),ref=ref)
row('Upper','ABCDEFGHIJ',[(73,171,134,280),(139,188,207,274),(209,199,268,275),(289,199,351,288),(372,198,443,286),(476,190,551,291),(582,202,648,301),(677,192,735,296),(746,205,806,279),(815,210,878,316)],[750,700,640,665,650,720,710,710,590,730])
row('Upper','KLMNOPQRS',[(81,300,139,398),(163,312,238,391),(250,300,346,396),(370,304,440,395),(443,327,505,398),(530,318,585,416),(597,312,671,416),(686,318,752,416),(777,326,850,415)],[720,625,700,710,590,730,790,720,650])
row('Upper','TUVWXYZ',[(70,426,153,514),(176,431,246,522),(280,426,351,520),(384,445,491,524),(523,450,583,529),(606,446,669,548),(671,450,744,530)],[700,675,690,630,615,825,625],[0,0,0,0,0,-105,0])
row('Upper','abcdefghij',[(68,579,143,648),(153,565,205,650),(229,591,285,657),(295,547,359,663),(385,592,438,663),(550,565,616,685),(608,611,684,730),(694,579,746,698),(778,599,820,699),(823,601,885,751)],[450,650,435,710,440,850,810,680,675,930],[0,0,0,0,0,-120,-325,0,0,-315])
row('Upper','klmnopqrst',[(146,701,195,792),(225,673,290,799),(322,735,384,798),(421,725,470,800),(495,750,543,802),(574,750,627,827),(651,748,706,846),(735,765,773,826),(775,770,822,831),(827,756,889,842)],[680,775,450,455,435,700,785,430,440,610],[0,0,0,0,0,-240,-280,0,0,0])
row('Upper','uvwxyz',[(88,826,156,892),(205,842,250,912),(289,855,363,913),(375,867,417,913),(431,865,478,953),(493,860,547,931)],[450,455,435,405,755,475],[0,0,0,0,-320,0])
# Punctuation coordinates from displayed 1121px width.
row('Punc','1234567890',[(12,26,45,130),(74,43,147,133),(182,49,260,139),(297,60,378,153),(405,70,487,150),(511,62,574,163),(610,55,705,149),(735,67,801,156),(815,78,886,168),(933,66,1008,148)],[710,650,665,690,620,690,690,680,695,650],ref=1121)
row('Punc',".,:;!?'\"–",[(30,269,66,306),(103,299,146,355),(192,270,221,346),(256,286,293,383),(339,280,370,393),(381,286,435,397),(456,290,484,340),(514,301,554,355),(618,390,698,418)],[100,220,475,525,720,730,250,260,60],[0,-100,0,-95,0,0,450,450,260],ref=1121)
add('Punc','-',(548,386,598,413),60,260,ref=1121)
add('Punc','—',(712,388,806,420),55,260,ref=1121)
row('Punc','()[]{}\\/&@#*',[(3,429,58,535),(94,444,126,539),(159,454,232,540),(249,461,305,558),(335,440,397,598),(395,451,447,611),(515,500,578,581),(473,490,515,578),(615,478,690,572),(705,480,786,582),(828,485,907,582),(939,501,1020,583)],[850,850,800,800,975,975,650,650,700,740,650,475],[-150,-150,-100,-100,-220,-220,0,0,0,0,0,230],ref=1121)
row('Punc','+=%$€£<>_~^',[(15,612,73,692),(88,627,162,675),(179,620,255,719),(283,618,353,742),(365,649,451,750),(479,658,559,765),(582,682,638,765),(645,678,706,776),(702,764,772,792),(792,705,865,762),(878,703,944,766)],[520,240,680,850,690,700,520,520,55,260,350],[60,180,0,-65,0,0,50,50,-100,230,400],ref=1121)
# Greek and maths (reference image width 1004).
row('Math','αβγδεϵζηθικλμ',[(12,34,80,115),(79,11,141,171),(145,17,227,140),(230,33,281,128),(299,55,352,116),(351,54,400,126),(410,28,485,197),(490,76,550,191),(568,69,634,145),(631,94,672,139),(687,68,741,157),(749,73,813,162),(814,67,884,193)],[450,980,840,680,405,420,1000,820,650,350,550,675,820],[0,-280,-310,0,0,0,-280,-240,0,0,0,0,-300],ref=1004)
row('Math','νξοπρστυφχψω',[(10,208,76,279),(94,205,147,351),(143,237,194,296),(203,230,270,305),(270,223,327,326),(327,246,402,309),(402,248,468,317),(463,254,532,324),(534,244,615,352),(620,247,690,342),(698,240,774,347),(790,263,857,324)],[460,960,435,465,780,440,460,450,780,760,810,450],[0,-260,0,0,-300,0,0,0,-235,-235,-240,0],ref=1004)
row('Math','ℏ∂∇∞∫∑±≈≠',[(7,377,105,479),(143,406,209,514),(236,438,314,523),(339,430,441,507),(566,385,631,605),(679,426,821,583),(231,592,329,668),(404,604,476,696),(535,626,618,731)],[690,680,600,380,1060,850,480,395,610],[0,0,0,100,-270,-125,0,80,0],ref=1004)
# Radicand in the scan is part of the handwritten root. Extract the radical outline without x via separate masks.
add('Math','√',(9,539,164,704),920,-210,ref=1004)
# Real alternate forms/connected writing from prose.
add('Text','I',(389,657,465,735),630,0,'I.alt',ref=989)
add('Text','H',(3,630,76,751),730,0,'H.alt')
add('Text','P',(31,307,88,427),730,0,'P.alt',ref=989)
add('Text','f',(628,49,668,159),830,-125,'f.alt',ref=989)
add('Text','l',(27,454,70,542),700,0,'l.alt')
add('Text','o',(672,85,715,150),450,0,'o.alt')
add('Text','x',(704,86,743,159),465,0,'x.alt',ref=989)
add('Text1','I',(15,203,91,269),620,0,'I.alt2')
add('Text','q',(97,462,129,584),735,-260,'q.alt')
add('Text','s',(52,817,93,873),420,0,'s.alt')
add('Text','d',(194,634,246,742),710,0,'d.alt')
add('Text','y',(238,684,282,808),760,-310,'y.alt')
add('Text','v',(843,369,884,430),460,0,'v.alt')
add('Text1','U',(7,425,67,526),700,0,'U.alt')
add('Text1','T',(529,349,600,426),700,0,'T.alt')
add('Text1','C',(0,341,54,412),660,0,'C.alt')
# actual naturally written sequences with individually tuned total height + baseline
add('Text1','the',(120,702,255,801),720,0,'the.liga')
add('Text1','of',(530,578,635,701),850,-200,'of.liga')
add('Text1','we',(778,752,893,811),460,0,'we.liga')
add('Text1','all',(546,1138,646,1232),680,0,'all.liga')
add('Text1','at',(396,350,505,440),680,0,'at.liga')
add('Text','my',(264,344,356,455),760,-300,'my.liga',ref=989)
add('Text','ox',(461,355,551,427),470,0,'ox.liga')
add('Text','is',(30,790,94,870),665,0,'is.liga',ref=989)

# Full-scan grayscale extraction. Smooth threshold, reject tiny paper texture;
# contourpy provides closed, accurate, subpixel vector boundaries.
images={}
for key in {a[0] for a in spec.values()}:
    images[key]=np.array(Image.open(root/(key+'-full.png')).convert('L'))
def prep(name):
    src,box,h,bot,ref=spec[name]
    im=images[src]; ratio=im.shape[1]/ref
    x1,y1,x2,y2=map(lambda v:round(v*ratio),box)
    patch=im[y1:y2,x1:x2].copy()
    if name=='√':
        # remove the x from beneath the bar, using the visible geometry.
        patch[round(55*ratio):,round(65*ratio):]=255
    smooth=ndi.gaussian_filter(patch.astype(float),.65)
    mask=smooth<137
    lab,n=ndi.label(mask,np.ones((3,3)))
    sizes=np.bincount(lab.ravel()); sizes[0]=0
    mask=(sizes[lab]>=max(5,round(mask.sum()*.008)))
    # Remove stray crop-edge components, but leave intentional glyph components.
    if mask.sum()==0: raise ValueError(name)
    yy,xx=np.where(mask)
    xa,xb=max(0,xx.min()-3),min(mask.shape[1],xx.max()+4)
    ya,yb=max(0,yy.min()-3),min(mask.shape[0],yy.max()+4)
    mask=mask[ya:yb,xa:xb]
    return mask
masks={name:prep(name) for name in spec}

def contact():
    names=list(masks); cols=12; cellw=106; cellh=135
    img=Image.new('RGB',(cols*cellw,((len(names)+cols-1)//cols)*cellh),'#fff')
    d=ImageDraw.Draw(img)
    f=ImageFont.truetype(os.environ.get('AMINI_UI_FONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),15)
    for i,name in enumerate(names):
        x=i%cols*cellw;y=i//cols*cellh
        mask=masks[name]
        p=Image.fromarray(np.uint8(~mask)*255)
        p.thumbnail((cellw-12,100))
        img.paste(p,(x+(cellw-p.width)//2,y+23))
        d.text((x+5,y+4),name,font=f,fill='#444')
        d.rectangle((x,y,x+cellw-1,y+cellh-1),outline='#ddd')
    img.save(Path('work/contact.png'))
contact()
# Keep the intended connected component in crops that touch neighboring text.
for name in ['l.alt','o.alt','d.alt','y.alt','v.alt','T.alt']:
    mask=masks[name]
    labels,n=ndi.label(mask,np.ones((3,3)))
    c=np.bincount(labels.ravel());c[0]=0
    masks[name]=labels==c.argmax()
# The "ox" crop touches an adjacent letter; do not include this optional ligature.
for name in ['ox.liga','is.liga','y.alt']:
    del spec[name]; del masks[name]
# Outline tracing. The points are simplified on the subpixel contour and converted
# to quadratic Beziers rather than bitmap blocks.
def rdp(p,epsilon):
    if len(p)<3:return p
    v=p[-1]-p[0]
    den=np.linalg.norm(v)
    dist=np.abs(v[0]*(p-p[0])[:,1]-v[1]*(p-p[0])[:,0])/den if den>1e-6 else np.linalg.norm(p-p[0],axis=1)
    idx=int(dist.argmax())
    if dist[idx]<=epsilon:return p[[0,-1]]
    return np.concatenate((rdp(p[:idx+1],epsilon)[:-1],rdp(p[idx:],epsilon)))
def trace(mask):
    # Centering on the true bounds, not crop bounds.
    field=ndi.gaussian_filter(np.pad(mask.astype(float),4),1.05)
    cg=contourpy.contour_generator(z=field,line_type='Separate')
    out=[]
    for pts in cg.lines(.46):
        if len(pts)<7:continue
        if np.linalg.norm(pts[0]-pts[-1])>0.01:continue
        pts=pts[:-1]
        # robust split of a closed contour before simplification
        i=np.argmax(np.linalg.norm(pts-pts[0],axis=1))
        pts=np.concatenate((rdp(pts[:i+1],.65)[:-1],rdp(np.vstack((pts[i:],pts[0])),.65)[:-1]))
        if len(pts)<3:continue
        area=np.abs(np.sum(pts[:,0]*np.roll(pts[:,1],-1)-pts[:,1]*np.roll(pts[:,0],-1))*.5)
        if area>2.0:out.append(pts)
    return out

fixedwidth={'-':300,'–':500,'—':780,'_':450,'=':490,'~':450,'I':435,'I.alt':460,'I.alt2':450,'√':865}
contours={}; metrics={}; cmap={}; glyphname={}
for name in spec:
    glyphname[name]=UV2AGL.get(ord(name),f'uni{ord(name):04X}') if len(name)==1 else name
    if len(name)==1:cmap[ord(name)]=glyphname[name]
    paths=trace(masks[name])
    if not paths:raise ValueError(name)
    coords=np.vstack(paths); minx,miny=coords.min(0);maxx,maxy=coords.max(0)
    height=spec[name][2];bottom=spec[name][3]
    s=height/(maxy-miny)
    width=(maxx-minx)*s
    # restrict unusual aspect ratios, especially thin punctuation.
    width=fixedwidth.get(name,width)
    if name in ['.',';',',',':','!','?',"'",'"']:
        width=min(width,430)
    if name.endswith('.liga'):
        width=min(width,1800)
    sx=width/(maxx-minx)
    # closer, more human spacing for small forms; restrained margins at caps
    lsb=30 if name[0].islower() else 44
    rsb=34 if name[0].islower() else 46
    if name in ['.',';',',',':','!','?']:lsb=48;rsb=62
    if name in ['j','f','y','g','q']:lsb=22
    # The leftward loop of a descender can hang into the preceding letter's space.
    if name=='g':lsb=-100;rsb=24
    if name=='y':lsb=-55;rsb=24
    if name=='j':lsb=-80;rsb=22
    if name in ['i','l','I','I.alt','I.alt2']:lsb=38;rsb=42
    if name.endswith('.liga'):lsb=28;rsb=30
    if name in ['-','–','—','+','=','±','≈','≠','<','>','∑','∫','∞','∇','√']:lsb=60;rsb=60
    paths=[np.stack(((p[:,0]-minx)*sx+lsb,(maxy-p[:,1])*s+bottom),1) for p in paths]
    gn=glyphname[name]
    contours[gn]=paths
    metrics[gn]=(int(round(width+lsb+rsb)),lsb)
# Supplement characters whose source was omitted using derivatives of genuine strokes.
def make(ch, path, advance=None, left=None):
    gn=UV2AGL.get(ord(ch),f'uni{ord(ch):04X}')
    cmap[ord(ch)]=gn
    contours[gn]=[p.copy() for p in path]
    x=np.vstack(path)[:,0]
    if advance is None:advance=int(round(x.max()+40))
    if left is None:left=int(round(x.min()))
    metrics[gn]=(advance,left)
    return gn
def from_char(ch):return contours[cmap[ord(ch)]]
def transformed(ps,sx=1,sy=1,tx=0,ty=0,skew=0):
    return [np.stack((p[:,0]*sx+p[:,1]*skew+tx,p[:,1]*sy+ty),1) for p in ps]
def bbox(ps):
    a=np.vstack(ps);return (*a.min(0),*a.max(0))
def fit(ps,w,h,x,y,flip=False):
    x0,y0,x1,y1=bbox(ps); sx=w/(x1-x0);sy=h/(y1-y0)
    return transformed(ps,-sx if flip else sx,sy,x+(sx*x1 if flip else -sx*x0),y-sy*y0)
make('|',fit(from_char('1'),48,900,75,-180),195)
make('`',fit(from_char("'"),85,180,80,660,True),240)
for ch,base in [('‘',"'"),('’',"'"),('“','"'),('”','"'),('−','–')]:
    ps=from_char(base)
    make(ch,ps,metrics[cmap[ord(base)]][0])
make('×',fit(from_char('x'),420,420,70,100),560)
make('÷',fit(from_char('-'),450,47,70,305)+fit(from_char('.'),65,65,263,115)+fit(from_char('.'),65,65,263,480),590)
make('ς',fit(from_char('s'),320,500,35,-110),390)
make('µ',from_char('μ'),metrics[cmap[ord('μ')]][0])
# Accent strokes derived from the supplied handwriting; not separately written.
import unicodedata
accented="àâäæçéèêëîïôöœùûüÿåñáíóúÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸÅÑÁÍÓÚ"
for ch in accented:
    decomp=unicodedata.normalize('NFD',ch)
    if len(decomp)!=2:continue
    base,mark=decomp
    if ord(base) not in cmap:continue
    ps=from_char(base);x0,y0,x1,y1=bbox(ps);mid=(x0+x1)/2
    # Remove the handwritten dot from i when adding an accent.
    if base=='i':
        ps=[p for p in ps if p[:,1].min()<400];x0,y0,x1,y1=bbox(ps);mid=(x0+x1)/2
    top=y1+85
    if mark=='\u0301':acc=fit(from_char("'"),80,135,mid-40,top,True)
    elif mark=='\u0300':acc=fit(from_char("'"),80,135,mid-40,top)
    elif mark=='\u0302':acc=fit(from_char('^'),220,135,mid-110,top)
    elif mark=='\u0308':acc=fit(from_char('.'),63,65,mid-92,top)+fit(from_char('.'),63,65,mid+29,top)
    elif mark=='\u030a':acc=fit(from_char('.'),120,120,mid-60,top)
    elif mark=='\u0303':acc=fit(from_char('~'),235,95,mid-117,top)
    elif mark=='\u0327':acc=fit(from_char(','),94,185,mid-47,y0-170)
    else:continue
    make(ch,ps+acc,metrics[cmap[ord(base)]][0])
# Inverted punctuation from the actual question and exclamation forms.
for ch,base in [('¿','?'),('¡','!')]:
    ps=from_char(base);x0,y0,x1,y1=bbox(ps)
    make(ch,transformed(ps,-1,-1,x0+x1,y0+y1-120),metrics[cmap[ord(base)]][0])
# Contextual alternates: authentic prose extracts when available, very subtle
# geometric variations of the original glyph contours otherwise.
rng=np.random.default_rng(314)
classes=[[],[],[]]
for ch in 'abcdefghijklmnopqrstuvwxyz':
    gn=cmap[ord(ch)]; base=contours[gn]
    classes[0].append(gn)
    for k in [1,2]:
        target=gn+('.alt' if k==1 else '.alt2')
        if target not in contours:
            sx=float(rng.uniform(.96,1.04));sy=float(rng.uniform(.97,1.03))
            slant=float(rng.uniform(-.035,.035));dy=float(rng.uniform(-16,18))
            new=transformed(base,sx,sy,0,dy,slant)
            x0,y0,x1,y1=bbox(new)
            shift=metrics[gn][1]-x0
            new=transformed(new,tx=shift)
            contours[target]=new;metrics[target]=(int(round(metrics[gn][0]+(sx-1)*(x1-x0))),metrics[gn][1])
        classes[k].append(target)
# Ligatures are built from actual connected source samples, selectable in OpenType apps.
ligs=[n for n in contours if n.endswith('.liga')]
order=['.notdef','space']+list(dict.fromkeys(cmap.values()))+[n for n in contours if n not in cmap.values()]
cmap[32]='space';cmap[160]='space'
contours['space']=[];metrics['space']=(270,0)
# A simple open rectangle marker for genuinely unsupported characters.
contours['.notdef']=[np.array([[55,0],[55,680],[440,680],[440,0]]),np.array([[105,50],[390,50],[390,630],[105,630]])]
metrics['.notdef']=(500,55)

def draw(pen,paths):
    for p in paths:
        # Smooth each contour with local quadratic midpoint transitions. Keep all detail at the stroke level.
        pts=[tuple(map(int,np.round(v))) for v in p]
        if len(pts)<3:continue
        def mid(a,b):return tuple((x+y)/2 for x,y in zip(a,b))
        pen.moveTo(mid(pts[-1],pts[0]))
        for i,v in enumerate(pts):
            pen.qCurveTo(v,mid(v,pts[(i+1)%len(pts)]))
        pen.closePath()
    return pen
# Standard kerning for obvious collisions and tighter pairs.
pairs={'AV':-65,'AW':-50,'AY':-70,'AT':-35,'VA':-60,'WA':-50,'YA':-60,'TA':-60,'To':-60,'Te':-55,'Ta':-50,'Yo':-45,'Vo':-45,'LT':-45,'FA':-45,'PA':-35,'T.':-60,'V.':-45}
fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem grek dflt;\n'
for i,cl in enumerate(classes):fea+=f'@set{i} = [ {" ".join(cl)} ];\n'
# Match preceding glyph type and cycle through alternatives. Ligatures are substituted first.
fea+='feature liga {\n'
for n in ligs:
    word=n.split('.')[0]
    fea+=f"sub {' '.join(cmap[ord(ch)] for ch in word)} by {n};\n"
fea+='} liga;\nfeature calt {\nsub @set1 @set0\' by @set2;\nsub @set0 @set0\' by @set1;\nsub @set2 @set0\' by @set1;\n} calt;\n'
fea+='feature salt {\n'
for ch in 'abcdefghijklmnopqrstuvwxyz':
    gn=cmap[ord(ch)];fea+=f'sub {gn} from [{gn}.alt {gn}.alt2];\n'
for ch in 'HIPUTC':
    gn=cmap[ord(ch)];alts=[n for n in contours if n.startswith(gn+'.alt')]
    if alts:fea+=f'sub {gn} from [{" ".join(alts)}];\n'
fea+='} salt;\nfeature kern {\n'
for p,k in pairs.items():
    a,b=[cmap[ord(ch)] for ch in p]
    # include alternate forms where relevant
    bs=[b]+[q for q in contours if q.startswith(b+'.alt')]
    for g in bs: fea+=f'pos {a} {g} {k};\n'
fea+='} kern;\n'

family='Amini Hand Personal';version='Version 1.100'
nameStrings={'familyName':family,'styleName':'Regular','uniqueFontIdentifier':'AminiHandPersonal-Regular-1.100','fullName':family+' Regular','psName':'AminiHandPersonal-Regular','version':version,'designer':'Amir Amini','description':'Personal handwriting font directly traced from handwriting samples by Amir Amini.'}
nameStrings.update({
    'copyright':'Copyright 2026 Amirhosein Amini (Amir Amini). All rights reserved except as expressly licensed.',
    'licenseDescription':'Amini Hand Proprietary Personal Use License (AHPUL) 1.0. Private, noncommercial personal use only. All other use requires prior written permission from Amirhosein Amini.',
    'licenseInfoURL':'https://github.com/amiraminitamu/amini-inkworks/blob/main/LICENSE',
    'designerURL':'https://github.com/amiraminitamu/amini-inkworks',
})
def build(is_ttf):
    fb=FontBuilder(1000,isTTF=is_ttf)
    fb.font['head'].fontRevision=1.1
    fb.setupGlyphOrder(order);fb.setupCharacterMap(cmap)
    if is_ttf:
        glyphs={n:draw(TTGlyphPen(None),contours[n]).glyph() for n in order}
        fb.setupGlyf(glyphs)
    else:
        glyphs={n:draw(T2CharStringPen(metrics[n][0],None),contours[n]).getCharString() for n in order}
        fb.setupCFF('AminiHandPersonal-Regular',{'FullName':family+' Regular','FamilyName':family,'Weight':'Regular'},glyphs,{})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=1120,descent=-420,lineGap=60)
    fb.setupNameTable(nameStrings)
    fb.setupOS2(version=4,sTypoAscender=1050,sTypoDescender=-410,sTypoLineGap=80,usWinAscent=1180,usWinDescent=450,sxHeight=450,sCapHeight=700,usWeightClass=400,fsSelection=0xC0)
    fb.setupPost(keepGlyphNames=True)
    addOpenTypeFeaturesFromString(fb.font,fea)
    ext='ttf' if is_ttf else 'otf'
    fb.save(f'output/Amini-Hand-Personal.{ext}')
    t=TTFont(f'output/Amini-Hand-Personal.{ext}')
    print(ext,len(t.getBestCmap()),len(t.getGlyphOrder()),list(t.keys()))
build(True);build(False)
# Test both via the same rendering engine used for the specimen.
for ext in ['ttf','otf']:
    ft=ImageFont.truetype(f'output/Amini-Hand-Personal.{ext}',60)
    for s in ['The quick brown fox jumps over the lazy dog.','Hello from Texas!','αβγδεζηθικλμνξοπρστυφχψω','0123456789','ℏ∂∇∞∫∑√±≈≠']:
        assert ft.getlength(s)>0
# A typographic specimen, rendered using the actual installed-font data, with no personal addresses.
W,H=1600,1760
im=Image.new('RGB',(W,H),'#fdfbf6');d=ImageDraw.Draw(im)
ui=os.environ.get('AMINI_UI_FONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
def u(size):return ImageFont.truetype(ui,size)
def f(size):return ImageFont.truetype('output/Amini-Hand-Personal.ttf',size)
def label(s,y):d.text((92,y),s,font=u(21),fill='#8c7d6c')
def hand(s,y,size=75,color='#22243b'):d.text((88,y),s,font=f(size),fill=color,features=['liga','calt'])
d.text((88,70),'TYPE SPECIMEN  /  AMIR AMINI',font=u(23),fill='#766a60')
hand('Amini Hand',111,150)
d.line((88,320,W-88,320),fill='#d8cbbc',width=2)
label('PROSE',345)
hand('Howdy! I hope everything is going',375,78)
hand('wonderfully. Hello from Texas!',490,78)
hand('The quick brown fox jumps over the lazy dog.',607,57)
d.line((88,736,W-88,736),fill='#d8cbbc',width=2)
label('ALPHABET',762)
hand('ABCDEFGHIJKLMNOPQRSTUVWXYZ',795,62)
hand('abcdefghijklmnopqrstuvwxyz',888,75)
label('NUMBERS & PUNCTUATION',1015)
hand('0123456789  !? & @ # $ % + =',1042,75)
d.line((88,1180,W-88,1180),fill='#d8cbbc',width=2)
label('GREEK & MATHEMATICS',1206)
hand('αβγδεζηθικλμνξοπρστυφχψω',1232,68)
hand('ℏ   ∂   ∇   ∞   ∫   ∑   √   ±   ≈   ≠',1332,85)
label('CONTEXTUAL ALTERNATES & LIGATURES',1495)
hand('the  all  of  we   little  letter  writing',1520,66)
d.text((92,1700),'Version 1.1 Personal  •  Private personal use only',font=u(20),fill='#766a60')
im.save('output/Amini-Hand-Specimen.png')
