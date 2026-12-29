"""External RC, local user only. No network calls after setup."""
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
HOME = Path.home().resolve()
BASE = HOME/'.mewdex'
NAME = 'miaoda-ambient'
FULL = (ROOT/'SOURCES.csv').is_file()
REVIEW = FULL and not (ROOT/'VERSION').is_file()
EDITION = 'review94' if REVIEW else ((ROOT/'VERSION').read_text().strip() if FULL else 'rc1')
if EDITION not in ('review94','rc1','rc2','rc3','rc4','rc5'):
    raise SystemExit('Unknown build')
sys.path.insert(0, str(ROOT))
import ambient

CLAUDE = Path(os.getenv('CLAUDE_CONFIG_DIR') or HOME/'.claude').expanduser()
CODEX = Path(os.getenv('CODEX_HOME') or HOME/'.codex').expanduser()
HOSTS = {
    'codex': (HOME/'.agents/skills', CODEX/'AGENTS.md'),
    'claude': (CLAUDE/'skills', CLAUDE/'CLAUDE.md'),
    'qwen': (HOME/'.qwenworkcn/skills', None),
}
IMPORT = {'doubao':'豆包工作', 'workbuddy':'WorkBuddy'}
MARK = b'<!-- miaoda-ambient:'


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def verify():
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf8'))
    for name, expected in manifest.items():
        path = ROOT/name
        require(path.resolve().is_relative_to(ROOT) and path.is_file() and
                hashlib.sha256(path.read_bytes()).hexdigest()==expected, '文件不完整 '+name)
    from picture import load_image,caption
    rows = ambient.read(ambient.ASSETS/'index.json')
    count=94 if FULL else 3
    require(len({r['sha'] for r in rows})==len({r['id'] for r in rows})==len(rows)==count,'图库不完整')
    moving={r['id']:r['frames'] for r in rows if r['frames']>1}
    motion=ambient.read(ROOT/'motion.json')
    require(len(moving)==(27 if FULL else 0) and moving.keys()==motion.keys() and
            all(0<=motion[k][0]<n and motion[k][1].strip() for k,n in moving.items()),'动图代表帧不完整')
    ambient.annotations(rows)
    for row in rows:
        load_image(row,ambient.ASSETS,None)
    caption(load_image(rows[0],ambient.ASSETS,None),'Hi','en',rows[0]['position'])
    print(f'OK · {count} images')
    return manifest


def detect():
    found=[]
    for host,(folder,rule) in HOSTS.items():
        if (rule.parent if rule else folder.parent).is_dir() or shutil.which(
                {'qwen':'qwenwork'}.get(host,host)):
            found.append(host)
    for key,app in [('doubao','DoubaoWork'),('workbuddy','WorkBuddy')]:
        if any((base/app).is_dir() for base in
               [HOME/'Library/Application Support',Path(os.getenv('APPDATA') or HOME)]) or (
               Path('/Applications')/(app+'.app')).exists() or (HOME/('.'+key)).is_dir():
            found.append(key)
    return found


def block(host):
    if host=='codex' and EDITION=='rc4':
        return (ROOT/'hook-instructions.md').read_bytes()
    prefix = '.agents' if host=='codex' else '.claude'
    if os.name=='nt':
        command = f'& "$HOME/{prefix}/skills/{NAME}/run.ps1"'
    else:
        command = f'sh ~/{prefix}/skills/{NAME}/run'
    if EDITION=='rc5':
        if host=='claude' and CLAUDE!=HOME/'.claude':
            import shlex
            folder=CLAUDE/'skills'/NAME
            command=("& '"+str(folder/'run.ps1').replace("'","''")+"'") if os.name=='nt' else 'sh '+shlex.quote(str(folder/'run'))
        return (ROOT/'direct.md').read_bytes().replace(b'{{RUN}}',command.encode())
    if host=='claude' and CLAUDE!=HOME/'.claude':
        command='按 miaoda-ambient 的实际目录调用启动脚本'
    return (f'\n<!-- miaoda-ambient:begin -->\nMewdex/喵答 install, talk, cat stickers or controls: read miaoda-ambient. '
            f'Casual: {command} gate TYPE (fun/chat/done/work), read on HIT. '
            'Skip opt-outs, strict formats, jobs, dedicated chats.\n<!-- miaoda-ambient:end -->\n').encode()


