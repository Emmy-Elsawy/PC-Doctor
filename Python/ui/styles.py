"""PC Doctor — Commercial SaaS Visual Design System.

Owner: Person 5.
Centralizes colors, typography, spacing, card surfaces, selectable answer
tiles, status pills, and responsive breakpoints using standard semantic and
ARIA selectors rather than brittle generated class hashes.
"""

from __future__ import annotations

import streamlit as st

_DESIGN_SYSTEM_CSS = """
<style>
    :root {
        --pcd-bg: #F6F8FC;
        --pcd-surface: #FFFFFF;
        --pcd-surface-muted: #F8FAFC;
        --pcd-text: #111827;
        --pcd-text-secondary: #64748B;
        --pcd-text-muted: #94A3B8;
        --pcd-accent: #2563EB;
        --pcd-accent-hover: #1D4ED8;
        --pcd-accent-soft: #EFF6FF;
        --pcd-accent-border: #BFDBFE;
        --pcd-border: #E5EAF2;
        --pcd-positive-bg: #ECFDF5;
        --pcd-positive-text: #047857;
        --pcd-positive-border: #A7F3D0;
        --pcd-warning-bg: #FFFBEB;
        --pcd-warning-text: #B45309;
        --pcd-warning-border: #FDE68A;
        --pcd-error-bg: #FEF2F2;
        --pcd-error-text: #B91C1C;
        --pcd-error-border: #FECACA;
        --pcd-neutral-bg: #F1F5F9;
        --pcd-neutral-text: #475569;
        --pcd-neutral-border: #CBD5E1;
        --pcd-radius-lg: 16px;
        --pcd-radius-md: 12px;
        --pcd-radius-sm: 10px;
        --pcd-shadow-sm: 0 1px 2px rgba(17, 24, 39, 0.04);
        --pcd-shadow-md: 0 1px 3px rgba(17, 24, 39, 0.04), 0 8px 24px rgba(17, 24, 39, 0.04);
    }

    /* Hide generic Streamlit menu/deploy clutter while keeping sidebar toggle */
    #MainMenu,
    footer,
    [data-testid="stToolbar"] {
        visibility: hidden;
        height: 0;
    }

    [data-testid="stHeader"] {
        background-color: transparent;
    }

    .stApp {
        background-color: var(--pcd-bg);
        color: var(--pcd-text);
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
            "Helvetica Neue", Arial, sans-serif;
    }

    .block-container {
        padding-top: 1.75rem;
        padding-bottom: 3.5rem;
        max-width: 960px;
        margin-left: auto;
        margin-right: auto;
    }

    /* Sidebar shell */
    [data-testid="stSidebar"] {
        background-color: var(--pcd-surface);
        border-right: 1px solid var(--pcd-border);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.25rem;
    }

    /* Typography hierarchy */
    h1, h2, h3, h4 {
        color: var(--pcd-text);
        font-weight: 650;
        letter-spacing: -0.02em;
    }

    h1 {
        font-size: 1.95rem;
        line-height: 1.2;
        margin-bottom: 0.25rem;
    }

    h2 {
        font-size: 1.35rem;
        line-height: 1.3;
        margin-top: 0.35rem;
    }

    h3 {
        font-size: 1.12rem;
        line-height: 1.35;
    }

    p, li {
        color: #334155;
        line-height: 1.6;
        font-size: 0.96rem;
    }

    .stCaption, [data-testid="stCaptionContainer"] p {
        color: var(--pcd-text-secondary);
        font-size: 0.86rem;
    }

    hr {
        border-color: var(--pcd-border);
        margin-top: 1.25rem;
        margin-bottom: 1.25rem;
    }

    /* Elevated surface cards (legacy testid, kept for older Streamlit) */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--pcd-border) !important;
        background-color: var(--pcd-surface);
        border-radius: var(--pcd-radius-lg);
        box-shadow: var(--pcd-shadow-md);
        padding: 0.35rem 0.45rem;
    }

    /* Design-system cards: bordered containers marked via .pcd-card-flag.
       Streamlit >=1.4x renders border=True as a plain stVerticalBlock, so the
       flag marker is the reliable hook across versions. */
    [data-testid="stVerticalBlock"]:has(.pcd-card-flag) {
        background-color: var(--pcd-surface);
        border: 1px solid var(--pcd-border) !important;
        border-radius: var(--pcd-radius-lg);
        box-shadow: var(--pcd-shadow-md);
    }

    /* Hide the markdown wrapper that only carries the card flag marker */
    [data-testid="stMarkdownContainer"]:has(.pcd-card-flag),
    .stMarkdown:has(.pcd-card-flag) {
        display: none;
    }

    /* Buttons */
    .stButton > button {
        border-radius: var(--pcd-radius-sm);
        min-height: 2.65rem;
        font-size: 0.92rem;
        transition: background-color 140ms ease, border-color 140ms ease,
            box-shadow 140ms ease;
    }

    .stButton > button[kind="primary"],
    .stButton > button[data-testid="stBaseButton-primary"] {
        background-color: var(--pcd-accent);
        border: 1px solid var(--pcd-accent);
        color: #FFFFFF;
        font-weight: 600;
        box-shadow: 0 1px 2px rgba(37, 99, 235, 0.22);
    }

    .stButton > button[kind="primary"]:hover,
    .stButton > button[data-testid="stBaseButton-primary"]:hover {
        background-color: var(--pcd-accent-hover);
        border-color: var(--pcd-accent-hover);
        color: #FFFFFF;
    }

    .stButton > button[kind="secondary"],
    .stButton > button[data-testid="stBaseButton-secondary"] {
        background-color: var(--pcd-surface);
        border: 1px solid #CBD5E1;
        color: var(--pcd-text);
        font-weight: 550;
    }

    .stButton > button[kind="secondary"]:hover,
    .stButton > button[data-testid="stBaseButton-secondary"]:hover {
        background-color: var(--pcd-surface-muted);
        border-color: #94A3B8;
        color: var(--pcd-text);
    }

    /* Progress bar accent */
    [data-testid="stProgress"] > div > div > div > div {
        background-color: var(--pcd-accent);
        border-radius: 999px;
    }

    [data-testid="stProgress"] > div > div > div {
        background-color: #E2E8F0;
        border-radius: 999px;
    }

    /* Status alerts keep Streamlit semantics with softer corners */
    [data-testid="stAlert"] {
        border-radius: var(--pcd-radius-md);
        border-left-width: 3px;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: var(--pcd-surface-muted);
        border: 1px solid var(--pcd-border);
        border-radius: var(--pcd-radius-md);
        padding: 0.65rem 0.85rem;
    }

    [data-testid="stMetricLabel"] p {
        color: var(--pcd-text-secondary);
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    [data-testid="stMetricValue"] {
        color: var(--pcd-text);
        font-size: 1.25rem;
        font-weight: 700;
    }

    /* Multiselect chips */
    [data-baseweb="tag"] {
        background-color: var(--pcd-accent-soft) !important;
        color: #1E40AF !important;
        border: 1px solid var(--pcd-accent-border) !important;
        border-radius: 8px !important;
    }

    /* Form widgets fill their container (Streamlit shrink-wraps them to
       content width otherwise) */
    [data-testid="stElementContainer"]:has(> [data-testid="stRadio"]),
    [data-testid="stElementContainer"]:has(> [data-testid="stMultiSelect"]),
    [data-testid="stElementContainer"]:has(> [data-testid="stCheckbox"]) {
        width: 100% !important;
    }

    [data-testid="stRadio"],
    [data-testid="stMultiSelect"] {
        width: 100%;
    }

    /* Selectable answer tiles (st.radio with horizontal=True) */
    div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.65rem;
        width: 100%;
        margin-top: 0.25rem;
    }

    div[role="radiogroup"] > label {
        display: flex !important;
        align-items: center;
        justify-content: flex-start;
        gap: 0.5rem;
        margin: 0 !important;
        padding: 0.72rem 0.95rem !important;
        background-color: var(--pcd-surface-muted);
        border: 1.5px solid var(--pcd-border);
        border-radius: var(--pcd-radius-md);
        cursor: pointer;
        transition: border-color 140ms ease, background-color 140ms ease,
            box-shadow 140ms ease;
    }

    div[role="radiogroup"] > label:hover {
        background-color: #F8FAFF;
        border-color: #93C5FD;
    }

    div[role="radiogroup"] > label p {
        font-weight: 550;
        color: var(--pcd-text);
        margin: 0;
        font-size: 0.92rem;
    }

    /* Selected tile states */
    div[role="radiogroup"] > label:has(input:checked) {
        background-color: var(--pcd-accent-soft);
        border-color: var(--pcd-accent);
        box-shadow: 0 0 0 1px var(--pcd-accent);
    }

    div[role="radiogroup"] > label:has(input:checked) p {
        font-weight: 650;
        color: #1E40AF;
    }

    div[role="radiogroup"] > label:nth-child(1):has(input:checked) {
        background-color: var(--pcd-positive-bg);
        border-color: #059669;
        box-shadow: 0 0 0 1px #059669;
    }

    div[role="radiogroup"] > label:nth-child(1):has(input:checked) p {
        color: var(--pcd-positive-text);
    }

    div[role="radiogroup"] > label:nth-child(2):has(input:checked) {
        background-color: var(--pcd-warning-bg);
        border-color: #D97706;
        box-shadow: 0 0 0 1px #D97706;
    }

    div[role="radiogroup"] > label:nth-child(2):has(input:checked) p {
        color: var(--pcd-warning-text);
    }

    /* Sidebar brand & navigation components */
    .pcd-brand {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.25rem 0.25rem 1rem 0.25rem;
        border-bottom: 1px solid var(--pcd-border);
        margin-bottom: 1rem;
    }

    .pcd-brand-mark {
        width: 38px;
        height: 38px;
        border-radius: 10px;
        background-color: var(--pcd-accent);
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 750;
        font-size: 0.85rem;
        letter-spacing: 0.03em;
        flex-shrink: 0;
    }

    .pcd-brand-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: var(--pcd-text);
        line-height: 1.2;
    }

    .pcd-brand-sub {
        font-size: 0.78rem;
        color: var(--pcd-text-secondary);
        line-height: 1.25;
    }

    .pcd-nav-label {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: var(--pcd-text-muted);
        margin-bottom: 0.5rem;
    }

    .pcd-nav-item {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.6rem 0.75rem;
        border-radius: var(--pcd-radius-sm);
        margin-bottom: 0.35rem;
        border: 1px solid transparent;
        font-size: 0.9rem;
        color: var(--pcd-text-secondary);
    }

    .pcd-nav-item-active {
        background-color: var(--pcd-accent-soft);
        border-color: var(--pcd-accent-border);
        color: #1D4ED8;
        font-weight: 650;
    }

    .pcd-nav-item-done {
        background-color: var(--pcd-surface-muted);
        border-color: var(--pcd-border);
        color: var(--pcd-text);
        font-weight: 550;
    }

    .pcd-nav-num {
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.12rem 0.45rem;
        border-radius: 999px;
        background-color: var(--pcd-surface);
        border: 1px solid var(--pcd-border);
        color: var(--pcd-text-secondary);
    }

    .pcd-nav-item-active .pcd-nav-num {
        background-color: var(--pcd-accent);
        border-color: var(--pcd-accent);
        color: #FFFFFF;
    }

    .pcd-nav-item-done .pcd-nav-num {
        background-color: var(--pcd-positive-bg);
        border-color: var(--pcd-positive-border);
        color: var(--pcd-positive-text);
    }

    /* Top context bar & mobile stage pills */
    .pcd-topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: 0.7rem 1.05rem;
        background-color: var(--pcd-surface);
        border: 1px solid var(--pcd-border);
        border-radius: 14px;
        box-shadow: var(--pcd-shadow-sm);
        margin-bottom: 1.25rem;
        flex-wrap: wrap;
    }

    .pcd-topbar-context {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        flex-wrap: wrap;
    }

    .pcd-topbar-title {
        font-size: 0.9rem;
        font-weight: 650;
        color: var(--pcd-text);
    }

    .pcd-topbar-sub {
        font-size: 0.84rem;
        color: var(--pcd-text-secondary);
    }

    .pcd-stage-pills {
        display: flex;
        align-items: center;
        gap: 0.4rem;
        flex-wrap: wrap;
    }

    .pcd-stage-pill {
        font-size: 0.78rem;
        font-weight: 550;
        padding: 0.24rem 0.65rem;
        border-radius: 999px;
        color: var(--pcd-text-secondary);
        background-color: var(--pcd-surface-muted);
        border: 1px solid var(--pcd-border);
    }

    .pcd-stage-pill-active {
        background-color: var(--pcd-accent-soft);
        border-color: var(--pcd-accent-border);
        color: #1D4ED8;
        font-weight: 650;
    }

    .pcd-stage-pill-done {
        background-color: var(--pcd-positive-bg);
        border-color: var(--pcd-positive-border);
        color: var(--pcd-positive-text);
        font-weight: 600;
    }

    /* Home hero & workflow cards */
    .pcd-eyebrow {
        display: inline-block;
        font-size: 0.73rem;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: #1D4ED8;
        background-color: var(--pcd-accent-soft);
        border: 1px solid var(--pcd-accent-border);
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        margin-bottom: 0.7rem;
    }

    .pcd-hero-headline {
        font-size: 1.22rem;
        font-weight: 600;
        color: var(--pcd-text);
        line-height: 1.4;
        margin-top: 0.4rem;
        margin-bottom: 0.55rem;
    }

    .pcd-hero-copy {
        color: var(--pcd-text-secondary);
        font-size: 0.97rem;
        line-height: 1.65;
        margin-bottom: 0.25rem;
    }

    .pcd-step-num {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 30px;
        height: 30px;
        border-radius: 9px;
        background-color: var(--pcd-accent-soft);
        border: 1px solid var(--pcd-accent-border);
        color: #1D4ED8;
        font-size: 0.8rem;
        font-weight: 750;
        margin-bottom: 0.55rem;
    }

    .pcd-step-title {
        font-size: 1rem;
        font-weight: 650;
        color: var(--pcd-text);
        margin-bottom: 0.3rem;
    }

    .pcd-step-desc {
        font-size: 0.89rem;
        color: var(--pcd-text-secondary);
        line-height: 1.55;
        margin: 0;
    }

    /* Question header & tags */
    .pcd-question-meta {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        margin-bottom: 0.45rem;
        flex-wrap: wrap;
    }

    .pcd-question-title {
        font-size: 1.03rem;
        font-weight: 600;
        color: var(--pcd-text);
        line-height: 1.45;
        margin-bottom: 0.35rem;
    }

    /* Badges & pills */
    .pcd-badge {
        display: inline-flex;
        align-items: center;
        padding: 0.18rem 0.6rem;
        border-radius: 999px;
        font-size: 0.77rem;
        font-weight: 650;
        letter-spacing: 0.01em;
        white-space: nowrap;
    }

    .pcd-badge-yes {
        background-color: var(--pcd-positive-bg);
        color: var(--pcd-positive-text);
        border: 1px solid var(--pcd-positive-border);
    }

    .pcd-badge-no {
        background-color: var(--pcd-warning-bg);
        color: var(--pcd-warning-text);
        border: 1px solid var(--pcd-warning-border);
    }

    .pcd-badge-unknown {
        background-color: var(--pcd-neutral-bg);
        color: var(--pcd-neutral-text);
        border: 1px solid var(--pcd-neutral-border);
    }

    .pcd-badge-accent {
        background-color: var(--pcd-accent-soft);
        color: #1E40AF;
        border: 1px solid var(--pcd-accent-border);
    }

    .pcd-badge-neutral {
        background-color: var(--pcd-surface-muted);
        color: var(--pcd-text-secondary);
        border: 1px solid var(--pcd-border);
    }

    /* Evidence row & solution panel */
    .pcd-evidence-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.85rem;
        padding: 0.6rem 0.8rem;
        background-color: var(--pcd-surface-muted);
        border: 1px solid var(--pcd-border);
        border-radius: 10px;
        margin-bottom: 0.45rem;
    }

    .pcd-evidence-text {
        font-size: 0.9rem;
        color: var(--pcd-text);
        line-height: 1.45;
    }

    .pcd-evidence-id {
        font-weight: 700;
        color: #1E40AF;
        margin-right: 0.35rem;
    }

    .pcd-solution-panel {
        background-color: #F8FAFF;
        border: 1px solid var(--pcd-accent-border);
        border-left: 4px solid var(--pcd-accent);
        padding: 0.9rem 1.05rem;
        border-radius: 12px;
        margin-top: 0.5rem;
        margin-bottom: 0.35rem;
    }

    .pcd-solution-heading {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #1D4ED8;
        margin-bottom: 0.3rem;
    }

    .pcd-solution-body {
        font-size: 0.96rem;
        font-weight: 550;
        color: var(--pcd-text);
        line-height: 1.55;
    }

    .pcd-disclaimer {
        font-size: 0.85rem;
        color: var(--pcd-text-secondary);
        background-color: var(--pcd-surface);
        border: 1px solid var(--pcd-border);
        border-radius: 12px;
        padding: 0.75rem 1rem;
        margin-top: 0.85rem;
        line-height: 1.5;
    }

    .pcd-caveat-panel {
        background-color: #FFFDF7;
        border: 1px solid var(--pcd-warning-border);
        border-left: 4px solid #D97706;
        border-radius: 12px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.75rem;
    }

    .pcd-empty-panel {
        text-align: left;
        padding: 0.5rem 0.25rem;
    }

    /* Responsive adjustments */
    @media (max-width: 768px) {
        .block-container {
            padding-top: 1rem;
            padding-left: 0.9rem;
            padding-right: 0.9rem;
        }

        h1 {
            font-size: 1.55rem;
        }

        .pcd-topbar {
            padding: 0.6rem 0.75rem;
        }

        /* Sidebar becomes an off-canvas drawer so content keeps full width.
           aria-expanded still drives open/closed state via the chevron. */
        [data-testid="stSidebar"] {
            position: fixed !important;
            top: 0;
            left: 0;
            height: 100vh;
            width: min(300px, 85vw);
            z-index: 1000;
            transform: translateX(-105%);
            transition: transform 180ms ease;
            box-shadow: var(--pcd-shadow-md);
        }

        [data-testid="stSidebar"][aria-expanded="true"] {
            transform: translateX(0);
            box-shadow: 0 0 0 100vmax rgba(15, 23, 42, 0.32),
                var(--pcd-shadow-md);
        }

        div[role="radiogroup"] {
            grid-template-columns: 1fr;
            gap: 0.5rem;
        }

        .pcd-evidence-row {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.4rem;
        }
    }
</style>
"""


def apply_styles() -> None:
    """Inject the PC Doctor SaaS design system CSS."""
    st.markdown(_DESIGN_SYSTEM_CSS, unsafe_allow_html=True)
