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

# Additional genuine glyphs and natural letter groups from the handwritten prose.
for name,src,box,h,bot in [
 ('a.alt','Text',(86,349,133,414),460,0),
 ('b.alt','Text',(408,311,462,425),700,0),
 ('c.alt','Text',(130,348,168,410),435,0),
 ('e.alt','Text',(539,824,579,878),445,0),
 ('h.alt','Text',(703,319,753,423),690,0),
 ('m.alt','Text',(268,350,332,417),450,0),
 ('n.alt','Text',(443,825,488,877),455,0),
 ('p.alt','Text',(906,104,948,197),710,-250),
 ('r.alt','Text',(577,822,610,885),445,0),
 ('w.alt','Text',(345,820,415,878),440,0),
 ('y.alt','Text',(319,347,360,460),755,-315),
 ('A.alt','Text1',(755,348,815,452),730,0),
 ('M.alt','Text1',(881,373,956,457),700,0),
 ('D.alt','Text',(695,165,738,256),700,0),
 ('The.liga','Text',(35,51,167,145),710,0),
 ('th.liga','Text',(676,318,753,424),710,0),
 ('he.liga','Text',(74,73,165,142),610,0),
 ('ing.liga','Text',(210,803,315,938),905,-280),
 ('lly.liga','Text',(708,802,779,973),970,-315),
 ('llo.liga','Text1',(146,953,239,1078),725,0),
 ('ll.liga','Text1',(589,1138,646,1234),690,0),
 ('ck.liga','Text',(306,72,394,151),650,0),
 ('qu.liga','Text',(201,59,292,151),720,-195),
 ('ow.liga','Text',(74,652,185,738),480,0),
 ('ho.liga','Text',(495,637,601,742),710,0),
 ('pe.liga','Text',(599,681,684,770),685,-250),
 ('nd.liga','Text',(443,790,537,879),710,0),
 ('er.liga','Text',(538,822,611,885),455,0),
 ('fu.liga','Text',(617,787,709,917),820,-130),
 ('ve.liga','Text',(846,372,925,442),450,0),
 ('in.liga','Text1',(31,700,102,800),670,0),
 ('al.liga','Text1',(647,205,732,310),700,0),
 ('sh.liga','Text1',(223,1100,317,1226),690,0),
 ('you.liga','Text1',(353,1175,502,1300),770,-310),
 ('st.liga','Text1',(897,1144,961,1264),710,0),
 ('le.liga','Text1',(431,714,495,804),690,0),
 ('tt.liga','Text1',(359,704,429,799),680,0),
 ('life.liga','Text1',(665,579,835,707),730,0),
 ('for.liga','Text1',(349,831,486,938),730,0),
 ('ly.liga','Text',(727,819,779,973),890,-315),
 ('day.liga','Text',(695,166,794,327),985,-315),
 ('my.liga','Text',(262,345,360,460),760,-300),
 ]:
    add(src,name.split('.')[0],box,h,bot,name)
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
    img.save(Path('work/v2-contact.png'))
contact()
# Reject ambiguous crops and retain the intended stroke component when neighboring ink intrudes.
for name in ['ox.liga','is.liga','D.alt','p.alt','st.liga','ly.liga']:
    spec.pop(name,None);masks.pop(name,None)
for name in ['l.alt','o.alt','d.alt','v.alt','T.alt','a.alt','b.alt','c.alt','e.alt','h.alt','m.alt','n.alt','r.alt','w.alt','y.alt','A.alt','M.alt','al.liga']:
    mask=masks[name]
    labels,n=ndi.label(mask,np.ones((3,3)))
    c=np.bincount(labels.ravel());c[0]=0
    masks[name]=labels==c.argmax()
# Remove the small stray piece of preceding glyph from the ligature.
for n in ['le.liga','ck.liga','qu.liga']:
    m=masks[n]; lab,_=ndi.label(m,np.ones((3,3))); sz=np.bincount(lab.ravel());sz[0]=0
    masks[n]=sz[lab]>max(9,sz.max()*.02)
