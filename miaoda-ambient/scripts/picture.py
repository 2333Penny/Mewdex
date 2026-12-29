"""候选只拼一张预览。获选后排版一次，静图或动图只输出一份。"""
import hashlib
import os
import io
import re
from pathlib import Path
from contextlib import contextmanager
from PIL import Image, ImageDraw, ImageFont, ImageOps

FONTS = Path('/System/Library/Fonts')


def read_image(raw):
    if len(raw)>25*1024*1024:
        raise ValueError('图片超过 25 MB')
    with Image.open(io.BytesIO(raw),formats=['JPEG','PNG','WEBP']) as im:
        if getattr(im,'n_frames',1)!=1 or im.width*im.height>25000000:
            raise ValueError('仅接受 2500 万像素以内的单帧图片')
        return frame_rgb(im)


def frame_rgb(im):
    image = ImageOps.exif_transpose(im).convert('RGBA')
    out = Image.new('RGB',image.size,'white')
    out.paste(image,mask=image.getchannel('A'))
    return out


@contextmanager
def source(row, assets, personal):
    directory = personal if row['id'].startswith('u-') else assets
    digest = row['sha']
    if not re.fullmatch('[0-9a-f]{64}',digest):
        raise ValueError('素材摘要格式有误')
    data = (directory/digest).read_bytes()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError('素材已变更，请重新入库')
    with Image.open(io.BytesIO(data),formats=['JPEG','PNG','WEBP','GIF']) as im:
        if getattr(im,'n_frames',1)!=row.get('frames',1):
            raise ValueError('帧数与索引不符，请检查动图支持')
        yield im


def load_image(row, assets, personal):
    with source(row,assets,personal) as im:
        return frame_rgb(im)


