"""全局低频配图。只接收模型提供的场景、短句和演法。"""
import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import sys
import time
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'scripts'))
ASSETS = ROOT/'assets'
AUTO_RATE = 40
TICKET_TTL = 24*60*60
AUTO_MODES = ('auto','fun','chat','done','work')  # Accept older gate commands.


@contextlib.contextmanager
def exclusive(path):
    with path.open('a+b') as lock:
        if os.name=='nt':
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(),msvcrt.LK_LOCK,1)
        else:
            import fcntl
            fcntl.flock(lock,fcntl.LOCK_EX)
        yield  # 关闭文件时释放两种锁


def read(path, default=None):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else default


def save(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False),encoding='utf-8')
    tmp.replace(path)


def check(data, mode, label='Skill + AGENTS.md'):
    with exclusive(data/'lock'):
        path = data/'state.json'
        state = read(path, {'on':True,'recent':[], 'generation':0})
        if mode in ('on','off','status'):
            if mode != 'status':
                state.update(on=mode=='on', generation=state['generation']+1)
                save(path,state)
            print('喵答 · 全局配图已'+('开启' if state['on'] else '暂停')+f'（{label}）')
            return
        if mode == 'manual':
            return mode
        if not state['on']:
            return
        if mode in ('validate','demo'):
            return state['generation']
        if mode in AUTO_MODES and secrets.randbelow(100)<AUTO_RATE:
            return state['generation']


def annotations(rows):
    import csv
    with (ROOT/'acting.tsv').open(encoding='utf-8') as f:
        items=list(csv.DictReader(f,delimiter='\t'))
    tags={a['id']:a for a in items}
    if len(items)!=len(rows) or len(tags)!=len(rows) or tags.keys()!={r['id'] for r in rows}:
        raise ValueError('标签与图库不一致')
    for a in items:
        if not all(a.values()) or not 1<=int(a['intensity'])<=5 or not set(a['fit'])<=set('NECA'):
            raise ValueError('标注不完整')
    return tags


# Use words for visible features. Never translate, embed or send the caption.
ALIAS = {}
for group in (
    'happy joyful glad cheerful delighted pleased', 'sad upset hurt tearful sorrowful',
    'curious interested inquisitive', 'focused serious attentive thoughtful analytical',
    'guilty ashamed sheepish apologetic remorseful','shy bashful embarrassed',
    'tired exhausted sleepy weary fatigued lazy drained burnt_out worn_out', 'excited thrilled ecstatic excitedly',
    'alert wary cautious vigilant', 'eager hopeful expectant waiting patient',
    'stressed overwhelmed frustrated panic panicked', 'skeptical doubtful suspicious dubious unconvinced unimpressed',
    'shocked surprised stunned amazed startled', 'angry annoyed mad irritated grumpy',
    'helpless confused puzzled baffled bewildered', 'smug proud confident',
    'collapse flop fall faint lie_down lying_down sprawl slump', 'raise_paw raise_paws paw_up hand_up raise_hand volunteer paw_raise',
    'turn_back turn_head head_turn look_back double_take', 'head_tilt tilt_head tilt',
    'glasses spectacles wear_glasses adjust_glasses', 'sit seated sit_still sitting fold_paws',
    'tear tears watery_eyes cry crying teary', 'side_eye side_glance sideeye glance',
    'peek peeking peek_out peer peek_in', 'smile grin smiling', 'laugh laughing chuckle',
    'hold_head head_in_paws facepalm', 'point pointing raised_finger point_up',
    'stare look glare scrutinize inspect', 'jump bounce jumping', 'gasp open_mouth',
    'blank deadpan expressionless neutral', 'shy bashful blushing', 'angry mad furious',
    'pout pouting sulk', 'wave waving', 'hide hiding', 'hug cuddle', 'scream yell shout',
):
    words=set(group.split())
    for word in words:
        ALIAS.setdefault(word,set()).update(words)