contact()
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
def trace(mask,name):
    # Centering on the true bounds, not crop bounds.
    pad=np.pad(mask,5)
    inside=ndi.distance_transform_edt(pad)
    outside=ndi.distance_transform_edt(~pad)
    yy,xx=np.where(pad)
    scale=spec[name][2]/max(1,np.ptp(yy))
    # The prose sample was written with a heavier pen and/or scan, so harmonize
    # centerline thickness without removing genuine handwritten structure.
    maxima=(inside==ndi.maximum_filter(inside,5))&(inside>0)
    med=2*np.median(inside[maxima])*scale if maxima.any() else 38
    if name[0].isalpha() or name.endswith('.liga'):
        target=36 if name[0].islower() else 39
        # Preserve about 40% of the original variation.
        offset=np.clip((med-target)*.32/scale,-.65,1.15)
    else:
        offset=0
    field=ndi.gaussian_filter(inside-outside,.72)
    cg=contourpy.contour_generator(z=field,line_type='Separate')
    out=[]
    for pts in cg.lines(offset):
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

fixedwidth={"'":54,'"':140,'.':70,',':94,':':88,';':96,'-':300,'–':500,'—':780,'_':450,'=':490,'~':450,'I':435,'I.alt':460,'I.alt2':450,'√':865}
contours={}; metrics={}; cmap={}; glyphname={}
for name in spec:
    glyphname[name]=UV2AGL.get(ord(name),f'uni{ord(name):04X}') if len(name)==1 else name
    if len(name)==1:cmap[ord(name)]=glyphname[name]
    paths=trace(masks[name],name)
    if not paths:raise ValueError(name)
    coords=np.vstack(paths); minx,miny=coords.min(0);maxx,maxy=coords.max(0)
    height=spec[name][2];bottom=spec[name][3]
    if name=="'": height=184;bottom=506
    if name=='"':height=190;bottom=505
    if name in ['.',',',':',';']:
        height*=.85
    # Normalize width of the genuine allographs to their natural scale while preserving style.
    if name=='I':height=650

    s=height/(maxy-miny)
    width=(maxx-minx)*s
    # restrict unusual aspect ratios, especially thin punctuation.
    width=fixedwidth.get(name,width)
    if name in ['.',';',',',':','!','?',"'",'"']:
        width=min(width,430)
    if name.endswith('.liga'):
        width=min(width,1800)
    if name.endswith('.alt') and name[0].islower():
        base=name[0]
        if base in glyphname and glyphname[base] in metrics:
            basew=metrics[glyphname[base]][0]-48
            width=np.clip(width,basew*.71,basew*1.35)
    if name.endswith('.liga'):
        word=name.split('.')[0]
        basew=sum(metrics[glyphname[c]][0] for c in word if c in glyphname and glyphname[c] in metrics)
        width=np.clip(width,basew*.70,basew*1.06)
    sx=width/(maxx-minx)
    # closer, more human spacing for small forms; restrained margins at caps
    lsb=25 if name[0].islower() else 39
    rsb=28 if name[0].islower() else 39
    if name in ['.',';',',',':','!','?']:lsb=23;rsb=43
    if name=="'":lsb=9;rsb=12
    if name=='"':lsb=15;rsb=20

    if name in ['j','f','y','g','q']:lsb=22
    # The leftward loop of a descender can hang into the preceding letter's space.
    if name=='g':lsb=-110;rsb=20
    if name=='y':lsb=-68;rsb=20
    if name=='j':lsb=-77;rsb=20
    if name in ['i','l','I','I.alt','I.alt2']:lsb=27;rsb=28
    if name.endswith('.liga'):lsb=23;rsb=26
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
make('’',from_char("'"),metrics[cmap[ord("'")]][0])
make('‘',fit(from_char("'"),54,184,9,506,True),75)
make('”',from_char('"'),metrics[cmap[ord('"')]][0])
make('“',fit(from_char('"'),140,190,15,505,True),175)
make('−',from_char('–'),metrics[cmap[ord('–')]][0])
make('×',fit(from_char('x'),420,420,70,100),560)
make('÷',fit(from_char('-'),450,47,70,305)+fit(from_char('.'),65,65,263,115)+fit(from_char('.'),65,65,263,480),590)
make('ς',fit(from_char('s'),320,500,35,-110),390)
make('µ',from_char('μ'),metrics[cmap[ord('μ')]][0])
# Accent strokes derived from the supplied handwriting; not separately written.
import unicodedata
accented="àáâãäåçćčèéêëìíîïðñńòóôõöøùúûüýÿšžÀÁÂÃÄÅÇĆČÈÉÊËÌÍÎÏÐÑŃÒÓÔÕÖØÙÚÛÜÝŸŠŽ"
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
    elif mark=='\u030c':acc=fit(from_char('^'),220,135,mid-110,top,False);acc=transformed(acc,sy=-1,ty=2*top+135)
    elif mark=='\u0327':acc=fit(from_char(','),94,185,mid-47,y0-170)
    else:continue
    make(ch,ps+acc,metrics[cmap[ord(base)]][0])
