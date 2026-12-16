import subprocess,sys
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf=out.pdf','file:///home/claude/work/build/index.html'],check=True,capture_output=True)
