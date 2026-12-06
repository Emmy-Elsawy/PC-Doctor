"""Generate PC Doctor presentation.pptx using the app's UI design tokens."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
import copy

# --- UI design tokens (Python/ui/styles.py, light theme) ---
BG       = RGBColor(0xF3, 0xF5, 0xF9)
SURFACE  = RGBColor(0xFF, 0xFF, 0xFF)
MUTED_BG = RGBColor(0xF7, 0xF8, 0xFC)
TEXT     = RGBColor(0x18, 0x22, 0x35)
SEC      = RGBColor(0x52, 0x60, 0x78)
MUTED    = RGBColor(0x68, 0x75, 0x8A)
ACCENT   = RGBColor(0x28, 0x55, 0xC5)
ACC_HOV  = RGBColor(0x1D, 0x43, 0xA3)
ACC_SFT  = RGBColor(0xE9, 0xF0, 0xFF)
ACC_BRD  = RGBColor(0xB9, 0xC9, 0xEF)
BORDER   = RGBColor(0xDC, 0xE2, 0xEC)
POS_BG   = RGBColor(0xE5, 0xF4, 0xEC); POS_TX = RGBColor(0x14, 0x7A, 0x55)
WARN_BG  = RGBColor(0xFF, 0xF2, 0xD7); WARN_TX = RGBColor(0x98, 0x62, 0x0C)
ERR_BG   = RGBColor(0xFB, 0xE9, 0xE9); ERR_TX  = RGBColor(0xB9, 0x38, 0x38)
NEU_BG   = RGBColor(0xF0, 0xF2, 0xF6); NEU_TX  = RGBColor(0x52, 0x60, 0x78)
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)

SW, SH = Inches(13.333), Inches(7.5)
prs = Presentation()
prs.slide_width, prs.slide_height = SW, SH
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def box(slide, x, y, w, h, fill=None, line=None, line_w=0.75, radius=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        x, y, w, h)
    if radius:
        try:
            shp.adjustments[0] = 0.12
        except Exception:
            pass
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line; shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    return shp


def txt(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
        space_after=4):
    """runs: list of paragraphs; each paragraph = list of (text, size, color, bold)"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        for text, size, color, bold in para:
            r = p.add_run(); r.text = text
            f = r.font; f.size = Pt(size); f.color.rgb = color; f.bold = bold
            f.name = "Segoe UI"
    return tb


def chip(slide, x, y, w, text, fill, color, h=Inches(0.34)):
    c = box(slide, x, y, w, h, fill=fill, line=None, radius=True)
    tf = c.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.12); tf.margin_right = Inches(0.12)
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    r.font.size = Pt(11); r.font.bold = True; r.font.color.rgb = color
    r.font.name = "Segoe UI"
    return c


def header(slide, eyebrow, title, subtitle=None):
    chip(slide, Inches(0.55), Inches(0.42), Inches(2.1), eyebrow, ACC_SFT, ACCENT)
    txt(slide, Inches(0.55), Inches(0.95), Inches(12.2), Inches(0.9),
        [[(title, 30, TEXT, True)]])
    if subtitle:
        txt(slide, Inches(0.55), Inches(1.75), Inches(12.0), Inches(0.5),
            [[(subtitle, 14, SEC, False)]])
    # top accent bar
    box(slide, 0, 0, SW, Inches(0.09), fill=ACCENT)