# Inverted punctuation from the actual question and exclamation forms.
for ch,base in [('¿','?'),('¡','!')]:
    ps=from_char(base);x0,y0,x1,y1=bbox(ps)
    make(ch,transformed(ps,-1,-1,x0+x1,y0+y1-120),metrics[cmap[ord(base)]][0])
# Supplement selected characters with derivative shapes from the actual samples.
def assembled(ch,letters,join=20):
    ps=[]; pen=0
    for char in letters:
        shapes=from_char(char);x0,y0,x1,y1=bbox(shapes)
        ps.extend(transformed(shapes,tx=pen-x0))
        pen+=x1-x0-join
    ps=transformed(ps,tx=28)
    make(ch,ps,int(pen+join+57))
for c,seq in [('æ','ae'),('Æ','AE'),('œ','oe'),('Œ','OE')]:
    assembled(c,seq,37)
for c,base in [('ø','o'),('Ø','O')]:
    ps=from_char(base);x0,y0,x1,y1=bbox(ps)
    make(c,ps+fit(from_char('/'),x1-x0+55,y1-y0+80,x0-25,y0-40),metrics[cmap[ord(base)]][0])
make('ß',fit(from_char('β'),360,730,28,-25),420)
make('°',fit(from_char('o'),120,120,25,590),175)
make('·',fit(from_char('.'),66,66,37,270),140)
make('•',fit(from_char('.'),105,105,35,235),170)
make('…',fit(from_char('.'),66,66,18,0)+fit(from_char('.'),66,66,126,0)+fit(from_char('.'),66,66,234,0),325)
make('≤',fit(from_char('<'),420,390,45,180)+fit(from_char('-'),420,47,45,70),510)
make('≥',fit(from_char('>'),420,390,45,180)+fit(from_char('-'),420,47,45,70),510)
make('≡',sum((fit(from_char('-'),440,45,42,y) for y in [100,260,420]),[]),525)
make('→',fit(from_char('-'),510,44,40,263)+fit(from_char('>'),205,370,355,100),610)
make('←',fit(from_char('-'),510,44,95,263)+fit(from_char('<'),205,370,35,100),625)
make('⇌',fit(from_char('-'),470,40,40,403)+fit(from_char('>'),180,190,360,345)+fit(from_char('-'),470,40,100,160)+fit(from_char('<'),180,190,35,90),595)
make('∈',fit(from_char('ε'),360,440,40,100),460)
make('∉',from_char('∈')+fit(from_char('/'),360,530,40,50),460)
make('∪',fit(from_char('U'),415,440,30,50),480)
make('∩',transformed(from_char('∪'),sy=-1,ty=540),480)
make('′',fit(from_char("'"),68,220,25,510),115)
make('″',fit(from_char('"'),145,220,28,510),200)
# Superscripts and subscripts drawn directly from the digit shapes.
for seq,scale,y in [('⁰¹²³⁴⁵⁶⁷⁸⁹',.58,460),('₀₁₂₃₄₅₆₇₈₉',.58,-240)]:
    for i,c in enumerate(seq):
        shapes=from_char(str(i)); x0,y0,x1,y1=bbox(shapes)
        make(c,transformed(shapes,sx=scale,sy=scale,tx=20-x0*scale,ty=y-y0*scale),int((x1-x0)*scale+45))