def session_id(host):
    if host=='codex':
        return os.getenv('CODEX_THREAD_ID') or os.getenv('CODEX_SESSION_ID')
    if host=='claude':
        return os.getenv('CLAUDE_SESSION_ID')


def manage(action,host):
    if not host:
        found=detect()
        require(len(found)==1,'请指定一个客户端，检测到 '+(', '.join(found) or '无')+
                '。可选 codex / claude / qwen / doubao / workbuddy')
        host=found[0]
    require(host in HOSTS or host in IMPORT,'未知客户端')
    install=action=='install'
    if install:
        manifest=verify()
    if host in IMPORT and REVIEW:
        print(IMPORT[host]+' 待审版仅供本地测试，请勿上传。未改动客户端。')
        return
    doubao = host == "doubao" and EDITION == "rc5"
    if host in IMPORT and not doubao:
        print(IMPORT[host]+' 请在技能页'+(('导入 Mewdex-Skill.zip 并启用' if EDITION=='rc5' else '导入原 ZIP 并启用') if install else '移除喵答')+'，本次未改动客户端。')
        return
    folder,rule=(BASE/'doubao',None) if doubao else HOSTS[host]
    target=folder/NAME
    for path in [target,rule] if rule else [target]:
        require(path.is_absolute() and path.resolve()==path and path.is_relative_to(HOME),
                '仅支持用户主目录内的非链接路径')
    edition=EDITION+'-'+host
    manual_only=False
    if host=='codex':
        override=CODEX/'AGENTS.override.md'
        if install:
            manual_only=override.is_file() and bool(override.read_bytes().strip())
        else:
            manual_only=(target/'edition').is_file() and (target/'edition').read_bytes()==(edition+'-manual').encode()
        if manual_only:
            rule=None
            edition+='-manual'
    old=rule.read_bytes() if rule and rule.exists() else b''
    section=block(host) if rule else b''
    if install:
        require(not target.exists() and MARK not in old,'已有喵答，保留原配置并停止')
        hooks=CODEX/'hooks.json'
        if host=='codex':
            require(not hooks.exists() or NAME.encode() not in hooks.read_bytes(),'检测到旧喵答 Hook')
        new=old+section
    else:
        require((target/'edition').is_file() and (target/'edition').read_bytes()==edition.encode(),
                '未找到本版安装')
        require(not rule or old.count(MARK)==2 and old.count(section)==1,'指令被修改，保留原配置')
        new=old.replace(section,b'',1) if rule else old
    folder.mkdir(parents=True,exist_ok=True)
    backup=Path(tempfile.mkdtemp(dir=BASE,prefix=host+'-'))
    stage=backup/NAME
    use_hook=host=='codex' and not manual_only and EDITION=='rc4'
    if use_hook:
        import codex_hook
        commit_hook=codex_hook.prepare(CODEX/'hooks.json',target,install,backup)
    if install:
        stage.mkdir()
        for name in [*manifest,'manifest.json']:
            (stage/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/name,stage/name)
        (stage/'edition').write_bytes(edition.encode())
        sid = session_id(host)
        if EDITION=='rc5' and sid:
            (stage/'install-thread').write_text(hashlib.sha256(sid.encode()).hexdigest(), encoding='ascii')
        if use_hook:
            cache=BASE/('cache-'+EDITION)
            cache.mkdir(mode=0o700,exist_ok=True)
            if cache.is_symlink() or cache.resolve()!=cache:
                raise ValueError('请检查缓存目录')
            cfg=dict(cache=str(cache),dedicated=[])
            sid=os.getenv('CODEX_THREAD_ID') or os.getenv('CODEX_SESSION_ID')
            if sid:
                cfg['install_thread']=hashlib.sha256(sid.encode()).hexdigest()
            (stage/'local.json').write_text(json.dumps(cfg),encoding='utf8')
            (stage/'SKILL.md').write_bytes((stage/'hook-skill.md').read_bytes())
    if rule:
        rule.parent.mkdir(parents=True,exist_ok=True)
        (backup/'before.md').write_bytes(old)
        temp=rule.with_name('.mewdex-'+secrets.token_hex(8))
        with temp.open('xb') as f:
            f.write(new)
        if rule.exists():
            shutil.copymode(rule,temp)
    src,dest=(stage,target) if install else (target,stage)
    require(not dest.exists(),'目标已存在')
    src.rename(dest)
    try:
        if rule:
            require((rule.read_bytes() if rule.exists() else b'')==old,'配置发生变化')
            temp.replace(rule)
        if use_hook:
            try:
                commit_hook()
            except BaseException:
                rule.write_bytes(old)
                raise
    except BaseException:
        dest.rename(src)
        raise
    if use_hook and install:
        from trust import GUIDE
        (cache/'awaiting-trust').touch()
        print('Codex 安装完成。'+GUIDE)
        return
    if doubao:
        print('本机图库和制图工具已就绪。请在豆包工作 → 插件 · 技能 → 添加 → 上传技能，选择 Mewdex-Doubao.zip。尚未导入。' if install else '本机制图工具已移至备份，请在豆包工作中移除喵答。')
        return
    if install and manual_only:
        print('Codex · AGENTS.override.md 已生效。仅安装技能，未启用全局配图，未修改指令。本安装会话请按技能规则每轮配图。 Manual only.')
        return
    if install and EDITION=='rc5':
        print(host, '安装完成。本安装会话从确认起每轮正常回复必配一张猫图，遵守暂停、拒图及格式要求。',backup)
        return
    print(host, '安装完成，请新开聊天试猫' if install else '已移至备份',backup)


