"""Shared responsive visual system for the PC Doctor Streamlit UI."""

from __future__ import annotations

import streamlit as st


_DESIGN_SYSTEM_CSS = """
<style>
:root {
  --pcd-bg:#F3F5F9; --pcd-surface:#FFFFFF; --pcd-surface-muted:#F7F8FC;
  --pcd-text:#182235; --pcd-text-secondary:#526078; --pcd-text-muted:#68758A;
  --pcd-accent:#2855C5; --pcd-accent-hover:#1D43A3; --pcd-accent-soft:#E9F0FF;
  --pcd-accent-border:#B9C9EF; --pcd-border:#DCE2EC;
  --pcd-positive-bg:#E5F4EC; --pcd-positive-text:#147A55; --pcd-positive-border:#A8D9C1;
  --pcd-warning-bg:#FFF2D7; --pcd-warning-text:#98620C; --pcd-warning-border:#E9CC8B;
  --pcd-error-bg:#FBE9E9; --pcd-error-text:#B93838; --pcd-error-border:#E8B7B7;
  --pcd-neutral-bg:#F0F2F6; --pcd-neutral-text:#526078; --pcd-neutral-border:#DCE2EC;
  --pcd-radius-lg:18px; --pcd-radius-md:13px; --pcd-radius-sm:10px;
  --pcd-shadow-sm:0 2px 8px rgba(24,34,53,.04); --pcd-shadow-md:0 8px 26px rgba(24,34,53,.06);
}
* { box-sizing:border-box; }
#MainMenu, footer, [data-testid="stToolbar"] { visibility:hidden; height:0; }
[data-testid="stHeader"] { background:transparent; }
.stApp { background:var(--pcd-bg); color:var(--pcd-text); font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif; }
.block-container { width:100%; max-width:1320px; margin-left:auto; margin-right:auto; padding:1.5rem clamp(1.25rem,2vw,2rem) 3.5rem; }
[data-testid="stSidebar"] { background:var(--pcd-surface); border-right:1px solid var(--pcd-border); width:250px!important; }
[data-testid="stSidebar"] > div:first-child { padding-top:1.2rem; }
[data-testid="stSidebarCollapseButton"],[data-testid="stExpandSidebarButton"] { visibility:visible!important;opacity:1!important; }
[data-testid="stSidebarCollapseButton"] button,[data-testid="stExpandSidebarButton"] { visibility:visible!important;opacity:1!important; }
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],[data-testid="stExpandSidebarButton"] [data-testid="stIconMaterial"] { color:var(--pcd-text-secondary)!important; }
h1,h2,h3,h4 { color:var(--pcd-text); font-weight:680; letter-spacing:-.025em; }
h1 { font-size:2rem; line-height:1.2; margin:.2rem 0 .4rem; }
h2 { font-size:1.55rem; line-height:1.3; }
h3 { font-size:1.2rem; line-height:1.35; }
p,li { color:var(--pcd-text-secondary); font-size:.98rem; line-height:1.65; }
[data-testid="stCaptionContainer"] p,.stCaption { color:var(--pcd-text-muted); font-size:.9rem; }
hr { border-color:var(--pcd-border); }
[data-testid="stMarkdownContainer"]:has(.pcd-card-flag),.stMarkdown:has(.pcd-card-flag) { display:none; }
.stButton>button { min-height:2.8rem; border-radius:var(--pcd-radius-sm); font-size:.95rem; font-weight:600; transition:background .15s,border-color .15s,box-shadow .15s; }
.stButton>button[kind="primary"],[data-testid="stBaseButton-primary"] { background:var(--pcd-accent)!important; color:#fff!important; border:1px solid var(--pcd-accent)!important; }
.stButton>button[kind="primary"] *,[data-testid="stBaseButton-primary"] * { color:#fff!important; }
button[data-testid="stBaseButton-primary"] *,button[kind="primary"] * { color:#fff!important;-webkit-text-fill-color:#fff!important; }
button[data-testid="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p { color:#fff!important;-webkit-text-fill-color:#fff!important; }
.stButton>button[kind="primary"]:hover,[data-testid="stBaseButton-primary"]:hover { background:var(--pcd-accent-hover)!important; border-color:var(--pcd-accent-hover)!important; }
.stButton>button[kind="secondary"],[data-testid="stBaseButton-secondary"] { background:var(--pcd-surface)!important; color:var(--pcd-text)!important; border:1px solid #BAC4D3!important; }
.stButton>button[kind="secondary"]:hover,[data-testid="stBaseButton-secondary"]:hover { background:var(--pcd-surface-muted)!important; border-color:var(--pcd-accent)!important; }
.stButton>button:focus-visible { outline:3px solid var(--pcd-accent)!important; outline-offset:2px; }
[data-testid="stProgress"] div div div div { background:var(--pcd-accent); border-radius:999px; }
[data-testid="stAlert"] { border-radius:var(--pcd-radius-md); }
[data-testid="stMetric"] { background:var(--pcd-surface-muted); border:1px solid var(--pcd-border); border-radius:var(--pcd-radius-md); padding:.7rem .9rem; }
[data-testid="stMetricLabel"] p { color:var(--pcd-text-secondary); font-size:.78rem; font-weight:650; text-transform:uppercase; letter-spacing:.04em; }
[data-testid="stMetricValue"] { color:var(--pcd-text); font-size:1.35rem; font-weight:700; }
[data-baseweb="select"]>div { background:var(--pcd-surface)!important;color:var(--pcd-text)!important;border-color:var(--pcd-border)!important;outline:none!important; }
[data-baseweb="select"]:focus-within>div { border-color:var(--pcd-accent)!important;box-shadow:0 0 0 2px color-mix(in srgb,var(--pcd-accent) 25%,transparent)!important; }
[data-testid="stElementContainer"]:has(.pcd-legacy-category-control),[data-testid="stElementContainer"]:has(> [data-testid="stMultiSelect"]) { display:none!important; }
[data-testid="stElementContainer"]:has(> [data-testid="stRadio"]),[data-testid="stElementContainer"]:has(> [data-testid="stCheckbox"]),[data-testid="stRadio"],[data-testid="stCheckbox"] { width:100%; }
div[role="radiogroup"] { display:grid!important; grid-template-columns:repeat(3,minmax(0,1fr)); gap:.75rem; width:100%; margin-top:.45rem; }
div[role="radiogroup"]>label { min-height:52px; display:flex!important; align-items:center; justify-content:flex-start; gap:.55rem; margin:0!important; padding:.8rem 1rem!important; background:var(--pcd-surface-muted); border:1px solid var(--pcd-border); border-radius:var(--pcd-radius-md); cursor:pointer; }
div[role="radiogroup"]>label p { margin:0; color:var(--pcd-text); font-weight:570; }
div[role="radiogroup"]>label:hover { border-color:var(--pcd-accent); }
div[role="radiogroup"]>label:has(input:checked) { background:var(--pcd-accent-soft); border-color:var(--pcd-accent); box-shadow:0 0 0 1px var(--pcd-accent); }
div[role="radiogroup"]>label:has(input:checked) p { color:var(--pcd-accent); font-weight:650; }
div[role="radiogroup"]>label:nth-child(1):has(input:checked) { background:var(--pcd-positive-bg); border-color:var(--pcd-positive-text); }
div[role="radiogroup"]>label:nth-child(1):has(input:checked) p { color:var(--pcd-positive-text); }
div[role="radiogroup"]>label:nth-child(2):has(input:checked) { background:var(--pcd-warning-bg); border-color:var(--pcd-warning-text); }
div[role="radiogroup"]>label:nth-child(2):has(input:checked) p { color:var(--pcd-warning-text); }
.pcd-brand { display:flex; align-items:center; gap:.75rem; padding:.25rem .25rem 1rem; border-bottom:1px solid var(--pcd-border); margin-bottom:1rem; }
.pcd-brand-mark { width:42px;height:42px;display:grid;place-items:center;border-radius:12px;background:var(--pcd-accent);color:white;font-weight:800;font-size:.82rem; }
.pcd-brand-name { color:var(--pcd-text);font-weight:750;font-size:1.08rem; }
.pcd-brand-sub { color:var(--pcd-text-muted);font-size:.78rem;margin-top:.1rem; }
.pcd-nav-label { color:var(--pcd-text-muted);font-size:.72rem;font-weight:750;letter-spacing:.09em;text-transform:uppercase;margin:1rem 0 .55rem; }
.pcd-nav-item { display:flex;justify-content:space-between;align-items:center;color:var(--pcd-text-secondary);padding:.68rem .75rem;margin:.22rem 0;border-radius:10px;font-size:.91rem; }
.pcd-nav-item-active { color:var(--pcd-accent);background:var(--pcd-accent-soft);font-weight:700; }
.pcd-nav-item-done { color:var(--pcd-positive-text); }
.pcd-nav-num { font-size:.72rem;color:var(--pcd-text-muted); }
.pcd-topbar { display:flex;justify-content:space-between;align-items:center;gap:1rem;margin:0 0 1.6rem;padding:0 0 1rem;border-bottom:1px solid var(--pcd-border); }
.pcd-topbar-context { display:flex;flex-direction:column;gap:.15rem; }
.pcd-topbar-title { color:var(--pcd-text);font-size:.91rem;font-weight:700; }
.pcd-topbar-sub { color:var(--pcd-text-muted);font-size:.82rem; }
.pcd-stage-pills { display:flex;gap:.5rem;flex-wrap:wrap; }
.pcd-stage-pill { color:var(--pcd-text-muted);background:var(--pcd-surface);border:1px solid var(--pcd-border);border-radius:999px;padding:.38rem .75rem;font-size:.78rem;font-weight:600; }
.pcd-stage-pill-active { color:var(--pcd-accent);background:var(--pcd-accent-soft);border-color:var(--pcd-accent-border); }
.pcd-stage-pill-done { color:var(--pcd-positive-text); }
.pcd-eyebrow { display:inline-block;color:var(--pcd-accent);background:var(--pcd-accent-soft);border:1px solid var(--pcd-accent-border);border-radius:999px;padding:.33rem .72rem;font-size:.74rem;font-weight:750;letter-spacing:.08em;text-transform:uppercase; }
.pcd-hero-headline { max-width:780px;font-size:clamp(2.4rem,3.2vw,3.35rem);font-weight:760;letter-spacing:-.045em;line-height:1.08;color:var(--pcd-text);margin:1rem 0; }
.pcd-hero-copy { max-width:690px;color:var(--pcd-text-secondary);font-size:1.06rem;line-height:1.7; }
.pcd-hero-overview { height:100%;padding:1.6rem 1.7rem;background:var(--pcd-surface-muted);border:1px solid var(--pcd-border);border-radius:var(--pcd-radius-lg); }
.pcd-overview-title { font-size:1.08rem;font-weight:730;color:var(--pcd-text);margin:0 0 1.2rem; }
.pcd-overview-grid { display:grid;grid-template-columns:1fr 1fr;gap:.8rem; }
.pcd-overview-item { padding:.95rem;background:var(--pcd-surface);border:1px solid var(--pcd-border);border-radius:12px; }
.pcd-overview-value { font-size:1.35rem;font-weight:760;color:var(--pcd-text); }
.pcd-overview-label { color:var(--pcd-text-secondary);font-size:.82rem;margin-top:.2rem;line-height:1.4; }
.pcd-hero-stats { display:flex;flex-wrap:wrap;gap:1rem 1.5rem;margin:1.4rem 0;color:var(--pcd-text-secondary);font-size:.9rem; }
.pcd-hero-stats strong { color:var(--pcd-text); }
.pcd-step-num { display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--pcd-accent-soft);color:var(--pcd-accent);font-size:.82rem;font-weight:760;margin-bottom:.7rem; }
.pcd-step-title { color:var(--pcd-text);font-size:1.08rem;font-weight:700;margin-bottom:.35rem; }
.pcd-step-desc { color:var(--pcd-text-secondary);font-size:.94rem;line-height:1.6;margin:0; }
.pcd-badge { display:inline-flex;align-items:center;padding:.22rem .62rem;border-radius:999px;font-size:.78rem;font-weight:650;white-space:nowrap; }
.pcd-badge-yes { background:var(--pcd-positive-bg);color:var(--pcd-positive-text);border:1px solid var(--pcd-positive-border); }
.pcd-badge-no { background:var(--pcd-warning-bg);color:var(--pcd-warning-text);border:1px solid var(--pcd-warning-border); }
.pcd-badge-unknown,.pcd-badge-neutral { background:var(--pcd-neutral-bg);color:var(--pcd-neutral-text);border:1px solid var(--pcd-neutral-border); }
.pcd-badge-accent { background:var(--pcd-accent-soft);color:var(--pcd-accent);border:1px solid var(--pcd-accent-border); }
.pcd-question-meta { display:flex;justify-content:space-between;gap:.6rem;flex-wrap:wrap;margin-bottom:.8rem; }
.pcd-question-title { color:var(--pcd-text);font-weight:650;font-size:1.12rem;line-height:1.5;margin-bottom:.6rem; }
.pcd-evidence-row { display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.75rem .9rem;background:var(--pcd-surface-muted);border:1px solid var(--pcd-border);border-radius:11px;margin:.45rem 0; }
.pcd-evidence-text { color:var(--pcd-text);font-size:.93rem;line-height:1.5; }
.pcd-evidence-id { color:var(--pcd-accent);font-weight:700;margin-right:.4rem; }
.pcd-solution-panel,.pcd-caveat-panel,.pcd-disclaimer { border-radius:12px;padding:.9rem 1rem;margin:.6rem 0;line-height:1.55; }
.pcd-solution-panel { background:var(--pcd-accent-soft);border:1px solid var(--pcd-accent-border);border-left:4px solid var(--pcd-accent); }
.pcd-solution-heading { color:var(--pcd-accent);font-size:.78rem;font-weight:750;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.3rem; }
.pcd-solution-body { color:var(--pcd-text);font-weight:550; }
.pcd-caveat-panel { background:var(--pcd-warning-bg);border:1px solid var(--pcd-warning-border);color:var(--pcd-text); }
.pcd-disclaimer { color:var(--pcd-text-secondary);background:var(--pcd-surface-muted);border:1px solid var(--pcd-border);font-size:.88rem; }
.pcd-category-grid { display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem;margin:.6rem 0 1.2rem; }
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .pcd-category-marker) { min-height:182px;padding:.55rem .65rem;background:var(--pcd-surface);border:1px solid var(--pcd-border);border-radius:var(--pcd-radius-md);transition:border-color .15s,box-shadow .15s; }
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .pcd-category-marker):hover { border-color:var(--pcd-accent);box-shadow:var(--pcd-shadow-md); }
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .pcd-category-marker):has(input[aria-checked="true"]) { background:var(--pcd-accent-soft);border-color:var(--pcd-accent); }
[data-testid="stCheckbox"] label:has(input:checked) { color:var(--pcd-accent)!important;font-weight:650; }
.pcd-category-title { color:var(--pcd-text);font-size:1.04rem;font-weight:720;display:flex;align-items:center;gap:.65rem;margin-bottom:.45rem; }
.pcd-category-icon { display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--pcd-surface-muted);font-size:1.1rem; }
.pcd-category-desc { color:var(--pcd-text-secondary);font-size:.88rem;line-height:1.5;margin-bottom:.65rem; }
.pcd-selection-state { display:inline-block;color:var(--pcd-text-muted);font-size:.76rem;font-weight:650; }
.pcd-selection-state.is-selected { color:var(--pcd-accent); }
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .pcd-category-marker) [data-testid="stCheckbox"] label { font-size:.84rem;color:var(--pcd-text-secondary); }
@media(max-width:1100px) { .pcd-category-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } .pcd-hero-headline { font-size:2.5rem; } }
@media(max-width:768px) {
  .block-container { padding:1.15rem 1rem 2.6rem; }
  .pcd-topbar { align-items:flex-start; }.pcd-stage-pills { display:none; }
  .pcd-category-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
  [data-testid="stHorizontalBlock"]:has(.pcd-hero-overview) { display:grid!important;grid-template-columns:1fr!important;gap:1rem; }
  [data-testid="stHorizontalBlock"]:has(.pcd-hero-overview)>[data-testid="stColumn"] { width:100%!important; }
  [data-testid="stHorizontalBlock"]:has(.pcd-step-num) { display:grid!important;grid-template-columns:1fr!important;gap:.8rem; }
  [data-testid="stHorizontalBlock"]:has(.pcd-step-num)>[data-testid="stColumn"] { width:100%!important; }
  [data-testid="stHorizontalBlock"]:has(.pcd-category-marker) { display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:.8rem; }
  [data-testid="stHorizontalBlock"]:has(.pcd-category-marker)>[data-testid="stColumn"]:not(:has(.pcd-category-marker)) { display:none!important; }
  div[role="radiogroup"] { gap:.5rem; }
  .pcd-evidence-row { align-items:flex-start; }
}
@media(max-width:560px) {
  .block-container { padding:.85rem .8rem 2rem; }
  h1 { font-size:1.72rem; }
  .pcd-hero-headline { font-size:2.1rem; }
  .pcd-category-grid,.pcd-overview-grid { grid-template-columns:1fr; }
  [data-testid="stHorizontalBlock"]:has(.pcd-category-marker) { grid-template-columns:1fr!important; }
  div[role="radiogroup"] { grid-template-columns:1fr; }
  .pcd-evidence-row { flex-direction:column;gap:.5rem; }
}
</style>
"""