# Scientific notation signs, derived from the same handwritten plus/minus/equal strokes.
for c,base,y in [('⁺','+',520),('⁻','-',595),('⁼','=',560),('₊','+',-160),('₋','-',-75),('₌','=',-120)]:
    ps=from_char(base);x0,y0,x1,y1=bbox(ps)
    make(c,fit(ps,(x1-x0)*.57,(y1-y0)*.57,20,y),round((x1-x0)*.57+46))
# Greek capitals. Same-shaped Latin capitals reuse the user's actual capital contours.
for gc,lc in zip('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ','ABEZHIKMNOPTYX'):
    make(gc,from_char(lc),metrics[cmap[ord(lc)]][0])
# Distinct Greek capitals assembled from the user's actual corresponding mathematical or Latin strokes.
make('Γ',transformed(fit(from_char('L'),445,700,32,0),sy=-1,ty=700),525)
make('Δ',transformed(fit(from_char('∇'),540,690,35,0),sy=-1,ty=690),610)
make('Θ',fit(from_char('O'),430,690,33,0)+fit(from_char('-'),325,46,86,330),500)
make('Λ',transformed(fit(from_char('V'),480,700,35,0),sy=-1,ty=700),555)
make('Ξ',fit(from_char('-'),435,48,32,0)+fit(from_char('-'),350,48,74,326)+fit(from_char('-'),435,48,32,650),510)
make('Π',fit(from_char('|'),42,680,30,0)+fit(from_char('|'),42,680,445,0)+fit(from_char('-'),472,48,23,650),520)
make('Σ',fit(from_char('∑'),500,690,32,0),565)
make('Φ',fit(from_char('φ'),450,720,33,0),520)
make('Ψ',fit(from_char('ψ'),490,710,33,0),565)
# Omega's inverted U form is derived from U and the two feet from the handwritten dash.
make('Ω',transformed(fit(from_char('U'),440,690,58,0),sy=-1,ty=690)+fit(from_char('-'),150,44,24,0)+fit(from_char('-'),150,44,401,0),580)
# Proportional handwriting digits, with a selectable tabular figure variant.
# Keep the digit outlines unchanged; only center them in an equal-width advance.
digit_names=[];tab_nums=[];supers=[];subscripts=[];numerators=[];denominators=[]
tab_width=max(metrics[cmap[ord(str(i))]][0] for i in range(10))+10
for i in range(10):
    gn=cmap[ord(str(i))]; ps=contours[gn];x0,y0,x1,y1=bbox(ps)
    dx=(tab_width-(x1-x0))/2-x0
    n=gn+'.tab';contours[n]=transformed(ps,tx=dx);metrics[n]=(tab_width,int(round(x0+dx)))
    digit_names.append(gn);tab_nums.append(n)
    supers.append(cmap[ord('⁰¹²³⁴⁵⁶⁷⁸⁹'[i])]);subscripts.append(cmap[ord('₀₁₂₃₄₅₆₇₈₉'[i])])
    # numerators and denominators occupy the same narrow advance and share a matching scale.
    for suffix,y,group in [('numr',345,numerators),('dnom',0,denominators)]:
        n=gn+'.'+suffix
        contours[n]=transformed(ps,sx=.53,sy=.52,tx=15-x0*.53,ty=y-y0*.52)
        metrics[n]=(round((x1-x0)*.53+30),15);group.append(n)
make('⁄',fit(from_char('/'),245,710,6,0),265)
for c,n,d in [('½',1,2),('¼',1,4),('¾',3,4),('⅓',1,3),('⅔',2,3),('⅛',1,8),('⅜',3,8),('⅝',5,8),('⅞',7,8)]:
    p1=contours[numerators[n]];p2=from_char('⁄');p3=contours[denominators[d]]
    offset=metrics[numerators[n]][0]-40
    offset2=offset+metrics[cmap[ord('⁄')]][0]-55
    make(c,p1+transformed(p2,tx=offset)+transformed(p3,tx=offset2),offset2+metrics[denominators[d]][0])