def rank(rows,tags,recent,text,mood,action,level,style='A'):
    level=int(level)
    if style not in ('N','E','C','A') or not 1<=level<=5:
        raise ValueError('invalid intent')
    def query(s):
        return set(re.findall('[a-z]+(?:_[a-z]+)*',s.lower().replace('-','_')))
    def match(q,keys):
        if q & keys:
            return 1
        if any(ALIAS.get(t,set()) & keys for t in q):
            return .72
        return 0
    m,a=query(mood),query(action)
    groups={r.get('group') for r in rows if r['id'] in recent[-3:]}-{None,''}
    scored=[]
    for row in rows:
        key=row['id']
        if key in recent[-1:]:
            continue
        tag=tags[key]
        feelings=query(tag['mood'])
        poses=query(tag['action'])
        details=query(tag['detail']+' '+tag['intent'])
        mf=match(m,feelings)
        af=max(match(a,poses),.8*match(a,details))
        if not af and not mf:
            continue
        strength=int(tag['intensity'])
        score=6*mf+7*af+.8*match(m,details)-.85*abs(strength-level)
        if style!='A':
            score+=2 if style in tag['fit'] else -1
        if style=='E':
            score+=.45*strength
        if style=='C':
            # Only the requested visual controls polarity. No literal keyword bonus.
            if not mf and af<1:
                continue
        elif any(len(t)>1 and t in text for t in row['tags']):
            score+=1
        if row.get('group') in groups:
            score-=2
        if key in recent:
            score-=4 if key in recent[-4:] else 1.5
        if score>0:
            scored.append((score,row))
    scored.sort(key=lambda p:-p[0])
    return [r for _,r in scored]


def receipt(turn_id):
    return hashlib.sha256(turn_id.encode()).hexdigest()[:12] if turn_id else ''


def record(folder, result):
    # Per-session folder is already hashed. Never record prompts or captions.
    path=folder/'events.json'
    try:
        events=read(path,[])
        save(path,events[-199:]+[[int(time.time()),result]])
    except (OSError,ValueError,TypeError,KeyError):
        pass


def run(cmd,*args,cfg=None,sid=None,turn_id=None):
    if cfg is None:
        cfg = read(ROOT/'local.json')
    if cmd=='resident' and not args:
        sid = sid or os.getenv('CODEX_THREAD_ID') or os.getenv('CODEX_SESSION_ID')
        bound = cfg.get('install_thread')
        if not sid or not bound:
            return 'UNKNOWN'
        return 'YES' if hashlib.sha256(sid.encode()).hexdigest()==bound else 'NO'
    data = Path(cfg['cache'])
    data.mkdir(mode=0o700,exist_ok=True)
    if data.is_symlink() or (os.name=='nt' and os.path.isjunction(data)) or (
            os.name!='nt' and (data.stat().st_uid!=os.getuid() or data.stat().st_mode & 0o077)):
        raise ValueError()
    if cmd=='trust' and not args and (ROOT/'trust.py').is_file():
        sys.path.insert(0,str(ROOT))
        from trust import report
        return report()
    if cmd in ('on','off','status') and not args:
        return check(data,cmd,cfg.get('label','Skill + AGENTS.md'))
    sid = sid or os.getenv('CODEX_THREAD_ID') or os.getenv('CODEX_SESSION_ID') or ''
    if not sid and cmd=='pick' and args[:1]==('manual',):
        sid=secrets.token_hex(12)
    if not re.fullmatch('[a-zA-Z0-9-]{8,100}',sid):
        raise ValueError()
    key = hashlib.sha256(sid.encode()).hexdigest()
    if key in cfg['dedicated'] or (Path.home()/'Library/Application Support/Miaoda'/sid/'state.json').exists():
        return 'SKIP'
    folder = data/key
    folder.mkdir(exist_ok=True)
    if folder.resolve()!=folder.absolute():
        raise ValueError()
    path = folder/'turn.json'
    with exclusive(folder/'lock'):
        turn = read(path,{})
        recent = turn.get('recent',[])
        token=receipt(turn_id)
        def skip(reason):
            record(folder,reason)
            return 'SKIP'
        if cmd=='gate' and len(args)==1:
            mode=args[0]
            if mode in ('manual','demo','cancel'):
                save(path,dict(recent=recent,token=token))
                if mode=='cancel':
                    return 'SKIP'
                return 'HIT' if check(data,mode) is not None else 'SKIP'
            if mode in AUTO_MODES:
                if token and token==turn.get('token'):
                    return 'SKIP'  # A follow-up must not redraw or consume the original.
                generation=check(data,mode)
                save(path,dict(recent=recent,token=token,gate=generation,time=time.time()))
                record(folder,'HIT' if generation is not None else 'MISS' if check(data,'validate') is not None else 'PAUSED')
                return 'HIT' if generation is not None else 'SKIP'
        if cmd!='pick' or len(args) not in (6,7):
            return skip('INVALID_ARGUMENTS')
        mode,lang,text,*terms=args
        mode,_,ticket=mode.partition('@')
        if mode=='auto':
            if ticket!=turn.get('token',''):
                return skip('WRONG_TURN')
            generation=turn.get('gate')
            if generation is None:
                return skip('NO_TICKET')
            save(path,dict(recent=recent,token=ticket))
            if not 0<=time.time()-turn.get('time',0)<TICKET_TTL:
                return skip('EXPIRED')
        elif mode in ('manual','demo'):
            generation=check(data,mode)
        else:
            return skip('INVALID_ARGUMENTS')
        if generation is None or (mode!='manual' and check(data,'validate')!=generation):
            return skip('PAUSED_OR_RESET')
        try:
            result,row=make_sticker(data,cfg,mode,lang,text,terms,recent,folder)
        except (ValueError,TypeError):
            return skip('INVALID_ARGUMENTS')
        except Exception:
            return skip('RENDER_ERROR')
        if result is None:
            return skip('NO_MATCH')
        if mode!='manual' and check(data,'validate')!=generation:
            return skip('PAUSED_OR_RESET')
        save(path,dict(recent=(recent+[row['id']])[-10:],token=turn.get('token','')))
        record(folder,'SUCCESS')
        return result