_DARK_TOKENS = """
<style>
:root { --pcd-bg:#0C1422;--pcd-surface:#111D30;--pcd-surface-muted:#1C2C43;--pcd-text:#F1F5FC;--pcd-text-secondary:#C2CCDA;--pcd-text-muted:#9EADC2;--pcd-accent:#85A4FF;--pcd-accent-hover:#A4B9FF;--pcd-accent-soft:#24385D;--pcd-accent-border:#40577E;--pcd-border:#34445D;--pcd-positive-bg:#193E34;--pcd-positive-text:#55C99A;--pcd-positive-border:#34745F;--pcd-warning-bg:#47391E;--pcd-warning-text:#F0C36A;--pcd-warning-border:#806B3E;--pcd-error-bg:#492B35;--pcd-error-text:#F18A8A;--pcd-error-border:#804752;--pcd-neutral-bg:#243249;--pcd-neutral-text:#C2CCDA;--pcd-neutral-border:#42516A; }
.stApp,body { background:var(--pcd-bg)!important;color:var(--pcd-text)!important; }
[data-testid="stBaseButton-primary"],.stButton>button[kind="primary"] { color:#13203A!important; }
[data-testid="stBaseButton-primary"] *, .stButton>button[kind="primary"] * { color:#13203A!important; }
button[data-testid="stBaseButton-primary"] *,button[kind="primary"] * { color:#13203A!important;-webkit-text-fill-color:#13203A!important; }
button[data-testid="stBaseButton-primary"] [data-testid="stMarkdownContainer"] p { color:#13203A!important;-webkit-text-fill-color:#13203A!important; }
.pcd-category-card { background:var(--pcd-surface); }
</style>
"""


def apply_styles(theme: str | None = None) -> None:
    """Inject shared design tokens for the selected persistent theme."""
    st.markdown(_DESIGN_SYSTEM_CSS, unsafe_allow_html=True)
    if (theme or st.session_state.get("theme_mode", "light")) == "dark":
        st.markdown(_DARK_TOKENS, unsafe_allow_html=True)