# Implement Unicode combining marks and precomposed-character equivalence.
# Shapes are reconstructed from the actual supplied pen strokes.
mark_defs={
 '́':fit(from_char("'"),80,135,-40,0,True),
 '̀':fit(from_char("'"),80,135,-40,0),
 '̂':fit(from_char('^'),220,135,-110,0),
 '̈':fit(from_char('.'),63,65,-92,0)+fit(from_char('.'),63,65,29,0),
 '̊':fit(from_char('.'),120,120,-60,0),
 '̃':fit(from_char('~'),235,95,-117,0),
 '̌':transformed(fit(from_char('^'),220,135,-110,0),sy=-1,ty=135),
 '̧':fit(from_char(','),94,185,-47,-170),
}
for c,ps in mark_defs.items():make(c,ps,0,int(round(bbox(ps)[0])))
# Proper named Unicode spaces: no outlines and compact widths.
for c,width,gn in [('\u2009',145,'thinspace'),('\u202f',145,'narrownobreakspace'),('\u2002',500,'enspace'),('\u2003',1000,'emspace'),('\u200a',75,'hairspace')]:
    cmap[ord(c)]=gn;contours[gn]=[];metrics[gn]=(width,0)
# Make genuine variants comparable in weight and align each original baseline.
# Keep the geometry of alternative sources without the overly-bold "cutout" look.
rng=np.random.default_rng(8703)
classes=[[] for i in range(5)]
for ch in 'abcdefghijklmnopqrstuvwxyz':
    gn=cmap[ord(ch)];base=contours[gn]
    classes[0].append(gn)
    for k in range(1,5):
        target=gn+('.alt' if k==1 else f'.alt{k}')
        if target not in contours:
            # Low-amplitude distortions emulate changes of hand angle, never unrelated letter shapes.
            sx=float(rng.uniform(.96,1.045));sy=float(rng.uniform(.96,1.045))
            skew=float(rng.uniform(-.04,.04));dy=float(rng.uniform(-13,15))
            new=transformed(base,sx,sy,0,dy,skew)
            # Add a very subtle aperiodic bend across the handwritten letter.
            for p in new:
                p[:,0]+=float(rng.uniform(-5,5))*np.sin((p[:,1]+90)/290)
            x0,_,x1,_=bbox(new);shift=metrics[gn][1]-x0
            new=transformed(new,tx=shift)
            contours[target]=new
            metrics[target]=(int(round(metrics[gn][0]+(sx-1)*(x1-x0))),metrics[gn][1])
        classes[k].append(target)
# Tighten a small number of genuine forms' extremely broad tails without deforming the strokes.
for n in ['g','g.alt','g.alt2','g.alt3','g.alt4','y','y.alt','y.alt2','y.alt3','y.alt4','j','j.alt','j.alt2','j.alt3','j.alt4']:
    if n not in contours:continue
    # A long loop may hang left over the previous letter. Metrics should follow the body, not the loop.
    ps=contours[n]
    if not ps:continue
    x0,y0,x1,y1=bbox(ps)
    body=np.concatenate([p[(p[:,1]>40)&(p[:,1]<430)] for p in ps])
    if len(body):
        shift=np.clip(26-np.quantile(body[:,0],.06),-65,25)
        contours[n]=transformed(ps,tx=shift)
        metrics[n]=(int(round(x1+shift+27)),int(round(x0+shift)))
# Cap aliases are selectable stylistically; authentic upper-case sample variants are kept as alternate glyphs.
# Default ligatures contain genuine connected pairs/groupings; longer phrases are discretionary.
standard=['The','the','th','he','lly','llo','ll','ck','qu','ow','ho','pe','nd','er','fu','ve','in','al','sh','le','tt']
discretionary=['ing','of','we','at','my','all','you','life','for','day']
ligs=[n for n in contours if n.endswith('.liga')]
assert all(w+'.liga' in ligs for w in standard+discretionary)
# Actual OpenType ligature for contractions (not a fake word-shaped glyph).
# Quotes remain selectable individual characters so text copy/paste is clean.
order=['.notdef','space']+list(dict.fromkeys(cmap.values()))+[n for n in contours if n not in cmap.values()]
cmap[32]='space';cmap[160]='space'
contours['space']=[];metrics['space']=(260,0)
contours['.notdef']=[np.array([[55,0],[55,680],[440,680],[440,0]]),np.array([[105,50],[390,50],[390,630],[105,630]])]
metrics['.notdef']=(500,55)
# Compute optical ink envelopes from vector contour polygon intersections, including descenders.
ys=np.arange(-340,1061,14)
def profile(ps):
    L=np.full(len(ys),np.inf);R=np.full(len(ys),-np.inf)
    for p in ps:
        a=p;b=np.roll(p,-1,axis=0)
        for i,y in enumerate(ys):
            hit=(np.minimum(a[:,1],b[:,1])<=y)&(np.maximum(a[:,1],b[:,1])>y)
            if not hit.any():continue
            aa=a[hit];bb=b[hit]
            xs=aa[:,0]+(y-aa[:,1])*(bb[:,0]-aa[:,0])/(bb[:,1]-aa[:,1])
            if len(xs):L[i]=min(L[i],xs.min());R[i]=max(R[i],xs.max())
    return L,R
