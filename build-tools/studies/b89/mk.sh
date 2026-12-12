set -e
cd "$(dirname "$0")"; mkdir -p out
export FONTCONFIG_FILE=$PWD/fc.conf
LO="soffice -env:UserInstallation=file:///tmp/lo_profile_s89 --headless --convert-to pdf --outdir out"
echo '{}' > toc.json
python3 build89.py content.txt toc.json out/p.docx && $LO out/p.docx >/dev/null 2>&1
python3 tocpass.py out/p.pdf >/dev/null
python3 build89.py content.txt toc.json out/p.docx && $LO out/p.docx >/dev/null 2>&1
cp toc.json toc1.json; python3 tocpass.py out/p.pdf >/dev/null
cmp -s toc.json toc1.json && echo "TOC stable" || echo "TOC CHANGED - rerun"
pdfinfo out/p.pdf | grep Pages
cat toc.json | tr -d '\n' ; echo