def make_sticker(data,cfg,mode,lang,text,terms,recent,folder):
    from picture import check_caption,render_file,LayoutError,source
    import unicodedata
    lang=lang.lower().replace('_','-')
    text=unicodedata.normalize('NFC',text.strip())
    rows=read(ASSETS/'index.json')
    tags=annotations(rows)
    picks=rank(rows,tags,recent,text,*terms)
    if not picks and mode in ('manual','demo'):
        picks=rank(rows,tags,[],text,*terms) or rank(rows,tags,recent,'','curious','peek',2)
    if not picks:
        return None,None
    # A chat references the output by path long after temporary state expires.
    output=data
    for directory in cfg.get('outputs',[]):
        candidate=Path(directory)
        if (candidate.is_absolute() and candidate.resolve()==candidate and
                candidate.is_dir() and os.access(candidate,os.W_OK)):
            output=candidate
            break
    stem=output/secrets.token_hex(12)
    try:
        if not text.strip():
            raise LayoutError('uncaptioned sticker requested')
        check_caption(lang,text)
        for row in picks[:5]:
            try:
                out=render_file(row,ASSETS,None,text,lang,stem,wrap=True)
                break
            except LayoutError as exc:
                failure=exc
        else:
            raise failure
        alt=re.sub(r'[\[\]\\]','',text)
    except LayoutError as exc:
        reason='FONT_UNAVAILABLE' if 'font' in str(exc) or 'shaping' in str(exc) else 'TOO_LONG' if text else 'EMPTY'
        record(folder,reason)
        # Keep the original animation when the requested line cannot fit.
        row=picks[0]
        with source(row,ASSETS,None) as im:
            out=stem.with_suffix('.'+im.format.lower().replace('jpeg','jpg'))
            out.write_bytes((ASSETS/row['sha']).read_bytes())
        alt='🐱'
        record(folder,'UNLETTERED')
    return f"![{alt}]({quote(out.as_posix(),safe='/:')})",row


if __name__=='__main__':
    os.umask(0o077)
    try:
        result = run(*sys.argv[1:])
        if result:
            print(result)
    except Exception:
        print('SKIP')