# Kern every letter surface, true ligature and accent; quote pairs are carefully tuned by height.
char_by_glyph={v:chr(k) for k,v in cmap.items()}
letter_set=set()
for gn in contours:
    c=char_by_glyph.get(gn,gn.split('.')[0])
    if c.isalpha() or gn.endswith('.liga') or '.alt' in gn:
        letter_set.add(gn)
punctchars="'’‘\"“”.,:;!?-–—()[]"
punc_set={cmap[ord(c)] for c in punctchars}
digit_set={cmap[ord(c)] for c in '0123456789'}
kernnames=sorted(letter_set|punc_set|digit_set)
prof={n:profile(contours[n]) for n in kernnames if contours.get(n)}
quotes={cmap[ord(c)] for c in "'’‘"}
dquotes={cmap[ord(c)] for c in '"“”'}
stops={cmap[ord(c)] for c in '.,:;!?'}
pairs={}
def kerning(a,b):
    La,Ra=prof[a];Lb,Rb=prof[b]
    ok=np.isfinite(Ra)&np.isfinite(Lb)
    gaps=metrics[a][0]+Lb[ok]-Ra[ok]
    # primary proportion and optical spacing rather than bounding-box spacing.
    if a in quotes or b in quotes:
        if a in quotes and b in quotes:return 0
        # Quote is not a whole letter; it can tuck into the upper white space.
        k=-28 if b in quotes else -22
        if a in letter_set and b in quotes:k=-34
        if a in quotes and b in letter_set:k=-25
        if len(gaps):k=max(k,8-np.min(gaps))
        return int(round(k/5)*5)
    if a in dquotes or b in dquotes:
        k=-15
        if len(gaps):k=max(k,10-np.min(gaps))
        return int(round(k/5)*5)
    if not len(gaps):return 0
    # Focus on the closest portions of the glyphs but never allow strokes to collide.
    # A moderate optical gap, reduced for punctuation and closely fitting letters.
    nearest=np.min(gaps)
    q=np.quantile(gaps,.15)
    target=49
    if a in stops or b in stops:target=36
    elif a in digit_set or b in digit_set:target=52
    k=target-q
    # No significant collision, including deep loops and tall strokes.
    k=max(k,17-nearest)
    k=np.clip(k,-62,120)
    k=int(round(k/5)*5)
    return k if abs(k)>=10 else 0
for a in prof:
    for b in prof:
        if a in punc_set and b in punc_set and a not in quotes and b not in quotes:continue
        v=kerning(a,b)
        if v:pairs[a,b]=v
# Add traditional optical capital pairs where the stroke envelopes permit it.
for p,val in {'AV':-50,'AW':-45,'AY':-55,'AT':-30,'VA':-45,'WA':-40,'YA':-48,'TA':-45,'To':-45,'Te':-45,'Ta':-40,'Yo':-40,'Vo':-35,'LT':-40,'FA':-35,'PA':-30,'T.':-40,'V.':-40}.items():
    a,b=(cmap[ord(c)] for c in p)
    for bb in [b]+[g for g in prof if g.startswith(b+'.alt')]:
        L,R=prof[a];Lb,Rb=prof[bb];m=np.isfinite(R)&np.isfinite(Lb)
        clamp=10-np.min(metrics[a][0]+Lb[m]-R[m]) if m.any() else -100
        pairs[a,bb]=int(max(clamp,min(val,pairs.get((a,bb),0))))