def samples(row, assets, personal):
    with source(row,assets,personal) as im:
        count = row.get('frames',1)
        frames = []
        for n in sorted({0,count//2,count-1}):
            im.seek(n)
            frames.append(frame_rgb(im))
        return frames


class LayoutError(ValueError):
    """Try the next matching image, never truncate a line."""


def check_caption(lang,text):
    import unicodedata
    if not re.fullmatch('[a-z]{2,3}(-[a-z0-9]+)*',lang) or lang=='und' or not text.strip():
        raise ValueError('invalid locale or empty caption')
    if any(unicodedata.category(c) in ('Cc','Zl','Zp','Cf') for c in text):
        raise ValueError('single visible line required')
    if re.search('[\u0590-\u0fff]',text):
        from PIL import features
        if not features.check('raqm'):
            raise LayoutError('complex text shaping unavailable')


def font(size,lang='zh',text=''):
    code=lang.split('-')[0]
    if os.name=='nt':
        base=Path(os.environ['WINDIR'])/'Fonts'
        names={'zh':['msyhbd.ttc','msyh.ttc','simhei.ttf','simsun.ttc'],
               'ja':['YuGothB.ttc','meiryob.ttc','msgothic.ttc'],
               'ko':['malgunbd.ttf','malgun.ttf'],'hi':['NirmalaB.ttf'],'th':['tahomabd.ttf']}
        candidates=[(name,0) for name in names.get(code,[])+['arialbd.ttf','segoeuib.ttf','msyh.ttc','Nirmala.ttf']]
    else:
        base=FONTS
        primary={'zh':('Hiragino Sans GB.ttc',2),'ja':('ヒラギノ角ゴシック W7.ttc',0),
                 'ko':('AppleSDGothicNeo.ttc',6),'ar':('GeezaPro.ttc',0),'he':('SFHebrew.ttf',0),
                 'hi':('Kohinoor.ttc',0),'th':('ThonburiUI.ttc',0)}
        candidates=[primary.get(code,('HelveticaNeue.ttc',1)),('Supplemental/Arial Bold.ttf',0),
                    ('Supplemental/Arial Unicode.ttf',0),primary['zh']]
    for name,index in candidates:
        try:
            face=ImageFont.truetype(str(base/name),size,index=index)
        except OSError:
            continue
        missing=bytes(face.getmask('\U0010ffff'))
        if all(bytes(face.getmask(c))!=missing for c in set(text) if not c.isspace()):
            return face
    raise LayoutError('no font covers the caption')


def preview(groups):
    moving = any(len(g)>1 for g in groups)
    height = 160*len(groups) if moving else 218*((len(groups)+1)//2)
    sheet = Image.new('RGB',(480 if moving else 440,height), '#f5f4f0')
    draw = ImageDraw.Draw(sheet)
    for i,frames in enumerate(groups):
        x,y = (0,i*160) if moving else (i%2*220,i//2*218)
        w,h = (480//len(frames),160) if moving else (220,218)
        for j,img in enumerate(frames):
            img.thumbnail((w-12,h-12),Image.Resampling.LANCZOS)
            sheet.paste(img,(x+j*w+(w-img.width)//2,y+(h-img.height)//2))
        draw.ellipse((x+5,y+5,x+31,y+31),fill='#172122',outline='white')
        draw.text((x+18,y+18),str(i+1),anchor='mm',font=font(17),fill='white')
    return sheet


def line_pairs(text):
    # Break alphabetic scripts at word boundaries. Never split a combining sequence.
    import unicodedata
    cjk=re.compile(r'[ぁ-ヿ㐀-鿿豈-﫿]')
    for i in range(1,len(text)):
        a,b=text[i-1],text[i]
        if unicodedata.category(b).startswith('M') or b in '，。！？：、；,.!?;:」』）)]…ーゃゅょっャュョッ' or a in '（「『([':
            continue
        if not (a.isspace() or a in '，。！？：、；,!?;:—' or cjk.match(a) or cjk.match(b)):
            continue
        left,right=text[:i].strip(),text[i:].strip()
        if left and right:
            yield left,right


def text_layer(dimensions,text,lang,position,wrap=False):
    import math
    w,h=dimensions
    img=Image.new('RGBA',dimensions)
    draw=ImageDraw.Draw(img)
    minimum=max(8,math.ceil(.07*w))
    initial=int(min(w*.17,h*.18))
    margin=max(3,round(.045*h))
    # Bound the split search on malformed input.
    if wrap and len(text)>128:
        raise LayoutError('too long')
    groups=[[(text,)]]
    if wrap:
        pairs=list(line_pairs(text))
        pauses=[(a,b) for a,b in pairs if a[-1] in '，。！？：、；,!?;:—' and min(len(a),len(b))>=2]
        clauses=[(a,b) for a,b in pairs if re.match(r'都|再|就|却|还|又|才|已经|终于|可以|需要|[一-龥]到',b)
                 and min(len(a),len(b))>=len(text)*.35]
        groups.extend([pauses,clauses,pairs])
    for options in groups:
        if not options:
            continue
        count=len(options[0])
        for size in range(initial,minimum-1,-1):
            face=font(size,lang,text)
            stroke=max(1,round(size*.066))
            gap=round(.15*size) if count==2 else 0
            choices=[]
            for lines in options:
                boxes=[draw.textbbox((0,0),line,font=face,stroke_width=stroke) for line in lines]
                widths=[r-l for l,t,r,b in boxes]
                height=sum(b-t for l,t,r,b in boxes)+gap
                if max(widths)>.90*w or height>(.28 if count==1 else .40)*h:
                    continue
                score=(max(widths)-min(widths))/w
                if count==2:
                    if lines[0][-1] in '，。！？：、；,!?;:—':
                        score-=.32
                    if min(map(len,lines))==1:
                        score+=1
                choices.append((score,lines,boxes,height))
            if not choices:
                continue
            _,lines,boxes,height=min(choices)
            y=margin if position=='上' else h-margin-height
            for line,(l,t,r,b) in zip(lines,boxes):
                draw.text(((w-r-l)//2,y-t),line,font=face,fill='white',stroke_width=stroke,stroke_fill='#141217')
                y+=b-t+gap
            return img
    raise LayoutError('no readable fit')


def apply_layer(image,layer):
    result = image.resize(layer.size,Image.Resampling.LANCZOS)
    result.paste(layer,mask=layer.getchannel('A'))
    return result


def caption(image,text,lang,position,wrap=False):
    scale = min(2,560/image.width,600/image.height)
    size = tuple(round(n*scale) for n in image.size)
    return apply_layer(image,text_layer(size,text,lang,position,wrap))


def render_file(row,assets,personal,text,lang,stem,wrap=False):
    with source(row,assets,personal) as im:
        if row.get('frames',1)==1:
            path = stem.with_suffix('.png')
            caption(frame_rgb(im),text,lang,row['position'],wrap).save(path)
            return path
        # 动图不放大大画幅。小图留出短句空间，同一字层贯穿全片。
        scale = min(480/max(im.size),max(1,240/im.width))
        size = tuple(round(n*scale) for n in im.size)
        layer = text_layer(size,text,lang,row['position'],wrap)
        fmt = im.format
        options = {'loop':im.info['loop']} if 'loop' in im.info else {}
        if fmt=='WEBP':
            options.update(lossless=True,method=1)
        path = stem.with_suffix('.'+fmt.lower())
        frames,times = [],[]
        for n in range(im.n_frames):
            im.seek(n)
            frames.append(apply_layer(frame_rgb(im),layer))
            times.append(im.info.get('duration',0))
        frames[0].save(path,format=fmt,save_all=True,append_images=frames[1:],
                       duration=times,**options)
        return path