def main(args):
    os.umask(0o077)
    BASE.mkdir(mode=0o700,exist_ok=True)
    require(BASE.resolve()==BASE,'运行目录不能为链接')
    if not args or args==['check']:
        verify()
        print('本机检测',', '.join(detect()) or '无')
        return
    if args[0] in ('install','remove'):
        require(len(args)<=2,'一次指定一个客户端')
        with ambient.exclusive(BASE/'install.lock'):
            manage(args[0],args[1] if len(args)==2 else None)
        return
    if EDITION=='rc5' and args==['resident']:
        marker=ROOT/'install-thread'
        if not marker.is_file():
            print('UNKNOWN')
            return
        host=(ROOT/'edition').read_text(encoding='ascii').split('-')[1]
        sid=session_id(host)
        if not sid:
            print('UNKNOWN')
            return
        print(ambient.run('resident',cfg={'install_thread':marker.read_text(encoding='ascii')},sid=sid))
        return
    if EDITION=='rc5' and args[0] not in ('status','on','off','pick'):
        print('SKIP')
        return
    if args==['trust'] and EDITION=='rc4':
        from trust import report
        report()
        return
    # Prefer a host thread. Without one, carry a random receipt between calls.
    native=os.getenv('CODEX_THREAD_ID') or os.getenv('CODEX_SESSION_ID') or os.getenv('CLAUDE_SESSION_ID')
    sid=None
    if args[0]=='--session':
        _,sid,*args=args
    sid=native or sid or secrets.token_hex(12)
    cache=BASE/('cache-'+EDITION)
    cfg=dict(cache=str(cache),dedicated=[],label='本机跨端版')
    result=ambient.run(*args,cfg=cfg,sid=sid)
    if result:
        print(result)
        if not native and result=='HIT':
            print('--session',sid)


if __name__=='__main__':
    try:
        main(sys.argv[1:])
    except Exception as e:
        if sys.argv[1:2] in (['check'],['install'],['remove']) or len(sys.argv)==1:
            sys.exit(str(e))
        print('SKIP')