# Rules for the internal apostrophe after a terminal punctuation are not necessary; keep them clean.
# Feature order: ligatures first, contextual alternates second, global optical GPOS last.
fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem grek dflt;\n'
for i,cl in enumerate(classes):fea+=f'@set{i} = [ {" ".join(cl)} ];\n'
# Canonical combining sequences map to the same precomposed glyphs where possible.
fea+="feature ccmp {\n"
for cp,gn in list(cmap.items()):
    nfd=unicodedata.normalize('NFD',chr(cp))
    if len(nfd)==2 and nfd[1] in mark_defs and all(ord(c) in cmap for c in nfd):
        fea+=f"sub {cmap[ord(nfd[0])]} {cmap[ord(nfd[1])]} by {gn};\n"
fea+="} ccmp;\n"
# Numeric OpenType features provide an editable and scalable handwriting convention.
for tag,group in [('tnum',tab_nums),('sups',supers),('subs',subscripts),('numr',numerators),('dnom',denominators)]:
    fea+=f"feature {tag} {{ sub [ {' '.join(digit_names)} ] by [ {' '.join(group)} ]; }} {tag};\n"
fea+=f"@dig = [ {' '.join(digit_names)} ];\n@numr = [ {' '.join(numerators)} ];\n@dnom = [ {' '.join(denominators)} ];\n"
frac=cmap[ord('⁄')]
slash=cmap[ord('/')]
fea+=f"feature frac {{ lookup fracslash {{ sub @dig {slash}' @dig by {frac}; }} fracslash; lookup fracnumerator {{ sub @dig' {frac} by @numr; }} fracnumerator; lookup fracdenominator {{ sub {frac} @dig' by @dnom; }} fracdenominator; }} frac;\n"
# Marks are positioned on any supported letter, including non-precomposed sequences.
for c,ps in mark_defs.items():
    gn=cmap[ord(c)];group='bottom' if c=='\u0327' else 'top'
    fea+=f"markClass {gn} <anchor 0 0> @mark_{group};\n"
fea+="feature mark {\n"
for gn in sorted(letter_set):
    if gn not in contours or not contours[gn]:continue
    x0,y0,x1,y1=bbox(contours[gn]);mid=round((x0+x1)/2)
    fea+=f"pos base {gn} <anchor {mid} {round(y1+85)}> mark @mark_top <anchor {mid} {round(y0)}> mark @mark_bottom;\n"
fea+="} mark;\n"
# Longest ligatures first to avoid consuming a prefix.
for tag,words in [('dlig',discretionary),('liga',standard)]:
    fea+=f'feature {tag} {{\n'
    for word in sorted(words,key=lambda w:-len(w)):
        fea+=f"sub {' '.join(cmap[ord(ch)] for ch in word)} by {word}.liga;\n"
    fea+=f'}} {tag};\n'
# Cycle five distinct shapes within words. Each lookup applies at most once to a given glyph.
# This avoids copy/paste-looking repeated letters while preserving readable word rhythms.
fea+='feature calt {\n'
for i in [3,2,1,0,4]:
    nxt=(i+1)%5
    if nxt==0:nxt=1
    fea+=f"sub @set{i} @set0' by @set{nxt};\n"
fea+='} calt;\n'
fea+='feature salt {\n'
for ch in 'abcdefghijklmnopqrstuvwxyz':
    gn=cmap[ord(ch)];fea+=f'sub {gn} from [{gn}.alt {gn}.alt2 {gn}.alt3 {gn}.alt4];\n'
for ch in 'HIPUTCAM':
    gn=cmap[ord(ch)];alts=[n for n in contours if n.startswith(gn+'.alt')]
    if alts:fea+=f'sub {gn} from [{" ".join(alts)}];\n'
fea+='} salt;\n'
# A single named stylistic set switches to genuine alternate prose shapes.
fea+='feature ss01 { featureNames { name "Postcard alternates"; };\n'
for ch in 'abcdefghijklmnopqrstuvwxyzHIPUTCAM':
    gn=cmap[ord(ch)]
    if gn+'.alt' in contours:fea+=f'sub {gn} by {gn}.alt;\n'