def bullets(slide, x, y, w, h, items, size=15, gap=10, glyph=ACCENT,
            item_color=SEC, lead_color=TEXT):
    """items: list of (bold_lead, rest) or plain strings"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    first = True
    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap)
        # bullet glyph
        r = p.add_run(); r.text = "▪  "; r.font.size = Pt(size)
        r.font.color.rgb = glyph; r.font.bold = True; r.font.name = "Segoe UI"
        if isinstance(item, tuple):
            lead, rest = item
            r = p.add_run(); r.text = lead; r.font.size = Pt(size)
            r.font.bold = True; r.font.color.rgb = lead_color; r.font.name = "Segoe UI"
            r = p.add_run(); r.text = rest; r.font.size = Pt(size)
            r.font.color.rgb = item_color; r.font.name = "Segoe UI"
        else:
            r = p.add_run(); r.text = item; r.font.size = Pt(size)
            r.font.color.rgb = item_color; r.font.name = "Segoe UI"
    return tb


def card(slide, x, y, w, h, title, body_lines, accent=ACCENT,
         title_color=None, fill=SURFACE):
    box(slide, x, y, w, h, fill=fill, line=BORDER, radius=True)
    box(slide, x, y, Inches(0.09), h, fill=accent)
    inner_x = x + Inches(0.28)
    txt(slide, inner_x, y + Inches(0.18), w - Inches(0.5), Inches(0.45),
        [[(title, 15, title_color or TEXT, True)]])
    lines = []
    for ln in body_lines:
        # paragraph spec: str | (text, bold) | [(text, bold), ...]
        if isinstance(ln, str):
            runs = [(ln, False)]
        elif isinstance(ln, tuple):
            runs = [ln]
        else:
            runs = ln
        para = [(t, 12.5, SEC if not b else TEXT, b) for t, b in runs]
        lines.append(para)
    txt(slide, inner_x, y + Inches(0.68), w - Inches(0.55), h - Inches(0.85),
        lines, space_after=6)


def new_slide():
    s = prs.slides.add_slide(BLANK)
    set_bg(s, BG)
    return s


# ============ Slide 1 — Title ============
s = new_slide()
box(s, 0, 0, SW, SH, fill=ACCENT)
box(s, Inches(0.9), Inches(0.9), Inches(1.1), Inches(0.09), fill=WHITE)
txt(s, Inches(0.9), Inches(1.5), Inches(11.5), Inches(1.6),
    [[("PC DOCTOR", 54, WHITE, True)]])
txt(s, Inches(0.9), Inches(2.9), Inches(11.5), Inches(0.7),
    [[("Computer Troubleshooting Expert System", 24, RGBColor(0xC9,0xD6,0xF2), False)]])
txt(s, Inches(0.9), Inches(4.3), Inches(11.5), Inches(1.4),
    [[("Two independent implementations  ·  one frozen knowledge spec", 16, WHITE, False)],
     [("Prolog (SWI-Prolog)  +  Python (Streamlit)", 16, WHITE, False)]],
    space_after=8)
chip(s, Inches(0.9), Inches(5.9), Inches(2.6), "Gate 4: 32/32 EQUIVALENT", WHITE, ACCENT)

# ============ Slide 2 — Problem & Goal ============
s = new_slide()
header(s, "OVERVIEW", "Problem & Goal",
       "Helping non-technical users diagnose PC problems safely")
card(s, Inches(0.55), Inches(2.5), Inches(5.9), Inches(2.6),
     "The problem", [
        "Users experience computer problems but lack the technical",
        "knowledge to identify causes or fixes.",
        "Trial-and-error troubleshooting wastes time and can cause",
        "further damage.",
     ])
card(s, Inches(6.85), Inches(2.5), Inches(5.95), Inches(2.6),
     "The goal", [
        "An interactive expert system that asks about symptoms",
        "and returns possible causes with explanations and",
        "recommended solutions.",
        "Diagnoses are possibilities — never confirmed failures.",
     ], accent=POS_TX)
card(s, Inches(0.55), Inches(5.35), Inches(12.25), Inches(1.5),
     "Non-negotiable principle",
     [[("No confidence percentages. ", True),
       ("The system reports matching rules and supporting evidence — full transparency, honest uncertainty.", False)]],
     accent=WARN_TX, fill=WARN_BG, title_color=WARN_TX)

# ============ Slide 3 — Knowledge spec ============
s = new_slide()
header(s, "FROZEN AT GATE 0", "Knowledge Specification",
       "One spec, mirrored identically in both implementations")
stats = [("22", "Symptoms (S01–S22)"), ("20", "Causes (C01–C20)"),
         ("20", "Diagnostic rules"), ("20", "Solutions"), ("5", "Categories")]
x = Inches(0.55)
for num, lab in stats:
    card(s, x, Inches(2.5), Inches(2.35), Inches(1.7), "", [], fill=SURFACE)
    # remove empty title spacing by overlaying
    txt(s, x + Inches(0.2), Inches(2.75), Inches(2.0), Inches(0.8),
        [[(num, 34, ACCENT, True)]])
    txt(s, x + Inches(0.2), Inches(3.55), Inches(2.0), Inches(0.6),
        [[(lab, 12, SEC, False)]])
    x += Inches(2.48)
cats = ["Overheating", "Power", "Startup", "Performance", "Network"]
cx = Inches(0.55)
for c in cats:
    chip(s, cx, Inches(4.5), Inches(2.35), c.upper(), ACC_SFT, ACCENT)
    cx += Inches(2.48)
bullets(s, Inches(0.55), Inches(5.35), Inches(12.2), Inches(1.8), [
    ("Three answer states: ", "yes / no / unknown — missing or invalid answers normalize to unknown."),
    ("unknown never satisfies a condition; ", "negative conditions require an explicit no."),
    ("Multiple causes may match; ", "causes are deduplicated with all contributing rule IDs retained."),
], size=14, gap=8)

# ============ Slide 4 — Architecture ============
s = new_slide()
header(s, "APPROACH A", "Architecture",
       "Knowledge as data + custom inference engine — no expert-system shell")
card(s, Inches(0.55), Inches(2.5), Inches(5.9), Inches(3.9),
     "Prolog implementation",
     [[("knowledge_base.pl — ", True), ("facts only: symptoms, causes, rules as data", False)],
      [("inference_engine.pl — ", True), ("custom diagnose/2 reasoning", False)],
      [("question_flow.pl — ", True), ("adaptive questioning + validation", False)],
      [("main.pl — ", True), ("terminal entry point & menu", False)]],
     accent=ACCENT)
card(s, Inches(6.85), Inches(2.5), Inches(5.95), Inches(3.9),
     "Python implementation",
     [[("knowledge_base.py — ", True), ("structured data; rules as data", False)],
      [("inference_engine.py — ", True), ("custom diagnose() reasoning", False)],
      [("diagnosis_interpreter.py — ", True), ("explain() + interpret() justifications", False)],
      [("app.py + ui/ — ", True), ("Streamlit web interface", False)]],
     accent=POS_TX)
txt(s, Inches(0.55), Inches(6.6), Inches(12.2), Inches(0.6),
    [[("Data flow (both): answers → normalize → evaluate all rules → deduplicate → explain → display. Empty result = valid outcome.", 13, MUTED, False)]])

# ============ Slide 5 — Prolog impl ============
s = new_slide()
header(s, "IMPLEMENTATION", "Prolog — SWI-Prolog",
       "Interactive terminal expert system")
bullets(s, Inches(0.8), Inches(2.6), Inches(11.8), Inches(4.2), [
    ("Adaptive question flow — ", "asks only symptoms still relevant to rules that remain possible; cross-category rules (R03, R16) stay reachable"),
    ("Robust input handling — ", "accepts yes/y, no/n, unknown/u/not sure; rejects invalid input and re-prompts"),
    ("Graceful degradation — ", "end-of-input treated as unknown; clean exit at menu; friendly no-match message"),
    ("Transparent results — ", "cause name & ID, matching rule IDs, supporting symptoms, explanation, recommended solution"),
    ("Fully tested — ", "57 automated plunit tests: diagnostics 5/5, user flow 16/16, inference 36/36"),
], size=15, gap=12)
box(s, Inches(0.55), Inches(6.55), Inches(12.25), Inches(0.55), fill=ACC_SFT, line=ACC_BRD, radius=True)
txt(s, Inches(0.8), Inches(6.66), Inches(11.8), Inches(0.4),
    [[("Run:  cd Prolog && swipl -s main.pl", 14, ACCENT, True)]])

# ============ Slide 6 — Python impl ============
s = new_slide()
header(s, "IMPLEMENTATION", "Python — Streamlit",
       "Independent implementation; never calls Prolog")
bullets(s, Inches(0.8), Inches(2.6), Inches(11.8), Inches(4.2), [
    ("Same knowledge, same rules — ", "structured data in knowledge_base.py, custom engine in inference_engine.py"),
    ("diagnosis_interpreter.py — ", "per-cause justifications plus cross-diagnosis analysis: shared evidence, alternative rules, same category"),
    ("Polished web UI — ", "responsive Streamlit app with light/dark themes, category cards, badges, evidence rows, solution panels"),
    ("Evidence-grounded — ", "interpretations cite matched rule IDs and symptom answers; never invents diagnoses or confidence"),
    ("Fully tested — ", "35 pytest tests across inference, interpretation, and UI integration"),
], size=15, gap=12)
box(s, Inches(0.55), Inches(6.55), Inches(12.25), Inches(0.55), fill=ACC_SFT, line=ACC_BRD, radius=True)
txt(s, Inches(0.8), Inches(6.66), Inches(11.8), Inches(0.4),
    [[("Run:  cd Python && pip install -r requirements.txt && streamlit run app.py", 14, ACCENT, True)]])

# ============ Slide 7 — Equivalence ============
s = new_slide()
header(s, "GATE 4 RESULT", "Provable Equivalence",
       "32 shared test cases executed against both implementations")
cards = [
    ("32/32", "Python cases pass", POS_TX, POS_BG),
    ("32/32", "Prolog cases pass", POS_TX, POS_BG),
    ("32/32", "Identical signatures", ACCENT, ACC_SFT),
]
x = Inches(0.55)
for num, lab, col, bg in cards:
    box(s, x, Inches(2.6), Inches(3.9), Inches(1.9), fill=bg, line=None, radius=True)
    txt(s, x + Inches(0.3), Inches(2.85), Inches(3.3), Inches(0.9),
        [[(num, 40, col, True)]])
    txt(s, x + Inches(0.3), Inches(3.75), Inches(3.3), Inches(0.6),
        [[(lab, 14, TEXT, True)]])
    x += Inches(4.18)
bullets(s, Inches(0.55), Inches(5.0), Inches(12.2), Inches(1.9), [
    "Identical on every contract field: cause IDs and ordering, matched rule IDs, supporting symptoms, empty-result behavior",
    "Coverage: positive, negative, unknown, multi-cause, no-match, invalid-input normalization (T01–T32)",
    "Verified by automated checker: Python/tools/equivalence_checker.py — record in docs/gate_4_completion.md",
], size=14, gap=10)

# ============ Slide 8 — Demo scenarios ============
s = new_slide()
header(s, "LIVE DEMO", "Three Scenarios, Both Apps",
       "Identical inputs in the same order — results must match")
scen = [
    ("Scenario 1", "Basic overheating", "S01=yes, S03=yes, S02=no", "C01 via R01", ACCENT),
    ("Scenario 2", "Multiple diagnoses", "S01,S02,S03,S14 = yes", "C02 + C03", POS_TX),
    ("Scenario 3", "Unknown / no match", "All answers unknown", "Clean empty result", WARN_TX),
]
x = Inches(0.55)
for tag, name, inp, exp, col in scen:
    box(s, x, Inches(2.6), Inches(3.9), Inches(3.5), fill=SURFACE, line=BORDER, radius=True)
    box(s, x, Inches(2.6), Inches(3.9), Inches(0.75), fill=col)
    txt(s, x, Inches(2.72), Inches(3.9), Inches(0.55),
        [[(tag.upper(), 14, WHITE, True)]], align=PP_ALIGN.CENTER)
    txt(s, x + Inches(0.3), Inches(3.6), Inches(3.3), Inches(0.5),
        [[(name, 17, TEXT, True)]])
    txt(s, x + Inches(0.3), Inches(4.2), Inches(3.3), Inches(0.4),
        [[("Inputs: " + inp, 11.5, MUTED, False)]])
    txt(s, x + Inches(0.3), Inches(4.7), Inches(3.3), Inches(0.4),
        [[("Expected: ", 12, SEC, True), (exp, 12, col, True)]])
    x += Inches(4.18)
txt(s, Inches(0.55), Inches(6.4), Inches(12.2), Inches(0.6),
    [[("Both implementations are shown live, side by side — same answers, same diagnoses.", 14, SEC, False)]])

# ============ Slide 9 — Testing & quality ============
s = new_slide()
header(s, "QUALITY", "Testing & Verification")
card(s, Inches(0.55), Inches(2.5), Inches(5.9), Inches(2.1),
     "Automated suites",
     [[("Prolog plunit: ", True), ("57/57 — diagnostics, user flow, inference", False)],
      [("Python pytest: ", True), ("35/35 — inference, interpretation, UI integration", False)],
      [("Equivalence checker: ", True), ("32/32 identical across implementations", False)]])
card(s, Inches(6.85), Inches(2.5), Inches(5.95), Inches(2.1),
     "Manual verification",
     [[("User-flow checklist ", True), ("executed against live Prolog app — all items verified", False)],
      [("Screenshots ", True), ("Python UI captured across flows, themes, breakpoints", False)],
      [("Clean-launch check ", True), ("both apps verified from fresh state (G6)", False)]],
     accent=POS_TX)
card(s, Inches(0.55), Inches(4.9), Inches(12.25), Inches(1.9),
     "Process quality",
     [[("Gated workflow G0–G6: ", True),
       ("spec freeze → environments → core → integration → testing → quality → delivery", False)],
      [("Strict file ownership + PR review: ", True),
       ("five members, feature branches into develop, no direct pushes", False)],
      [("Gate records: ", True), ("docs/gate_0_completion.md, docs/gate_4_completion.md, docs/gate_5_completion.md", False)]],
     accent=ACCENT, fill=MUTED_BG)

# ============ Slide 10 — Team & process ============
s = new_slide()
header(s, "TEAM", "Five Members, Clear Ownership")
people = [
    ("Person 1", "Prolog knowledge base"),
    ("Person 2", "Prolog inference engine"),
    ("Person 3", "Prolog interface & QA, docs, deliverables"),
    ("Person 4", "Python knowledge & inference"),
    ("Person 5", "Python interpretation, UI & integration"),
]
x = Inches(0.55)
for i, (who, what) in enumerate(people):
    col = i % 2; row = i // 2
    px = Inches(0.55) + col * Inches(6.3)
    py = Inches(2.6) + row * Inches(1.55)
    box(s, px, py, Inches(5.95), Inches(1.3), fill=SURFACE, line=BORDER, radius=True)
    box(s, px, py, Inches(0.09), Inches(1.3), fill=ACCENT if i % 2 == 0 else POS_TX)
    txt(s, px + Inches(0.3), py + Inches(0.22), Inches(2.0), Inches(0.5),
        [[(who, 15, TEXT, True)]])
    txt(s, px + Inches(0.3), py + Inches(0.72), Inches(5.4), Inches(0.5),
        [[(what, 12.5, SEC, False)]])
txt(s, Inches(0.55), Inches(6.9), Inches(12.2), Inches(0.5),
    [[("Workflow: feature branch → PR → develop → main. Contracts frozen up front; parallel work against agreed interfaces.", 13, MUTED, False)]])

# ============ Slide 11 — Conclusion ============
s = new_slide()
box(s, 0, 0, SW, SH, fill=ACCENT)
txt(s, Inches(0.9), Inches(2.0), Inches(11.5), Inches(1.2),
    [[("Conclusion", 44, WHITE, True)]])
txt(s, Inches(0.9), Inches(3.3), Inches(11.5), Inches(2.2),
    [[("One frozen expert-knowledge specification, implemented correctly in two", 20, WHITE, False)],
     [("fundamentally different paradigms — declarative Prolog and imperative Python —", 20, WHITE, False)],
     [("with provably equivalent results across all 32 shared test cases.", 20, WHITE, False)]],
    space_after=10)
bullets(s, Inches(0.9), Inches(5.6), Inches(11.5), Inches(1.6), [
    "Rule-based reasoning, no AI hype — transparent, testable, honest",
    "Adaptive questioning keeps sessions short and relevant",
    "Future work: richer explanation traces, more categories, exportable reports",
], size=15, gap=8, glyph=WHITE, item_color=WHITE, lead_color=WHITE)

prs.save(r"D:\kn project\PC-Doctor\deliverables\presentation\PC_Doctor_Presentation.pptx")
print("saved")
