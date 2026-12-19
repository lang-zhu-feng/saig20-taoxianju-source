from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,'art.py'],cwd=root,check=True)
def read(name):return (root/name).read_text(encoding='utf-8-sig')
(root/'菜单改价.html').write_text(read('editor.html').replace('<!--ART-->',read('源文件/菜单-鄱阳街过早.svg')),encoding='utf8')
items=sorted((root/'源文件').glob('*.svg'),key=lambda x:(x.stem[0].isdigit(),x.name))
links=''.join(f'<a href="源文件/{p.name}"><img src="源文件/{p.name}" alt="{p.stem}">{p.stem}</a>' for p in items)
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>陶仙居 · 过早物料</title>
<style>body{font:16px/1.6 "Microsoft Yahei",sans-serif;color:#60200d;background:#fff7e4;max-width:1180px;margin:auto;padding:4vw}h1{font:700 clamp(30px,4vw,62px) SimSun,serif;margin:0}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:28px;margin-top:25px}img{width:100%;display:block;margin-bottom:10px}a{color:#922414;text-underline-offset:4px}nav{display:flex;flex-wrap:wrap;gap:20px;font-weight:700}p{margin:12px 0 20px}</style><h1>陶仙居 · 汉口过早</h1><p>公开排版示例用程序绘制的配图替代门店实拍。点击任一画面查看可编辑 SVG。</p><nav><a href="菜单改价.html">改价与售罄管理</a><a href="小红书文案.txt">小红书文案</a><a href="大众点评商户介绍.txt">大众点评介绍</a></nav><main>'''+links+'</main></html>'
(root/'index.html').write_text(html,encoding='utf8')
