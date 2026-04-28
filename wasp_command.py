import math
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# ------------------------------------------------------------
# Page setup
# ------------------------------------------------------------
st.set_page_config(
    page_title="WΔSP Command",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ------------------------------------------------------------
# Global styling
# ------------------------------------------------------------
st.markdown(
    """
    <style>
    :root {
        --bg: #05080d;
        --panel: rgba(12, 18, 28, 0.72);
        --panel-2: rgba(8, 13, 21, 0.92);
        --line: rgba(154, 208, 255, 0.12);
        --text: #e8f3ff;
        --muted: #8ca6bf;
        --cyan: #58d9ff;
        --blue: #1f71ff;
        --gold: #f9e2a0;
        --danger: #ffcf8c;
    }

    .stApp {
        background:
            radial-gradient(1200px 650px at 50% 28%, rgba(39, 92, 182, 0.16), transparent 55%),
            radial-gradient(900px 520px at 50% 88%, rgba(17, 55, 110, 0.18), transparent 60%),
            linear-gradient(180deg, #02050a 0%, #05080d 35%, #03060b 100%);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }

    [data-testid="stToolbar"] {
        right: 1rem;
    }

    .block-container {
        padding-top: 0.25rem;
        padding-bottom: 0.6rem;
        max-width: 1520px;
    }

    div[data-testid="stVerticalBlock"] > div:has(.panel-shell) {
        height: 100%;
    }

    .app-title {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        gap: 1rem;
        padding: 0 0 0.6rem 0;
        margin-bottom: 0.1rem;
        border-bottom: 1px solid var(--line);
    }

    .app-title-left {
        display: flex;
        flex-direction: column;
        gap: 0.18rem;
    }

    .eyebrow {
        color: #8cb7e9;
        font-size: 0.74rem;
        letter-spacing: 0.22rem;
        text-transform: uppercase;
        opacity: 0.75;
    }

    .title-line {
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: 0.04rem;
        color: #f5fbff;
    }

    .subtitle-line {
        font-size: 0.9rem;
        color: #a7bdd4;
        max-width: 860px;
    }

    .status-pill {
        border: 1px solid var(--line);
        background: rgba(18, 29, 44, 0.58);
        padding: 0.48rem 0.8rem;
        border-radius: 999px;
        font-size: 0.8rem;
        color: #d9ecff;
        white-space: nowrap;
    }

    .desktop-only {
        display: block;
    }

    .mobile-only {
        display: none;
    }

    .danger-shell {
        border-color: rgba(255, 214, 143, 0.24) !important;
        box-shadow:
            0 0 0 1px rgba(255,255,255,0.02) inset,
            0 22px 64px rgba(0,0,0,0.30),
            0 0 60px rgba(255, 219, 154, 0.12);
    }

    .warning-shell {
        border-color: rgba(255, 236, 188, 0.18) !important;
        box-shadow:
            0 0 0 1px rgba(255,255,255,0.02) inset,
            0 22px 64px rgba(0,0,0,0.30),
            0 0 46px rgba(255, 232, 179, 0.08);
    }

    .panel-shell {
        border: 1px solid var(--line);
        background: linear-gradient(180deg, rgba(10,16,24,0.92), rgba(6,10,16,0.88));
        border-radius: 22px;
        padding: 1rem 1rem 1rem 1rem;
        box-shadow:
            0 0 0 1px rgba(255,255,255,0.02) inset,
            0 22px 64px rgba(0,0,0,0.30),
            0 0 50px rgba(30, 76, 150, 0.08);
        height: 100%;
    }

    .panel-title {
        font-size: 0.8rem;
        letter-spacing: 0.18rem;
        text-transform: uppercase;
        color: #8eb4d8;
        margin-bottom: 0.4rem;
        padding-bottom: 0.75rem;
        border-bottom: 1px solid var(--line);
    }

    .metric-card {
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 0.85rem 0.9rem;
        background: rgba(13, 20, 31, 0.65);
        margin-bottom: 0.7rem;
    }

    .metric-label {
        color: #8ba3bc;
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.14rem;
        margin-bottom: 0.25rem;
    }

    .metric-value {
        color: #f5fbff;
        font-size: 1.4rem;
        font-weight: 700;
        line-height: 1.1;
    }

    .metric-sub {
        color: #92b3d1;
        font-size: 0.8rem;
        margin-top: 0.28rem;
    }

    .stSlider [data-baseweb="slider"] {
        margin-top: 0.2rem;
        margin-bottom: 0.95rem;
    }

    .stSlider label p {
        color: #d7ebff !important;
        font-size: 0.87rem !important;
        letter-spacing: 0.02rem;
    }

    .stSlider [role="slider"] {
        box-shadow: 0 0 0 4px rgba(88, 217, 255, 0.14) !important;
        border: none !important;
    }

    .orb-panel {
        min-height: 620px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .orb-stage-wrap {
        flex: 1 1 auto;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        padding: 0.15rem 0 0.2rem;
    }

    .orb-stage {
        position: relative;
        width: 100%;
        min-height: 560px;
        border-radius: 28px;
        background:
            radial-gradient(500px 280px at 50% 45%, rgba(81, 154, 255, 0.06), transparent 60%),
            radial-gradient(640px 360px at 50% 56%, rgba(17, 55, 110, 0.12), transparent 70%),
            linear-gradient(180deg, rgba(6,10,17,0.64), rgba(3,7,12,0.82));
        border: 1px solid rgba(148, 198, 255, 0.08);
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;

    }

    .orb-stage.flare-state {
        box-shadow:
            inset 0 0 0 1px rgba(255,255,255,0.02),
            0 0 36px rgba(255, 228, 170, 0.08);
    }

    .orb-stage.solar-state {
        box-shadow:
            inset 0 0 0 1px rgba(255,255,255,0.03),
            0 0 54px rgba(255, 232, 179, 0.14),
            0 0 120px rgba(255, 214, 143, 0.08);
    }

    .solar-bloom {
        position: absolute;
        width: 520px;
        height: 520px;
        border-radius: 50%;
        background: radial-gradient(
            circle at center,
            rgba(255,255,255,0.24) 0%,
            rgba(246,230,174,0.16) 20%,
            rgba(246,230,174,0.08) 42%,
            rgba(246,230,174,0.00) 74%
        );
        filter: blur(18px);
        opacity: calc(var(--solar-factor) * 0.95 + var(--danger-factor) * 0.14);
        transform: scale(calc(0.94 + var(--solar-factor) * 0.12));
        mix-blend-mode: screen;
        pointer-events: none;
    }

    .pressure-rings, .pressure-rings::before, .pressure-rings::after {
        position: absolute;
        border-radius: 50%;
        border: 1px solid rgba(175, 221, 255, 0.07);
        content: "";
        inset: 50%;
        transform: translate(-50%, -50%);
    }

    .pressure-rings {
        width: 390px;
        height: 390px;
        box-shadow: 0 0 35px rgba(82, 155, 255, 0.04);
    }

    .pressure-rings::before {
        width: 500px;
        height: 500px;
        border-color: rgba(156, 218, 255, 0.05);
    }

    .pressure-rings::after {
        width: 630px;
        height: 630px;
        border-color: rgba(255, 255, 255, 0.035);
    }

    .water-field {
        position: absolute;
        width: 760px;
        height: 760px;
        border-radius: 50%;
        background:
            repeating-radial-gradient(circle at center,
                rgba(147, 212, 255, calc(var(--ripple-opacity) * 0.55)) 0px,
                rgba(147, 212, 255, 0.0) 12px,
                rgba(147, 212, 255, 0.0) 24px);
        filter: blur(2px);
        animation: rippleSpin calc(var(--pulse-duration) * 1.65) linear infinite;
        opacity: 0.65;
        mix-blend-mode: screen;
    }

    .orb-envelope {
        position: absolute;
        width: 360px;
        height: 360px;
        border-radius: 50%;
        background:
            radial-gradient(circle at center,
                rgba(255,255,255,0.09) 0%,
                rgba(255,255,255,0.05) 32%,
                rgba(255,255,255,0.015) 60%,
                rgba(255,255,255,0) 72%);
        box-shadow:
            0 0 70px rgba(111, 183, 255, 0.10),
            0 0 150px rgba(89, 167, 255, 0.08);
        animation: envelopeBreathe calc(var(--pulse-duration) * 1.25) ease-in-out infinite;
        opacity: calc(0.32 + var(--flare-intensity) * 0.24 + var(--temp-factor) * 0.20 + var(--danger-factor) * 0.18 + var(--solar-factor) * 0.24);
    }

    .orb-core {
        position: relative;
        width: 280px;
        height: 280px;
        border-radius: 50%;
        background:
            radial-gradient(circle at 34% 30%, rgba(255,255,255,0.92) 0%, rgba(255,255,255,0.30) 14%, transparent 30%),
            radial-gradient(circle at 50% 52%, rgba(255,255,255,0.45) 0%, transparent 40%),
            radial-gradient(circle at 50% 52%, var(--orb-core-inner) 0%, var(--orb-core-mid) 40%, var(--orb-core-outer) 72%, rgba(1,10,24,0.92) 100%);
        box-shadow:
            0 0 calc(34px + var(--temp-factor) * 20px + var(--danger-factor) * 12px + var(--solar-factor) * 22px) var(--glow-mid),
            0 0 calc(110px + var(--temp-factor) * 56px + var(--danger-factor) * 24px + var(--solar-factor) * 48px) var(--glow-outer),
            0 0 calc(170px + var(--temp-factor) * 34px + var(--solar-factor) * 44px) rgba(255,255,255,0.05);
        animation:
            pulseOrb var(--pulse-duration) ease-in-out infinite,
            driftTexture calc(var(--pulse-duration) * 0.7) linear infinite;
        overflow: hidden;
    }

    .orb-core::before {
        content: "";
        position: absolute;
        inset: -8%;
        border-radius: 50%;
        background:
            conic-gradient(
                from 0deg,
                transparent 0deg,
                rgba(255,255,255,0.06) 46deg,
                transparent 92deg,
                rgba(255,255,255,0.08) 160deg,
                transparent 220deg,
                rgba(255,255,255,0.05) 300deg,
                transparent 360deg
            );
        mix-blend-mode: screen;
        filter: blur(7px);
        animation: convection calc(var(--pulse-duration) * 1.3) linear infinite;
        opacity: calc(0.34 + var(--energy-factor) * 0.12 + var(--temp-factor) * 0.20);
    }

    .orb-core::after {
        content: "";
        position: absolute;
        inset: 9%;
        border-radius: 50%;
        background:
            radial-gradient(circle at 35% 40%, rgba(255,255,255,0.26) 0%, transparent 20%),
            radial-gradient(circle at 70% 55%, rgba(255,255,255,0.12) 0%, transparent 18%),
            radial-gradient(circle at 55% 70%, rgba(255,255,255,0.14) 0%, transparent 20%);
        filter: blur(10px);
        animation: internalSurge calc(var(--pulse-duration) * 0.78) ease-in-out infinite alternate;
        opacity: calc(0.42 + var(--flare-intensity) * 0.14 + var(--danger-factor) * 0.10 + var(--solar-factor) * 0.18);
    }

    .flare {
        position: absolute;
        left: 50%;
        top: 50%;
        width: calc(160px + var(--flare-scale) * 36px);
        height: calc(48px + var(--flare-scale) * 12px);
        transform-origin: left center;
        opacity: calc(0.05 + var(--flare-intensity) * 0.72 + var(--temp-factor) * 0.14 + var(--danger-factor) * 0.20 + var(--solar-factor) * 0.22);
        filter: blur(0.5px);
        mix-blend-mode: screen;
        pointer-events: none;
    }

    .flare::before {
        content: "";
        position: absolute;
        left: 0;
        top: 50%;
        width: 100%;
        height: 100%;
        border-top: 2px solid rgba(255,255,255,0.9);
        border-radius: 120px 120px 0 0;
        box-shadow:
            0 0 10px rgba(255,255,255,0.6),
            0 0 26px var(--glow-mid);
        transform: translateY(-50%) scaleX(1) scaleY(1);
    }

    .flare-a {
        transform: translate(-16px, -70px) rotate(-18deg);
        animation: flareArcA calc(var(--pulse-duration) * 1.08) ease-in-out infinite;
    }

    .flare-b {
        transform: translate(-10px, 35px) rotate(26deg);
        animation: flareArcB calc(var(--pulse-duration) * 0.92) ease-in-out infinite;
        animation-delay: 0.22s;
    }

    .flare-c {
        transform: translate(8px, -5px) rotate(162deg);
        animation: flareArcC calc(var(--pulse-duration) * 1.15) ease-in-out infinite;
        animation-delay: 0.1s;
    }

    .center-readout {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.7rem;
        margin-top: 0.45rem;
    }

    .readout {
        border: 1px solid var(--line);
        background: rgba(12, 18, 28, 0.66);
        border-radius: 14px;
        padding: 0.82rem 0.9rem;
    }

    .readout .label {
        color: #87a7c7;
        font-size: 0.74rem;
        text-transform: uppercase;
        letter-spacing: 0.14rem;
        margin-bottom: 0.24rem;
    }

    .readout .value {
        color: #f3faff;
        font-size: 1.0rem;
        font-weight: 700;
        line-height: 1.1;
    }

    .chart-wrap {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: linear-gradient(180deg, rgba(10,16,24,0.92), rgba(7,11,18,0.86));
        padding: 0.75rem;
        margin-top: 0.9rem;
    }

    .chart-title {
        color: #9ec1e2;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.18rem;
        margin: 0.1rem 0 0.55rem 0.2rem;
    }

    .state-banner {
        margin-top: 0.75rem;
        border: 1px solid rgba(154, 208, 255, 0.12);
        border-radius: 14px;
        padding: 0.72rem 0.9rem;
        background: rgba(12, 18, 28, 0.56);
        color: #dfefff;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
    }

    .state-banner .state-kicker {
        font-size: 0.7rem;
        letter-spacing: 0.16rem;
        text-transform: uppercase;
        color: #92b3d1;
        margin-bottom: 0.18rem;
    }

    .state-banner .state-main {
        font-size: 1.02rem;
        font-weight: 700;
        color: #f5fbff;
    }

    .state-banner .state-side {
        font-size: 0.82rem;
        color: #c4dbf1;
        white-space: nowrap;
    }

    @media (max-width: 900px) {
        .block-container {
            padding-top: 0.35rem;
            padding-bottom: 0.55rem;
        }

        .app-title {
            gap: 0.7rem;
            padding-bottom: 0.45rem;
            margin-bottom: 0.2rem;
            align-items: flex-start;
            flex-direction: column;
        }

        .eyebrow {
            font-size: 0.66rem;
            letter-spacing: 0.16rem;
        }

        .title-line {
            font-size: 1.1rem;
        }

        .subtitle-line {
            font-size: 0.78rem;
            max-width: 100%;
            line-height: 1.45;
        }

        .status-pill {
            font-size: 0.7rem;
            padding: 0.38rem 0.7rem;
        }

        .panel-shell,
        .chart-wrap {
            border-radius: 16px;
            padding: 0.72rem;
            margin-top: 0.55rem;
        }

        .panel-title,
        .chart-title {
            font-size: 0.68rem;
            letter-spacing: 0.16rem;
            margin-bottom: 0.6rem;
            padding-bottom: 0.55rem;
        }

        .orb-panel {
            min-height: auto;
        }

        .orb-stage-wrap {
            padding: 0.2rem 0 0.25rem;
        }

        .orb-stage {
            min-height: 430px;
            border-radius: 20px;
        }

        .pressure-rings { width: 270px; height: 270px; }
        .pressure-rings::before { width: 350px; height: 350px; }
        .pressure-rings::after { width: 440px; height: 440px; }
        .water-field { width: 540px; height: 540px; }
        .orb-envelope { width: 260px; height: 260px; }
        .orb-core { width: 210px; height: 210px; }

        .center-readout {
            gap: 0.5rem;
            margin-top: 0.6rem;
        }

        .readout {
            border-radius: 12px;
            padding: 0.62rem 0.65rem;
        }

        .readout .label {
            font-size: 0.62rem;
            letter-spacing: 0.12rem;
        }

        .readout .value {
            font-size: 0.88rem;
        }

        .metric-card {
            border-radius: 12px;
            padding: 0.68rem 0.72rem;
            margin-bottom: 0.55rem;
        }

        .metric-label {
            font-size: 0.66rem;
            letter-spacing: 0.11rem;
        }

        .metric-value {
            font-size: 1.1rem;
        }

        .metric-sub {
            font-size: 0.72rem;
        }

        .state-banner {
            padding: 0.62rem 0.72rem;
            border-radius: 12px;
            margin-top: 0.55rem;
            align-items: flex-start;
            flex-direction: column;
        }

        .state-banner .state-main {
            font-size: 0.92rem;
        }

        .state-banner .state-side {
            font-size: 0.74rem;
            white-space: normal;
        }

        .desktop-only {
            display: none;
        }

        .mobile-only {
            display: block;
        }
    }

    @keyframes pulseOrb {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(calc(1 + var(--pulse-scale))); }
    }

    @keyframes envelopeBreathe {
        0%, 100% { transform: scale(1); opacity: calc(0.36 + var(--flare-intensity) * 0.2); }
        50% { transform: scale(calc(1.03 + var(--pulse-scale) * 0.5)); opacity: calc(0.50 + var(--flare-intensity) * 0.35); }
    }

    @keyframes rippleSpin {
        0% { transform: rotate(0deg) scale(0.985); }
        50% { transform: rotate(180deg) scale(1.01); }
        100% { transform: rotate(360deg) scale(0.985); }
    }

    @keyframes convection {
        0% { transform: rotate(0deg) scale(1); }
        50% { transform: rotate(180deg) scale(1.03); }
        100% { transform: rotate(360deg) scale(1); }
    }

    @keyframes internalSurge {
        0% { transform: translate(-2px, -1px) scale(0.98); }
        100% { transform: translate(2px, 2px) scale(1.05); }
    }

    @keyframes driftTexture {
        0% { filter: saturate(1) brightness(1); }
        50% { filter: saturate(1.04) brightness(calc(1 + var(--flare-intensity) * 0.06)); }
        100% { filter: saturate(1) brightness(1); }
    }

    @keyframes flareArcA {
        0%, 100% { opacity: calc(0.08 + var(--flare-intensity) * 0.50); transform: translate(-16px, -70px) rotate(-18deg) scale(0.88); }
        45% { opacity: calc(0.16 + var(--flare-intensity) * 0.95); transform: translate(-16px, -82px) rotate(-14deg) scale(calc(1 + var(--flare-scale) * 0.08)); }
        65% { opacity: calc(0.09 + var(--flare-intensity) * 0.55); transform: translate(-16px, -72px) rotate(-17deg) scale(0.96); }
    }

    @keyframes flareArcB {
        0%, 100% { opacity: calc(0.06 + var(--flare-intensity) * 0.45); transform: translate(-10px, 35px) rotate(26deg) scale(0.85); }
        40% { opacity: calc(0.14 + var(--flare-intensity) * 0.85); transform: translate(-6px, 44px) rotate(29deg) scale(calc(1 + var(--flare-scale) * 0.10)); }
        70% { opacity: calc(0.10 + var(--flare-intensity) * 0.55); transform: translate(-10px, 36px) rotate(27deg) scale(0.92); }
    }

    @keyframes flareArcC {
        0%, 100% { opacity: calc(0.05 + var(--flare-intensity) * 0.40); transform: translate(8px, -5px) rotate(162deg) scale(0.85); }
        50% { opacity: calc(0.18 + var(--flare-intensity) * 0.88); transform: translate(2px, -6px) rotate(164deg) scale(calc(1 + var(--flare-scale) * 0.12)); }
    }

    @media (max-width: 1200px) {
        .orb-stage { min-height: 500px; }
        .pressure-rings { width: 330px; height: 330px; }
        .pressure-rings::before { width: 430px; height: 430px; }
        .pressure-rings::after { width: 540px; height: 540px; }
        .water-field { width: 650px; height: 650px; }
        .orb-envelope { width: 320px; height: 320px; }
        .orb-core { width: 240px; height: 240px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------
# Utility functions
# ------------------------------------------------------------
def clamp(value, lo, hi):
    return max(lo, min(hi, value))


def lerp(a, b, t):
    return a + (b - a) * t


def hex_to_rgb(hex_color: str):
    hex_color = hex_color.replace("#", "")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(
        int(clamp(rgb[0], 0, 255)),
        int(clamp(rgb[1], 0, 255)),
        int(clamp(rgb[2], 0, 255)),
    )


def blend_hex(c1: str, c2: str, t: float):
    a = hex_to_rgb(c1)
    b = hex_to_rgb(c2)
    return rgb_to_hex(tuple(lerp(a[i], b[i], t) for i in range(3)))


def temperature_color(temp_c: float):
    # Smooth piecewise transition across the required spectrum
    anchors = [
        (1200, "#1242c4"),  # deep blue
        (2000, "#23b8ff"),  # cyan
        (3500, "#dff4ff"),  # blue-white
        (5000, "#ffffff"),  # white
        (6500, "#f6e6ae"),  # white-gold / solar
        (7600, "#ffd27d"),  # hotter solar tint
    ]
    temp_c = clamp(temp_c, anchors[0][0], anchors[-1][0])

    for i in range(len(anchors) - 1):
        t0, c0 = anchors[i]
        t1, c1 = anchors[i + 1]
        if t0 <= temp_c <= t1:
            t = (temp_c - t0) / (t1 - t0)
            return blend_hex(c0, c1, t)

    return anchors[-1][1]


def reaction_model(depth, heavy_water, turbulence, catalyst):
    depth_n = depth / 6000.0
    heavy_n = heavy_water / 100.0
    turb_n = turbulence / 100.0
    cat_n = catalyst / 100.0

    pressure = 1.0 + depth_n * 8.8  # arbitrary deep-sea pressure envelope index

    stability_raw = (
        0.40
        + depth_n * 0.28
        + heavy_n * 0.24
        - turb_n * 0.42
        - cat_n * 0.14
        + (depth_n * heavy_n) * 0.12
        - (cat_n * turb_n) * 0.08
    )
    stability = clamp(stability_raw, 0.03, 0.98)

    reaction_efficiency = clamp(
        0.55 + heavy_n * 0.30 + depth_n * 0.10 - turb_n * 0.18,
        0.18,
        1.18,
    )

    thermal_drive = (
        0.22
        + cat_n * 0.80
        + (1.0 - stability) * 0.22
        + heavy_n * 0.06
        + depth_n * 0.03
    )

    temperature = clamp(
        1200 + thermal_drive * 5200 + turb_n * 220 + max(cat_n - 0.78, 0) * 880,
        1200,
        7600,
    )

    energy_base = (
        280
        + cat_n * 720
        + depth_n * 270
        + heavy_n * 180
        - turb_n * 140
        + reaction_efficiency * 160
    )
    energy_output = max(40, energy_base * (0.62 + stability * 0.65))

    flare_prob = clamp(
        0.06
        + cat_n * 0.48
        + turb_n * 0.28
        + (1.0 - stability) * 0.34
        - heavy_n * 0.12
        - depth_n * 0.08,
        0.02,
        0.98,
    )

    if temperature >= 6300 and flare_prob > 0.56:
        state = "Solar State"
    elif flare_prob >= 0.58 or stability < 0.30:
        state = "Orb Flare"
    elif temperature >= 2700 or energy_output > 730:
        state = "Active"
    else:
        state = "Stable"

    if state == "Solar State":
        flare_class = "Solar State Event"
    elif state == "Orb Flare":
        flare_class = "Major"
    elif flare_prob > 0.32:
        flare_class = "Moderate"
    else:
        flare_class = "Minor"

    return {
        "pressure": pressure,
        "stability": stability,
        "temperature": temperature,
        "energy_output": energy_output,
        "flare_prob": flare_prob,
        "reaction_efficiency": reaction_efficiency,
        "state": state,
        "flare_class": flare_class,
    }


def make_history(depth, heavy_water, turbulence, catalyst, outputs):
    # Deterministic history. Reruns with new sliders create a visibly different but stable series.
    seed = int(depth * 0.4 + heavy_water * 3.1 + turbulence * 5.7 + catalyst * 7.3) % (2**32 - 1)
    rng = np.random.default_rng(seed)

    points = 64
    x = np.arange(points)

    base_energy = outputs["energy_output"]
    stability = outputs["stability"]
    flare_prob = outputs["flare_prob"]
    temperature = outputs["temperature"]

    smooth_factor = clamp(0.2 + stability * 0.9, 0.18, 1.0)
    noise_scale = lerp(48, 8, stability) + turbulence * 0.28
    wave = np.sin(np.linspace(0, math.pi * (1.1 + catalyst / 70.0), points)) * (22 + catalyst * 0.15)
    drift = np.linspace(-18, 24 + catalyst * 0.12, points)
    energy_series = base_energy + wave + drift + rng.normal(0, noise_scale, points)

    # Smooth with stability/depth
    kernel_size = int(lerp(3, 11, smooth_factor))
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel = np.ones(kernel_size) / kernel_size
    energy_smoothed = np.convolve(energy_series, kernel, mode="same")
    energy_final = np.clip(energy_smoothed, 30, None)

    # Flare events
    expected_events = int(round(2 + flare_prob * 10))
    possible_ix = np.arange(5, points - 5)
    flare_ix = np.sort(rng.choice(possible_ix, size=min(expected_events, len(possible_ix)), replace=False))

    flare_levels = []
    for idx in flare_ix:
        local_intensity = clamp(
            flare_prob * 1.2
            + (temperature - 1200) / 6400 * 0.35
            + rng.uniform(-0.08, 0.12),
            0.04,
            1.0,
        )
        if local_intensity > 0.82:
            flare_levels.append("Solar State Event")
        elif local_intensity > 0.62:
            flare_levels.append("Orb Flare")
        elif local_intensity > 0.38:
            flare_levels.append("Moderate")
        else:
            flare_levels.append("Minor")
        spike = 40 + local_intensity * 220
        energy_final[idx: min(points, idx + 2)] += spike

    timeline = pd.DataFrame({
        "t": x,
        "energy": energy_final,
        "temperature_proxy": np.clip(
            (temperature - 1200) / 6400 * 100 + rng.normal(0, 2.0 + (1 - stability) * 8, points),
            0,
            100,
        ),
    })

    flare_df = pd.DataFrame({
        "t": flare_ix,
        "flare_label": flare_levels,
        "flare_power": [
            {"Minor": 0.30, "Moderate": 0.52, "Orb Flare": 0.78, "Solar State Event": 1.00}[lv]
            for lv in flare_levels
        ],
    })

    return timeline, flare_df


def build_temp_gauge(temp_c, color_hex):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=temp_c,
            number={"suffix": " °C", "font": {"size": 26, "color": "#f5fbff"}},
            gauge={
                "axis": {"range": [1200, 7600], "tickwidth": 0, "tickcolor": "#8fb2d8"},
                "bar": {"color": color_hex, "thickness": 0.36},
                "bgcolor": "rgba(255,255,255,0.04)",
                "borderwidth": 0,
                "steps": [
                    {"range": [1200, 2000], "color": "rgba(18,66,196,0.22)"},
                    {"range": [2000, 3500], "color": "rgba(35,184,255,0.18)"},
                    {"range": [3500, 5000], "color": "rgba(223,244,255,0.18)"},
                    {"range": [5000, 6500], "color": "rgba(255,255,255,0.14)"},
                    {"range": [6500, 7600], "color": "rgba(246,230,174,0.20)"},
                ],
                "threshold": {
                    "line": {"color": "#ffffff", "width": 3},
                    "thickness": 0.8,
                    "value": temp_c,
                },
            },
            domain={"x": [0, 1], "y": [0, 1]},
        )
    )
    fig.update_layout(
        height=220,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#cfe7ff", "family": "Arial"},
    )
    return fig


def build_energy_gauge(value, color_hex):
    fig = go.Figure(
        go.Indicator(
            mode="number+gauge",
            value=value,
            number={"suffix": " GW", "font": {"size": 28, "color": "#f7fbff"}},
            gauge={
                "shape": "bullet",
                "axis": {"range": [0, 1400]},
                "bar": {"color": color_hex},
                "steps": [
                    {"range": [0, 420], "color": "rgba(50,91,150,0.20)"},
                    {"range": [420, 900], "color": "rgba(76,154,224,0.18)"},
                    {"range": [900, 1400], "color": "rgba(241,227,168,0.20)"},
                ],
                "bgcolor": "rgba(255,255,255,0.03)",
                "borderwidth": 0,
            },
        )
    )
    fig.update_layout(
        height=110,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#d7ebff", "family": "Arial"},
    )
    return fig


def build_energy_chart(timeline, color_hex):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=timeline["t"],
            y=timeline["energy"],
            mode="lines",
            line={"width": 3, "color": color_hex},
            fill="tozeroy",
            fillcolor="rgba(88, 217, 255, 0.10)",
            name="Energy Output",
        )
    )
    fig.update_layout(
        height=215,
        margin=dict(l=10, r=10, t=8, b=8),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title=None,
            showgrid=True,
            gridcolor="rgba(154, 208, 255, 0.08)",
            zeroline=False,
            showline=False,
            tickfont={"color": "#85a4c2"},
        ),
        yaxis=dict(
            title="GW",
            showgrid=True,
            gridcolor="rgba(154, 208, 255, 0.08)",
            zeroline=False,
            tickfont={"color": "#85a4c2"},
        ),
        showlegend=False,
        font={"color": "#d8ecff"},
    )
    return fig


def build_flare_chart(flare_df):
    color_map = {
        "Minor": "#58d9ff",
        "Moderate": "#8fe8ff",
        "Orb Flare": "#ffffff",
        "Solar State Event": "#f6e6ae",
    }
    symbol_map = {
        "Minor": "circle",
        "Moderate": "diamond",
        "Orb Flare": "x",
        "Solar State Event": "star",
    }

    fig = go.Figure()
    for label in ["Minor", "Moderate", "Orb Flare", "Solar State Event"]:
        subset = flare_df[flare_df["flare_label"] == label]
        if len(subset) == 0:
            continue
        fig.add_trace(
            go.Scatter(
                x=subset["t"],
                y=subset["flare_power"],
                mode="markers",
                marker={
                    "size": 14 if label != "Solar State Event" else 18,
                    "symbol": symbol_map[label],
                    "color": color_map[label],
                    "line": {"width": 1, "color": "#dff4ff"},
                },
                name=label,
            )
        )

    fig.update_layout(
        height=205,
        margin=dict(l=10, r=10, t=8, b=8),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title=None,
            showgrid=True,
            gridcolor="rgba(154, 208, 255, 0.08)",
            tickfont={"color": "#85a4c2"},
            zeroline=False,
        ),
        yaxis=dict(
            title="Flare Class",
            tickmode="array",
            tickvals=[0.30, 0.52, 0.78, 1.00],
            ticktext=["Minor", "Moderate", "Orb Flare", "Solar"],
            range=[0.15, 1.08],
            showgrid=True,
            gridcolor="rgba(154, 208, 255, 0.08)",
            tickfont={"color": "#85a4c2"},
            zeroline=False,
        ),
        legend=dict(
            orientation="h",
            x=0,
            y=1.12,
            font={"size": 10, "color": "#a8c5df"},
            bgcolor="rgba(0,0,0,0)",
        ),
        font={"color": "#d8ecff"},
    )
    return fig


def state_label(stability, flare_prob, temperature):
    if temperature >= 6300 and flare_prob > 0.56:
        return "Solar Phase"
    if flare_prob >= 0.58 or stability < 0.30:
        return "Flare State"
    if stability >= 0.68:
        return "Stable"
    return "Active"


def chart_config():
    return {
        "displayModeBar": False,
        "responsive": True,
        "displaylogo": False,
        "scrollZoom": False,
    }


def orb_palette(temp_c: float):
    temp_factor = clamp((temp_c - 1200) / 6400, 0.0, 1.0)
    base = temperature_color(temp_c)
    mid = blend_hex(base, "#ffffff", 0.22 + temp_factor * 0.18)
    inner = blend_hex(base, "#ffffff", 0.44 + temp_factor * 0.26)
    glow = blend_hex(base, "#ffffff", 0.20 + temp_factor * 0.45)
    return temp_factor, base, mid, inner, glow


def get_state_banner(state_name, stability_pct, flare_prob, energy_output):
    if state_name == "Solar State":
        return ("Solar State", "White-gold overdrive", f"{energy_output:,.0f} GW crest")
    if state_name == "Orb Flare" or flare_prob >= 0.60:
        return ("Orb Flare", "Envelope strain rising", f"{flare_prob*100:,.0f}% flare probability")
    if stability_pct < 50:
        return ("Active", "Containment tension detected", f"{stability_pct:,.0f}% stability")
    return ("Stable", "Pressure envelope holding", f"{energy_output:,.0f} GW steady")


# ------------------------------------------------------------
# Inputs
# ------------------------------------------------------------
st.markdown(
    """
    <div class="app-title">
        <div class="app-title-left">
            <div class="eyebrow">Deep-Ocean Plasma Observatory</div>
            <div class="title-line">WΔSP Command</div>
            <div class="subtitle-line">
                Single-screen command interface for the H₂OΔ Reaction. Adjust environmental conditions and monitor a stationary underwater stellar pyrostate in real time.
            </div>
        </div>
        <div class="status-pill">Wave-Delta Stellar Pyrostate Monitoring</div>
    </div>
    """,
    unsafe_allow_html=True,
)


left_col, center_col, right_col = st.columns([1.0, 1.55, 1.0], gap="large")

depth_default = int(st.session_state.get("mobile_depth", 3400))
heavy_water_default = int(st.session_state.get("mobile_heavy_water", 58))
turbulence_default = int(st.session_state.get("mobile_turbulence", 24))
catalyst_default = int(st.session_state.get("mobile_catalyst", 62))

with left_col:
    st.markdown('<div class="panel-title">Control Inputs</div>', unsafe_allow_html=True)

    depth = st.slider("Depth", 0, 6000, depth_default, 50)
    heavy_water = st.slider("Heavy Water %", 0, 100, heavy_water_default, 1)
    turbulence = st.slider("Turbulence", 0, 100, turbulence_default, 1)
    catalyst = st.slider("Catalyst", 0, 100, catalyst_default, 1)

    outputs = reaction_model(depth, heavy_water, turbulence, catalyst)
    state_name = state_label(outputs["stability"], outputs["flare_prob"], outputs["temperature"])

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Pressure Envelope</div>
            <div class="metric-value">{outputs["pressure"]:.2f} PΔ</div>
            <div class="metric-sub">Depth-stabilized containment field</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">Reaction Quality</div>
            <div class="metric-value">{outputs["reaction_efficiency"]*100:,.0f}%</div>
            <div class="metric-sub">Heavy water refinement efficiency</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">Core State</div>
            <div class="metric-value">{state_name}</div>
            <div class="metric-sub">H₂OΔ phase interpretation</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# Derived visual variables
# ------------------------------------------------------------
temperature = outputs["temperature"]
stability_pct = outputs["stability"] * 100
energy_output = outputs["energy_output"]
flare_prob = outputs["flare_prob"]

temp_factor, orb_color, orb_mid, orb_inner, glow_outer = orb_palette(temperature)

pulse_scale = lerp(0.018, 0.078, 1.0 - outputs["stability"])
pulse_duration = lerp(4.0, 1.45, 1.0 - outputs["stability"])
flare_intensity = clamp(flare_prob * 0.95 + max((temperature - 6000) / 1600, 0) * 0.35, 0.06, 1.0)
solar_factor = clamp(max(temperature - 6100, 0) / 1500 + (0.28 if outputs["state"] == "Solar State" else 0.0), 0.0, 1.0)
danger_factor = clamp(flare_prob * 0.55 + max(0.42 - outputs["stability"], 0) * 1.2 + solar_factor * 0.45, 0.0, 1.0)
flare_scale = lerp(0.18, 1.00, clamp(flare_intensity + danger_factor * 0.18 + solar_factor * 0.12, 0.0, 1.0))
ripple_opacity = lerp(0.04, 0.18, 1.0 - outputs["stability"])
energy_factor = clamp((energy_output - 200) / 1100, 0.08, 1.0)

state_banner_title, state_banner_text, state_banner_side = get_state_banner(
    outputs["state"], stability_pct, flare_prob, energy_output
)


timeline, flare_df = make_history(depth, heavy_water, turbulence, catalyst, outputs)

with center_col:
    st.markdown('<div class="panel-title">WΔSP Core</div>', unsafe_allow_html=True)

    stage_state_class = "solar-state" if outputs["state"] == "Solar State" else ("flare-state" if (outputs["state"] == "Orb Flare" or flare_prob >= 0.60 or stability_pct < 38) else "")

    orb_html = f"""
    <div class="orb-stage-wrap">
        <div class="orb-stage {stage_state_class}"
            style="
                --orb-core-inner: {orb_inner};
                --orb-core-mid: {orb_mid};
                --orb-core-outer: {orb_color};
                --glow-mid: {orb_mid};
                --glow-outer: {glow_outer};
                --temp-factor: {temp_factor:.3f};
                --danger-factor: {danger_factor:.3f};
                --solar-factor: {solar_factor:.3f};
                --pulse-scale: {pulse_scale:.4f};
                --pulse-duration: {pulse_duration:.3f}s;
                --flare-intensity: {flare_intensity:.3f};
                --flare-scale: {flare_scale:.3f};
                --ripple-opacity: {ripple_opacity:.3f};
                --energy-factor: {energy_factor:.3f};
            ">
            <div class="water-field"></div>
            <div class="pressure-rings"></div>
            <div class="solar-bloom"></div>
            <div class="orb-envelope"></div>
            <div class="flare flare-a"></div>
            <div class="flare flare-b"></div>
            <div class="flare flare-c"></div>
            <div class="orb-core"></div>
        </div>
    </div>

    <div class="center-readout">
        <div class="readout">
            <div class="label">Temperature</div>
            <div class="value">{temperature:,.0f} °C</div>
        </div>
        <div class="readout">
            <div class="label">Flare Probability</div>
            <div class="value">{flare_prob*100:,.0f}%</div>
        </div>
        <div class="readout">
            <div class="label">State</div>
            <div class="value">{outputs["state"]}</div>
        </div>
    </div>
    """
    st.markdown(orb_html, unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="state-banner">
            <div>
                <div class="state-kicker">State Event</div>
                <div class="state-main">{state_banner_title} · {state_banner_text}</div>
            </div>
            <div class="state-side">{state_banner_side}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right_col:
    st.markdown('<div class="panel-title">Live Telemetry</div>', unsafe_allow_html=True)

    st.plotly_chart(build_temp_gauge(temperature, orb_color), use_container_width=True, config=chart_config(), key="desktop_temp_gauge")

    stability_band = (
        "Stable" if stability_pct >= 68 else
        "Active" if stability_pct >= 45 else
        "Volatile" if stability_pct >= 28 else
        "Flare State"
    )
    if outputs["state"] == "Solar State":
        stability_band = "Solar Phase"

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Stability</div>
            <div class="metric-value">{stability_pct:,.0f}%</div>
            <div class="metric-sub">{stability_band}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">Flare Class</div>
            <div class="metric-value">{outputs["flare_class"]}</div>
            <div class="metric-sub">Recent envelope behavior classification</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.plotly_chart(build_energy_gauge(energy_output, orb_color), use_container_width=True, config=chart_config(), key="desktop_energy_gauge")




# ------------------------------------------------------------
# Bottom charts
# ------------------------------------------------------------
bottom_left, bottom_right = st.columns(2, gap="large")

with bottom_left:
    st.markdown('<div class="chart-title">Flare Timeline</div>', unsafe_allow_html=True)
    st.plotly_chart(build_flare_chart(flare_df), use_container_width=True, config=chart_config(), key="flare_timeline_chart")

with bottom_right:
    st.markdown('<div class="chart-title">Energy Output</div>', unsafe_allow_html=True)
    st.plotly_chart(build_energy_chart(timeline, orb_color), use_container_width=True, config=chart_config(), key="energy_output_chart")


# ------------------------------------------------------------
# Footer strip
# ------------------------------------------------------------
st.markdown(
    f"""
    <div style="
        margin-top:0.95rem;
        border-top:1px solid rgba(154,208,255,0.10);
        padding-top:0.7rem;
        display:flex;
        gap:1rem;
        justify-content:space-between;
        flex-wrap:wrap;
        color:#88a8c6;
        font-size:0.82rem;">
        <div>H₂OΔ Reaction Model: depth-stabilized pyrostate / catalyst-driven thermal excitation</div>
        <div>Current Envelope: {outputs["pressure"]:.2f} PΔ</div>
        <div>Orb Color Sync: {orb_color.upper()}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
