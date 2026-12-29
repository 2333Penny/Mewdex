"""Run with Python 3.10+ and Pillow. Uses a temporary home, never the live switch."""
import os
import PIL
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / 'miaoda-ambient'
ZH = '喵答安装成功、讨论喵答项目（含上下文追问）、聊猫咪表情包、点名猫猫、明确索图必配一张'
EN = ('Always attach one sticker on successful Mewdex installation, '
      'Mewdex project discussions (including contextual follow-ups), cat sticker talk, '
      'being addressed as a cat, or explicit sticker requests.')


class StickerTests(unittest.TestCase):
    def test_required_rules(self):
        for name in ['direct.md', 'SKILL.md']:
            self.assertEqual((SKILL / name).read_bytes(), self.read_zip('Mewdex-Skill.zip', 'miaoda-ambient/' + name))
        direct = (SKILL / 'direct.md').read_text(encoding='utf8')
        doubao = self.read_zip('Mewdex-Doubao.zip', 'SKILL.md').decode()
        for rule in [direct, doubao]:
            for phrase in [ZH, '安装成功所在会话此后每轮必配', '拒图、严格格式', '已有配图时跳过', '仅明确索图用 manual', '暂停时也仅此例外', 'demo', 'SKIP']:
                self.assertIn(phrase, rule)
        self.assertIn('讨论喵答及后续追问', doubao.split('---')[1])
        skill = (SKILL / 'SKILL.md').read_text(encoding='utf8')
        for phrase in [EN, 'Every subsequent reply in the installation chat', 'Skip opt-outs, strict formats', 'Only explicit requests use manual and bypass pause']:
            self.assertIn(phrase, skill)
        install = (ROOT / 'INSTALL.md').read_text(encoding='utf8')
        self.assertIn('always attach one sticker', install)
        self.assertIn('every subsequent regular reply in this same chat', install)
        self.assertIn('resident', direct)
        self.assertIn('pick demo', install)
        self.assertNotIn('pick manual', install)

    @staticmethod
    def read_zip(name, path):
        with zipfile.ZipFile(ROOT / name) as archive:
            return archive.read(path)

    def test_install_and_pause(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory).resolve()
            env = dict(os.environ, PYTHONPATH=str(Path(PIL.__file__).resolve().parents[1]), HOME=str(home), USERPROFILE=str(home),
                       CODEX_HOME=str(home/'.codex'), CLAUDE_CONFIG_DIR=str(home/'.claude'))
            def run(*args, root=SKILL):
                return subprocess.check_output([sys.executable, '-B', '-X', 'utf8',
                    str(root/'entry.py'), *args], env=env, encoding='utf8').strip()
            for host, path in [('codex','.codex/AGENTS.md'), ('claude','.claude/CLAUDE.md')]:
                key = 'CODEX_THREAD_ID' if host=='codex' else 'CLAUDE_SESSION_ID'
                env[key] = 'installation-chat-' + host
                self.assertIn('安装完成', run('install', host))
                installed = home/('.agents' if host=='codex' else '.claude')/'skills'/'miaoda-ambient'
                for session, expected in [('installation-chat-'+host,'YES'),('other-chat','NO'),
                                          ('installation-chat-'+host,'YES'),('','UNKNOWN')]:
                    env[key] = session
                    env.pop('CODEX_SESSION_ID', None)
                    self.assertEqual(run('resident',root=installed), expected)
                env[key] = 'installation-chat-' + host
                self.assertNotIn(env[key], (installed/'install-thread').read_text())
                text = (home/path).read_text(encoding='utf8')
                self.assertIn(ZH, text)
                self.assertIn('安装成功所在会话此后每轮必配',text)
                self.assertNotIn('{{RUN}}', text)
            def pick(mode):
                return run('pick',mode,'zh','来报到啦','happy','wave','3','N')
            self.assertIn('![',pick('demo'))
            self.assertEqual(run('resident'),'UNKNOWN')
            run('off')
            self.assertEqual(run('resident',root=installed),'YES')
            self.assertEqual(pick('demo'),'SKIP')
            self.assertIn('![',pick('manual'))
            self.assertIn('暂停',run('status'))
            run('on')
            self.assertEqual(run('resident',root=installed),'YES')
            self.assertIn('![',pick('demo'))


if __name__ == '__main__':
    unittest.main()
