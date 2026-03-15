"""
Dark theme CSS styling for the Document Intelligence Platform
Enhanced with advanced animations, glassmorphism 2.0, and holographic effects
"""

DARK_THEME_CSS = """
<style>
    /* ── KEYFRAME ANIMATIONS ── */
    @keyframes gradientShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(28px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeIn {
        from { opacity: 0; }
        to   { opacity: 1; }
    }
    @keyframes slideInLeft {
        from { opacity: 0; transform: translateX(-36px); }
        to   { opacity: 1; transform: translateX(0); }
    }
    @keyframes slideInRight {
        from { opacity: 0; transform: translateX(36px); }
        to   { opacity: 1; transform: translateX(0); }
    }
    @keyframes zoomIn {
        from { opacity: 0; transform: scale(0.88); }
        to   { opacity: 1; transform: scale(1); }
    }
    @keyframes pulse {
        0%, 100% { box-shadow: 0 0 6px currentColor; }
        50%       { box-shadow: 0 0 18px currentColor, 0 0 36px rgba(0,212,170,0.35); }
    }
    @keyframes shimmer {
        0%   { background-position: -200% center; }
        100% { background-position:  200% center; }
    }
    @keyframes glow {
        0%, 100% {
            text-shadow: 0 0 10px rgba(0,212,170,0.5), 0 0 20px rgba(0,153,204,0.3);
        }
        50% {
            text-shadow: 0 0 24px rgba(0,212,170,0.95), 0 0 48px rgba(0,153,204,0.6),
                         0 0 72px rgba(102,252,241,0.3), 0 0 96px rgba(167,139,250,0.15);
        }
    }
    @keyframes floatUpDown {
        0%, 100% { transform: translateY(0px); }
        50%       { transform: translateY(-7px); }
    }
    @keyframes borderGlow {
        0%, 100% { border-color: #00d4aa; box-shadow: 0 0 8px rgba(0,212,170,0.4); }
        50%       { border-color: #66fcf1; box-shadow: 0 0 24px rgba(102,252,241,0.7); }
    }
    @keyframes holographic {
        0%   { background-position: 0% 0%; }
        25%  { background-position: 100% 0%; }
        50%  { background-position: 100% 100%; }
        75%  { background-position: 0% 100%; }
        100% { background-position: 0% 0%; }
    }
    @keyframes orbFloat {
        0%, 100% { transform: translate(0, 0) scale(1); opacity: 0.12; }
        33%       { transform: translate(40px, -60px) scale(1.15); opacity: 0.22; }
        66%       { transform: translate(-25px, 25px) scale(0.88); opacity: 0.16; }
    }
    @keyframes orbFloat2 {
        0%, 100% { transform: translate(0, 0) scale(1); opacity: 0.10; }
        33%       { transform: translate(-50px, 40px) scale(1.2); opacity: 0.20; }
        66%       { transform: translate(30px, -30px) scale(0.85); opacity: 0.14; }
    }
    @keyframes dotPulse {
        0%, 80%, 100% { transform: scale(0.7); opacity: 0.3; }
        40%            { transform: scale(1.3); opacity: 1; }
    }
    @keyframes scanlineMove {
        0%   { transform: translateY(-100%); opacity: 0; }
        10%  { opacity: 1; }
        90%  { opacity: 1; }
        100% { transform: translateY(100vh); opacity: 0; }
    }
    @keyframes headerGlow {
        0%   { background-position: 0% 50%; filter: brightness(1); }
        50%  { background-position: 100% 50%; filter: brightness(1.15); }
        100% { background-position: 0% 50%; filter: brightness(1); }
    }
    @keyframes spinOrbit {
        from { transform: rotate(0deg); }
        to   { transform: rotate(360deg); }
    }
    @keyframes ripple {
        0%   { transform: scale(1); opacity: 0.6; }
        100% { transform: scale(2.5); opacity: 0; }
    }
    @keyframes shineSlide {
        0%   { left: -60%; }
        100% { left: 130%; }
    }
    @keyframes borderRotate {
        0%   { --angle: 0deg; }
        100% { --angle: 360deg; }
    }

    /* ── BASE BACKGROUND ── */
    .main {
        background:
            radial-gradient(ellipse at 15% 40%, rgba(0,212,170,0.07) 0%, transparent 55%),
            radial-gradient(ellipse at 85% 15%, rgba(0,153,204,0.07) 0%, transparent 55%),
            radial-gradient(ellipse at 55% 85%, rgba(157,78,221,0.05) 0%, transparent 50%),
            radial-gradient(ellipse at top left, #0d1b2a 0%, #0a0e1a 55%, #060810 100%);
        color: #e2e8f0;
        min-height: 100vh;
        position: relative;
        overflow-x: hidden;
    }

    /* Floating ambient orbs */
    .main::before {
        content: '';
        position: fixed;
        width: 700px;
        height: 700px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(0,212,170,0.055) 0%, transparent 70%);
        top: -150px;
        right: -150px;
        animation: orbFloat 22s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }
    .main::after {
        content: '';
        position: fixed;
        width: 500px;
        height: 500px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(157,78,221,0.045) 0%, transparent 70%);
        bottom: -80px;
        left: -80px;
        animation: orbFloat2 28s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }

    /* ── HEADER ── */
    .main-header {
        font-size: 3.4rem;
        font-weight: 900;
        text-align: center;
        letter-spacing: -1.5px;
        background: linear-gradient(270deg, #00f5ff, #00d4aa, #0099cc, #a78bfa, #66fcf1, #00d4aa, #00f5ff);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: headerGlow 7s ease infinite, glow 3.5s ease-in-out infinite;
        margin-bottom: 0.25rem;
        padding: 0.6rem 0;
        position: relative;
    }
    .sub-header {
        font-size: 0.95rem;
        color: rgba(136,211,206,0.75);
        text-align: center;
        font-weight: 400;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-bottom: 1.8rem;
        animation: fadeIn 1.6s ease-out;
    }

    /* ── GLASS CARDS (2.0) ── */
    .glass-card {
        background: rgba(255, 255, 255, 0.025);
        backdrop-filter: blur(20px) saturate(200%);
        -webkit-backdrop-filter: blur(20px) saturate(200%);
        border: 1px solid rgba(0, 212, 170, 0.18);
        border-radius: 22px;
        padding: 1.7rem;
        margin-bottom: 1.2rem;
        box-shadow:
            0 8px 40px rgba(0, 0, 0, 0.45),
            inset 0 1px 0 rgba(255,255,255,0.07),
            inset 0 -1px 0 rgba(0,0,0,0.15);
        animation: fadeInUp 0.65s cubic-bezier(0.175,0.885,0.32,1.1);
        transition: transform 0.4s cubic-bezier(0.175,0.885,0.32,1.275), box-shadow 0.4s ease, border-color 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    /* shimmer line on top */
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0; left: -100%; right: auto;
        width: 60%;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(0,212,170,0.6), transparent);
        animation: shineSlide 4s ease-in-out infinite;
    }
    .glass-card:hover {
        transform: translateY(-8px) scale(1.008);
        box-shadow:
            0 24px 60px rgba(0, 212, 170, 0.18),
            0 0 40px rgba(0,153,204,0.12),
            inset 0 1px 0 rgba(255,255,255,0.1);
        border-color: rgba(0,212,170,0.38);
    }

    /* ── METRIC CARDS ── */
    .metric-card {
        background: linear-gradient(145deg, rgba(28,36,50,0.97), rgba(9,11,18,0.99));
        padding: 1.3rem 1.5rem;
        border-radius: 16px;
        border-left: 3px solid #00d4aa;
        border-top: 1px solid rgba(0,212,170,0.14);
        margin-bottom: 1rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.4), 0 0 0 1px rgba(0,212,170,0.07);
        animation: slideInLeft 0.55s cubic-bezier(0.175,0.885,0.32,1.1);
        transition: all 0.35s cubic-bezier(0.175,0.885,0.32,1.275);
        position: relative;
        overflow: hidden;
    }
    .metric-card::after {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, rgba(0,212,170,0.04) 0%, transparent 65%);
        pointer-events: none;
    }
    .metric-card:hover {
        border-left-color: #66fcf1;
        border-left-width: 4px;
        box-shadow:
            0 10px 35px rgba(0,212,170,0.22),
            0 0 25px rgba(0,212,170,0.12),
            0 0 0 1px rgba(102,252,241,0.18);
        transform: translateX(7px) translateY(-3px);
    }
    .metric-card h3 {
        font-size: 1.75rem;
        font-weight: 700;
        color: #00d4aa;
        margin: 0.25rem 0 0;
        text-shadow: 0 0 12px rgba(0,212,170,0.45);
    }

    /* ── STATUS BOXES ── */
    .success-box {
        background: linear-gradient(135deg, rgba(18,55,34,0.88), rgba(10,24,16,0.92));
        border: 1px solid rgba(0,212,170,0.35);
        border-radius: 14px;
        padding: 1.1rem 1.4rem;
        margin: 0.8rem 0;
        color: #7effd4;
        animation: fadeIn 0.5s ease;
        position: relative;
        overflow: hidden;
    }
    .success-box::before {
        content: '';
        position: absolute;
        inset: 0;
        border-radius: 14px;
        background: linear-gradient(135deg, rgba(0,212,170,0.06) 0%, transparent 60%);
        pointer-events: none;
    }
    .warning-box {
        background: linear-gradient(135deg, rgba(60,48,20,0.88), rgba(35,28,10,0.92));
        border: 1px solid rgba(255,215,0,0.38);
        border-radius: 14px;
        padding: 1.1rem 1.4rem;
        margin: 0.8rem 0;
        color: #ffd700;
        animation: fadeIn 0.5s ease;
    }

    /* ── RESPONSE BOX (holographic border) ── */
    .response-box {
        background: linear-gradient(145deg, rgba(7,10,22,0.99), rgba(3,5,12,0.99));
        border: 1px solid transparent;
        border-radius: 22px;
        padding: 2.2rem 2rem;
        margin: 1rem 0;
        color: #e2e8f0;
        line-height: 1.95;
        min-height: 200px;
        width: 100%;
        overflow-y: auto;
        box-shadow:
            0 0 0 1px rgba(0,245,255,0.22),
            0 0 35px rgba(0,212,170,0.1),
            0 20px 60px rgba(0,0,0,0.65),
            inset 0 1px 0 rgba(255,255,255,0.04),
            inset 0 0 50px rgba(0,212,170,0.025);
        animation: zoomIn 0.5s cubic-bezier(0.175,0.885,0.32,1.275);
        position: relative;
    }
    /* animated holographic gradient border */
    .response-box::before {
        content: '';
        position: absolute;
        inset: 0;
        border-radius: 22px;
        padding: 1px;
        background: linear-gradient(135deg, #00f5ff, #0055ff, #9d4edd, #ff6b9d, #00d4aa, #00f5ff);
        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        pointer-events: none;
        animation: holographic 10s linear infinite;
        background-size: 400% 400%;
        opacity: 0.75;
    }
    /* label tag */
    .response-box::after {
        content: '✦ AI Analysis';
        position: absolute;
        top: -13px;
        left: 22px;
        background: linear-gradient(135deg, #091018, #0d1b2a);
        color: #00d4aa;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 1.8px;
        padding: 3px 12px;
        border-radius: 20px;
        border: 1px solid rgba(0,212,170,0.45);
        text-transform: uppercase;
    }

    /* ── SOURCE BOX ── */
    .source-box {
        background: linear-gradient(135deg, rgba(28,32,52,0.75), rgba(16,18,30,0.88));
        border: 1px solid rgba(70,78,128,0.38);
        border-radius: 13px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        color: #c8cad2;
        font-size: 0.88rem;
        line-height: 1.78;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .source-box::before {
        content: '';
        position: absolute;
        left: 0; top: 0; bottom: 0;
        width: 3px;
        background: linear-gradient(180deg, #00d4aa, #0099cc, #9d4edd);
        border-radius: 3px 0 0 3px;
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    .source-box:hover {
        border-color: rgba(0,212,170,0.38);
        background: linear-gradient(135deg, rgba(32,38,60,0.9), rgba(18,22,38,0.95));
        transform: translateX(4px);
    }
    .source-box:hover::before { opacity: 1; }

    /* ── UPLOAD SECTION ── */
    .upload-section {
        background: linear-gradient(145deg, rgba(20,28,42,0.65), rgba(8,10,18,0.88));
        padding: 3.2rem 2.5rem;
        border-radius: 22px;
        border: 2px dashed rgba(0,212,170,0.32);
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeInUp 0.75s ease;
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }
    .upload-section:hover {
        border-color: rgba(102,252,241,0.55);
        background: linear-gradient(145deg, rgba(24,34,50,0.85), rgba(10,13,22,0.95));
        transform: scale(1.012);
        box-shadow: 0 12px 40px rgba(0,212,170,0.12), 0 0 60px rgba(0,212,170,0.05);
    }

    /* ── BUTTONS ── */
    .stButton > button {
        background: linear-gradient(135deg, #00d4aa 0%, #0099cc 55%, #0077bb 100%) !important;
        background-size: 200% 200% !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.65rem 1.5rem !important;
        font-weight: 700 !important;
        font-size: 0.88rem !important;
        letter-spacing: 0.5px !important;
        transition: all 0.3s cubic-bezier(0.4,0,0.2,1) !important;
        box-shadow: 0 4px 18px rgba(0,212,170,0.32), 0 0 0 1px rgba(0,212,170,0.14) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    /* shine sweep */
    .stButton > button::after {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: -80% !important;
        width: 55% !important;
        height: 100% !important;
        background: linear-gradient(120deg, transparent, rgba(255,255,255,0.18), transparent) !important;
        transform: skewX(-20deg) !important;
        transition: left 0.5s ease !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #00f5cb 0%, #00b8e6 50%, #0099cc 100%) !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 32px rgba(0,212,170,0.48), 0 0 24px rgba(0,212,170,0.22) !important;
    }
    .stButton > button:hover::after { left: 130% !important; }
    .stButton > button:active {
        transform: translateY(0) scale(0.97) !important;
        box-shadow: 0 2px 10px rgba(0,212,170,0.3) !important;
    }

    /* ── INPUTS ── */
    .stTextInput input,
    .stTextArea textarea {
        background: rgba(16,22,36,0.97) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(60,145,140,0.48) !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
        font-size: 0.94rem !important;
        line-height: 1.65 !important;
    }
    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: #00d4aa !important;
        box-shadow: 0 0 0 3px rgba(0,212,170,0.16), 0 0 24px rgba(0,212,170,0.1) !important;
        background: rgba(16,22,36,1) !important;
    }

    /* ── EXPANDER ── */
    .stExpander {
        background: rgba(16,22,36,0.82) !important;
        border: 1px solid rgba(60,145,140,0.28) !important;
        border-radius: 14px !important;
        transition: all 0.3s ease !important;
    }
    .stExpander:hover {
        border-color: rgba(0,212,170,0.48) !important;
        box-shadow: 0 4px 16px rgba(0,212,170,0.08) !important;
    }

    /* ── STATUS INDICATOR ── */
    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
        vertical-align: middle;
    }
    .status-online {
        background-color: #00ff88;
        box-shadow: 0 0 8px #00ff88, 0 0 18px rgba(0,255,136,0.45);
        animation: pulse 2s ease-in-out infinite;
        color: #00ff88;
    }
    .status-offline {
        background-color: #ff4466;
        box-shadow: 0 0 8px #ff4466, 0 0 18px rgba(255,68,102,0.45);
        color: #ff4466;
    }

    /* ── CHAT BUBBLES ── */
    .chat-bubble {
        border-radius: 16px;
        padding: 1rem 1.3rem;
        margin: 0.55rem 0;
        animation: fadeInUp 0.45s ease;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .chat-question {
        background: linear-gradient(135deg, rgba(0,212,170,0.08), rgba(0,153,204,0.05));
        border: 1px solid rgba(0,212,170,0.22);
        border-left: 3px solid #00d4aa;
    }
    .chat-answer {
        background: linear-gradient(135deg, rgba(22,28,48,0.85), rgba(12,16,30,0.92));
        border: 1px solid rgba(76,201,240,0.18);
        border-left: 3px solid #4cc9f0;
    }
    .chat-bubble:hover { transform: translateX(5px); }

    /* ── VOICE CONTROLS ── */
    .voice-controls {
        background: linear-gradient(135deg, rgba(38,22,65,0.72), rgba(16,12,34,0.92));
        padding: 1.6rem;
        border-radius: 22px;
        border: 1px solid rgba(138,43,226,0.38);
        margin: 1rem 0;
        animation: fadeInUp 0.6s ease;
        backdrop-filter: blur(14px);
    }
    .voice-active {
        background: linear-gradient(135deg, rgba(18,55,34,0.88), rgba(10,24,16,0.92));
        border: 2px solid #00ff88;
        animation: borderGlow 1.5s ease-in-out infinite;
    }
    .premium-voice {
        background: linear-gradient(135deg, rgba(65,18,100,0.72), rgba(38,22,65,0.92));
        border: 1px solid rgba(255,107,107,0.45);
        padding: 1.6rem;
        border-radius: 22px;
        margin: 1rem 0;
        backdrop-filter: blur(14px);
    }
    .voice-option {
        padding: 0.8rem 1rem;
        margin: 0.3rem 0;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.28s ease;
        border: 1px solid rgba(60,145,140,0.3);
    }
    .voice-option:hover {
        background: linear-gradient(135deg, rgba(45,48,71,0.82), rgba(26,28,43,0.92));
        border-color: rgba(138,43,226,0.65);
        transform: translateX(7px);
        box-shadow: 0 5px 14px rgba(138,43,226,0.2);
    }
    .voice-option.selected {
        background: linear-gradient(135deg, rgba(65,18,100,0.82), rgba(38,22,65,0.92));
        border-color: #ff6b6b;
    }

    /* ── SIDEBAR ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(8,12,20,0.99) 0%, rgba(4,6,12,0.99) 100%) !important;
        border-right: 1px solid rgba(0,212,170,0.1) !important;
        backdrop-filter: blur(24px) !important;
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1rem; }

    /* ── TABS ── */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(8,12,20,0.92) !important;
        border-radius: 14px !important;
        padding: 5px !important;
        gap: 5px !important;
        border: 1px solid rgba(0,212,170,0.1) !important;
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.03) !important;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px !important;
        color: rgba(136,211,206,0.65) !important;
        font-weight: 500 !important;
        padding: 0.5rem 1.4rem !important;
        transition: all 0.3s ease !important;
        letter-spacing: 0.4px !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0,212,170,0.2), rgba(0,153,204,0.16)) !important;
        color: #00d4aa !important;
        box-shadow: 0 0 18px rgba(0,212,170,0.22), inset 0 1px 0 rgba(255,255,255,0.06) !important;
        font-weight: 700 !important;
    }

    /* ── PROGRESS BAR ── */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #00d4aa, #0099cc, #66fcf1, #00d4aa) !important;
        background-size: 300% 100% !important;
        animation: shimmer 1.4s linear infinite !important;
        border-radius: 99px !important;
        box-shadow: 0 0 12px rgba(0,212,170,0.45) !important;
    }

    /* ── SPINNER ── */
    .stSpinner > div {
        border-top-color: #00d4aa !important;
        border-right-color: rgba(0,212,170,0.25) !important;
    }

    /* ── FLOATING BADGE ── */
    .tech-badge {
        display: inline-block;
        background: linear-gradient(135deg, rgba(0,212,170,0.11), rgba(0,153,204,0.11));
        border: 1px solid rgba(0,212,170,0.28);
        border-radius: 20px;
        padding: 0.3rem 0.9rem;
        font-size: 0.76rem;
        color: #66fcf1;
        margin: 0.2rem;
        animation: floatUpDown 4s ease-in-out infinite;
        transition: all 0.3s ease;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    .tech-badge:hover {
        background: linear-gradient(135deg, rgba(0,212,170,0.26), rgba(0,153,204,0.26));
        border-color: rgba(102,252,241,0.6);
        transform: translateY(-5px) scale(1.06) !important;
        box-shadow: 0 5px 14px rgba(0,212,170,0.3);
    }

    /* ── NATIVE STREAMLIT METRICS ── */
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(26,34,48,0.75), rgba(10,12,20,0.92)) !important;
        border: 1px solid rgba(0,212,170,0.18) !important;
        border-radius: 16px !important;
        padding: 1.1rem !important;
        transition: all 0.35s ease !important;
        animation: zoomIn 0.5s ease !important;
    }
    [data-testid="stMetric"]:hover {
        border-color: rgba(0,212,170,0.42) !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 24px rgba(0,212,170,0.16) !important;
    }
    [data-testid="stMetricValue"] {
        color: #00d4aa !important;
        font-weight: 700 !important;
        text-shadow: 0 0 8px rgba(0,212,170,0.35) !important;
    }
    [data-testid="stMetricDelta"] { color: #66fcf1 !important; }

    /* ── SELECTBOX / SLIDER ── */
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background: rgba(16,22,36,0.97) !important;
        border: 1px solid rgba(60,145,140,0.4) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
    }
    .stSlider > div > div > div > div {
        background: linear-gradient(90deg, #00d4aa, #0099cc) !important;
    }

    /* ── TYPING DOTS ── */
    .typing-dots {
        display: inline-flex;
        gap: 5px;
        align-items: center;
        padding: 4px 0;
    }
    .typing-dots span {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #00d4aa;
        animation: dotPulse 1.2s ease-in-out infinite;
    }
    .typing-dots span:nth-child(2) { animation-delay: 0.22s; }
    .typing-dots span:nth-child(3) { animation-delay: 0.44s; }

    /* ── SKELETON LOADER ── */
    .skeleton {
        background: linear-gradient(90deg, rgba(28,36,52,0.6) 25%, rgba(46,58,76,0.65) 50%, rgba(28,36,52,0.6) 75%);
        background-size: 200% 100%;
        animation: shimmer 1.6s ease-in-out infinite;
        border-radius: 8px;
        height: 1rem;
        margin: 0.5rem 0;
    }

    /* ── FOOTER ── */
    .footer-text {
        text-align: center;
        color: #66fcf1;
        font-size: 0.8rem;
        padding: 0.5rem;
        opacity: 0.55;
        animation: fadeIn 1.8s ease;
        letter-spacing: 0.6px;
    }

    /* ── SCROLLBAR ── */
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: rgba(5,7,14,0.95); }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00d4aa, #0099cc);
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover { background: #66fcf1; }

    /* ── DIVIDER ── */
    hr {
        border: none !important;
        border-top: 1px solid rgba(0,212,170,0.1) !important;
        margin: 0.8rem 0 !important;
    }

    /* ── QUALITY BADGE (for RAG confidence) ── */
    .quality-badge {
        display: inline-block;
        padding: 0.15rem 0.65rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.3px;
        margin-left: 0.4rem;
    }
    .quality-high {
        background: rgba(0,212,170,0.15);
        border: 1px solid rgba(0,212,170,0.45);
        color: #00d4aa;
    }
    .quality-medium {
        background: rgba(255,215,0,0.12);
        border: 1px solid rgba(255,215,0,0.4);
        color: #ffd700;
    }
    .quality-low {
        background: rgba(255,68,102,0.12);
        border: 1px solid rgba(255,68,102,0.4);
        color: #ff6680;
    }

    /* ── CACHE HIT INDICATOR ── */
    .cache-badge {
        display: inline-block;
        background: rgba(167,139,250,0.14);
        border: 1px solid rgba(167,139,250,0.42);
        border-radius: 20px;
        padding: 0.15rem 0.65rem;
        font-size: 0.72rem;
        font-weight: 600;
        color: #a78bfa;
        letter-spacing: 0.4px;
        animation: fadeIn 0.4s ease;
    }
</style>
"""