fea+='} ss01;\n'
# A named set favors the other hand-drawn variants.
fea+='feature ss02 { featureNames { name "Subtle hand variations"; };\n'
for ch in 'abcdefghijklmnopqrstuvwxyz':
    gn=cmap[ord(ch)];fea+=f'sub {gn} by {gn}.alt3;\n'
fea+='} ss02;\n'
# Kerning in separate lookups, to stay well within binary subtable offset limits.
fea+='feature kern {\n'
for k in range(0,len(prof),24):
    group=list(prof)[k:k+24]
    fea+=f'lookup k{k} useExtension {{\n'
    for a in group:
        for b in prof:
            v=pairs.get((a,b),0)
            if v:fea+=f'pos {a} {b} {v};\n'
    fea+=f'}} k{k};\n'
fea+='} kern;\n'
print('Kerning pairs:',len(pairs),'glyphs:',len(order),'Unicode coverage:',len(cmap))
# The font builds independently of version 1, allowing the two to be compared.
family='Amini Hand V2 Personal';version='Version 2.100'
nameStrings={'familyName':family,'styleName':'Regular','uniqueFontIdentifier':'AminiHandV2Personal-Regular-2.100','fullName':family+' Regular','psName':'AminiHandV2Personal-Regular','version':version,'designer':'Amir Amini','description':'Refined personal handwriting typeface; direct vector outlines with optical kerning and contextual allographs.'}
def draw(pen,paths):
    for p in paths:
        pts=[tuple(map(int,np.round(v))) for v in p]
        if len(pts)<3:continue
        def mid(a,b):return tuple((x+y)/2 for x,y in zip(a,b))
        pen.moveTo(mid(pts[-1],pts[0]))
        for i,v in enumerate(pts):
            pen.qCurveTo(v,mid(v,pts[(i+1)%len(pts)]))
        pen.closePath()
    return pen
nameStrings.update({
    'copyright':'Copyright 2026 Amirhosein Amini (Amir Amini). All rights reserved except as expressly licensed.',
    'licenseDescription':'Amini Hand Proprietary Personal Use License (AHPUL) 1.0. Private, noncommercial personal use only. All other use requires prior written permission from Amirhosein Amini.',
    'licenseInfoURL':'https://github.com/amiraminitamu/amini-inkworks/blob/main/LICENSE',
    'designerURL':'https://github.com/amiraminitamu/amini-inkworks',
})
def build(is_ttf):
    fb=FontBuilder(1000,isTTF=is_ttf)
    fb.font['head'].fontRevision=2.1
    fb.setupGlyphOrder(order);fb.setupCharacterMap(cmap)
    if is_ttf:
        glyphs={n:draw(TTGlyphPen(None),contours[n]).glyph() for n in order}
        fb.setupGlyf(glyphs)
        # Set exact actual outline bearings, preventing rasterizer discrepancies.
        for n,g in glyphs.items():
            if g.numberOfContours>0:
                metrics[n]=(metrics[n][0],g.xMin)
    else:
        glyphs={n:draw(T2CharStringPen(metrics[n][0],None),contours[n]).getCharString() for n in order}
        fb.setupCFF('AminiHandV2Personal-Regular',{'FullName':family+' Regular','FamilyName':family,'Weight':'Regular'},glyphs,{})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=1060,descent=-390,lineGap=65)
    fb.setupNameTable(nameStrings)
    fb.setupOS2(version=4,sTypoAscender=1060,sTypoDescender=-390,sTypoLineGap=65,usWinAscent=1250,usWinDescent=460,sxHeight=450,sCapHeight=700,usWeightClass=400,fsSelection=0xC0)
    fb.setupPost(keepGlyphNames=True)
    addOpenTypeFeaturesFromString(fb.font,fea)
    ext='ttf' if is_ttf else 'otf'
    fb.save(f'output/Amini-Hand-V2-Personal.{ext}')
    t=TTFont(f'output/Amini-Hand-V2-Personal.{ext}')
    print(ext,len(t.getBestCmap()),len(t.getGlyphOrder()),list(t.keys()))
build(True);build(False)
