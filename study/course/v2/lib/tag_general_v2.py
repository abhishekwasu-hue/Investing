"""Adds the small grey MARK-GENERAL tag to slides whose content.json entry has "general_tag": "<point>".
usage: tag_general.py <chapter_dir> <pptx>"""
import sys, json, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
d, f = sys.argv[1], sys.argv[2]
R = json.load(open(os.path.join(d, 'content.json')))
S = R['slides'] if isinstance(R, dict) else R
want = [(s['title_mr'] + (' · तक्ता' if s.get('general_tag_table') else ''), s['general_tag']) for s in S if s.get('general_tag')]
p = Presentation(f); done = 0
for title, tag in want:
    for sl in p.slides:
        ph = [sh for sh in sl.shapes if sh.is_placeholder and sh.has_text_frame]
        if ph and ph[0].text_frame.text.strip() == title.strip():
            tb = sl.shapes.add_textbox(Inches(5.2), Inches(6.78), Inches(7.5), Inches(0.26))
            tf = tb.text_frame; tf.word_wrap = True
            r = tf.paragraphs[0].add_run(); r.text = 'सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची): ' + tag
            r.font.size = Pt(9.5); r.font.italic = True; r.font.color.rgb = RGBColor(0x8A, 0x94, 0xA6); r.font.name = 'Nirmala UI'
            tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor(0xF2, 0xF5, 0xF9)
            from pptx.enum.text import PP_ALIGN
            tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
            done += 1; break
    else:
        print('TAG: slide not found', title)
p.save(f); print('general tags added:', done, 'of', len(want))
