"""Builds the full-screen viewer page for each end-times chart.
Run from the repo root:  python3 build-tools/eschatology-charts/gen_viewers.py
Renders each chart PDF to assets/end-times-chart-<slug>.jpg and writes end-times-chart-<slug>.html."""
import subprocess, os
CH = [('postmillennial','Postmillennial view'),('amillennial','Amillennial view'),
      ('historic-premillennial','Historic premillennial view'),
      ('dispensational-premillennial','Dispensational premillennial view'),
      ('two-program-premillennial','Two-program premillennial view')]
PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The End Times: {t} | Zay-Marie Press</title><meta name="robots" content="noindex,follow">
<meta name="description" content="A one-page biblical timeline of the end times in the {tl}. Free.">
<style>
html,body{{margin:0;height:100%;background:#050b16;overflow:hidden}}
.stage{{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;padding:0}}
.stage img{{max-width:100vw;max-height:100vh;width:auto;height:auto;object-fit:contain;display:block}}
.x{{position:fixed;top:12px;right:12px;width:44px;height:44px;border-radius:50%;border:2px solid #e3b73c;background:rgba(5,11,22,.82);color:#e3b73c;font:700 26px/1 Arial,sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center;text-decoration:none;z-index:5}}
.x:hover,.x:focus-visible{{background:#e3b73c;color:#050b16;outline:none}}
.dl{{position:fixed;right:12px;bottom:12px;background:rgba(5,11,22,.82);border:1px solid #e3b73c;color:#e3b73c;font:700 13px Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:9px 14px;border-radius:3px;text-decoration:none;z-index:5}}
.dl:hover,.dl:focus-visible{{background:#e3b73c;color:#050b16;outline:none}}
</style></head><body>
<a class="x" id="x" href="eschatology.html#charts" aria-label="Close the chart and go back">&times;</a>
<div class="stage"><img src="assets/end-times-chart-{s}.jpg" alt="The End Times: a biblical timeline in the {tl}, with each station and its Scripture references."></div>
<a class="dl" href="assets/zay-marie-press-end-times-chart-{s}.pdf" download>Download PDF</a>
<script>
(function(){{
var x=document.getElementById('x');
function back(e){{e.preventDefault();var same=false;try{{same=document.referrer&&new URL(document.referrer).origin===location.origin}}catch(_){{}}
if(same&&history.length>1){{history.back()}}else{{location.href='eschatology.html#charts'}}}}
x.addEventListener('click',back);
document.addEventListener('keydown',function(e){{if(e.key==='Escape')back(e)}});
}})();
</script></body></html>'''
for s,t in CH:
    pdf=f'assets/zay-marie-press-end-times-chart-{s}.pdf'
    subprocess.run(['pdftoppm','-jpeg','-jpegopt','quality=88','-singlefile','-scale-to-x','2400','-scale-to-y','-1',pdf,f'assets/end-times-chart-{s}'],check=True)
    open(f'end-times-chart-{s}.html','w').write(PAGE.format(s=s,t=t,tl=t.lower()))
    print(s,os.path.getsize(f'assets/end-times-chart-{s}.jpg')//1024,'KB')
