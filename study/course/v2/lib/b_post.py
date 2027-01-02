"""v2 (agent B) post-build step for chapters 07-11. Usage: python3 b_post.py <chapter_dir> <out_name> <scratch_dir>
1. builds with build_chapter.js (unchanged), 2. renames to <out_name>, 3. adds the grey MARK-GENERAL tag on every slide whose
text carries '✱', 4. validates, 5. renders a contact sheet into <scratch_dir>."""
import sys, os, glob, subprocess, shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

COURSE = '/home/claude/trade-data/research/course'
SK = '/root/.claude/skills/synced/d7e40bb8-6ce7-4486-9e34-05278f5d2b93_dafb7652-fbbe-43be-ae4f-a15174d81e5c/pptx/scripts'
TAG = '✱ सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)'


def tag_general(path):
    prs = Presentation(path); n = 0
    for s in prs.slides:
        txt = ' '.join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        txt += ' '.join(c.text for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells)
        if '✱' not in txt: continue
        tb = s.shapes.add_textbox(Inches(7.9), Inches(6.72), Inches(4.85), Inches(0.3))
        tf = tb.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; r = p.add_run(); r.text = TAG
        r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0x8A, 0x94, 0xA6); r.font.name = 'Nirmala UI'
        from pptx.enum.text import PP_ALIGN; p.alignment = PP_ALIGN.RIGHT
        n += 1
    prs.save(path); return n


def main(chdir, out_name, scratch):
    chdir = os.path.abspath(chdir)
    r = subprocess.run(['node', 'build_chapter.js', os.path.relpath(chdir, COURSE)], cwd=COURSE, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-500:])
    built = [f for f in glob.glob(chdir + '/Ch*_MR.pptx') if not f.endswith('_v2_MR.pptx')]
    src = max(built, key=os.path.getmtime)
    dst = os.path.join(chdir, out_name)
    shutil.move(src, dst)
    print('tagged slides', tag_general(dst))
    v = subprocess.run(['python3', SK + '/office/validate.py', dst], capture_output=True, text=True)
    print('validate:', (v.stdout + v.stderr).strip()[-300:])
    os.makedirs(scratch, exist_ok=True)
    for f in glob.glob(scratch + '/*'): os.remove(f)
    subprocess.run(['python3', SK + '/office/soffice.py', '--headless', '--convert-to', 'pdf', dst], capture_output=True, cwd=scratch)
    pdf = glob.glob(scratch + '/*.pdf')[0]
    subprocess.run(['pdftoppm', '-jpeg', '-r', '50', pdf, scratch + '/s'])
    from PIL import Image
    fs = sorted(glob.glob(scratch + '/s-*.jpg')); print('slides', len(fs))
    for k in range(0, len(fs), 12):
        ims = [Image.open(f) for f in fs[k:k + 12]]; w, h = ims[0].size
        S = Image.new('RGB', (w * 3, h * ((len(ims) + 2) // 3)), 'white')
        for j, im in enumerate(ims): S.paste(im, ((j % 3) * w, (j // 3) * h))
        S.save(f'{scratch}/cs{k // 12}.jpg', quality=85)


if __name__ == '__main__':
    main(*sys.argv[1:4])
