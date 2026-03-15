"""
Sidebar UI Component — enhanced design with animated metrics and improved UX
"""
import streamlit as st
from datetime import datetime
from services.llm_service import create_vector_embedding_from_files


def render_sidebar():
    """Render the sidebar with system status and controls."""
    with st.sidebar:

        # ── Branding ──────────────────────────────────────────────────────
        st.markdown(
            '<div style="text-align:center; padding:0.6rem 0 1.1rem;">'
            '<div style="font-size:2.2rem; animation: floatUpDown 4s ease-in-out infinite; '
            'filter: drop-shadow(0 0 10px rgba(0,212,170,0.6));">🧠</div>'
            '<p style="color:#00d4aa; font-weight:800; font-size:1.1rem; margin:0.3rem 0 0; '
            'letter-spacing:2px; text-transform:uppercase;">Intelligence Hub</p>'
            '<p style="color:rgba(136,211,206,0.5); font-size:0.72rem; margin:0; '
            'letter-spacing:3px; text-transform:uppercase;">System Dashboard</p>'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<hr style="border:none; border-top:1px solid rgba(0,212,170,0.15); margin:0 0 1rem;">',
            unsafe_allow_html=True
        )

        # ── System Status ─────────────────────────────────────────────────
        st.markdown(
            '<p style="color:rgba(136,211,206,0.6); font-size:0.72rem; '
            'text-transform:uppercase; letter-spacing:1.5px; margin-bottom:0.5rem;">📡 System Status</p>',
            unsafe_allow_html=True
        )

        if "vectors" in st.session_state:
            n_chunks = len(st.session_state.final_documents)
            cache_size = len(st.session_state.get("query_cache", {}))
            st.markdown(
                '<div class="success-box">'
                '<span class="status-indicator status-online"></span>'
                '<strong style="color:#7effd4;">VECTOR DB: ONLINE</strong><br>'
                f'<small style="color:rgba(136,211,206,0.7);">Source: {st.session_state.document_source}</small>'
                '</div>',
                unsafe_allow_html=True
            )
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(
                    f'<div class="metric-card" style="padding:0.85rem; text-align:center;">'
                    f'<div style="font-size:0.7rem; color:rgba(136,211,206,0.6); '
                    f'text-transform:uppercase; letter-spacing:1px;">Chunks</div>'
                    f'<div style="font-size:1.5rem; font-weight:800; color:#00d4aa; '
                    f'text-shadow:0 0 10px rgba(0,212,170,0.4);">{n_chunks}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
            with c2:
                st.markdown(
                    f'<div class="metric-card" style="padding:0.85rem; text-align:center;">'
                    f'<div style="font-size:0.7rem; color:rgba(136,211,206,0.6); '
                    f'text-transform:uppercase; letter-spacing:1px;">Cached</div>'
                    f'<div style="font-size:1.5rem; font-weight:800; color:#66fcf1; '
                    f'text-shadow:0 0 10px rgba(102,252,241,0.4);">{cache_size}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
        else:
            st.markdown(
                '<div class="warning-box">'
                '<span class="status-indicator status-offline"></span>'
                '<strong style="color:#ffd700;">VECTOR DB: OFFLINE</strong><br>'
                '<small style="color:rgba(255,215,0,0.6);">Upload documents to activate</small>'
                '</div>',
                unsafe_allow_html=True
            )

        st.markdown(
            '<hr style="border:none; border-top:1px solid rgba(0,212,170,0.08); margin:0.9rem 0;">',
            unsafe_allow_html=True
        )

        # ── Document Upload ───────────────────────────────────────────────
        st.markdown(
            '<p style="color:rgba(136,211,206,0.6); font-size:0.72rem; '
            'text-transform:uppercase; letter-spacing:1.5px; margin-bottom:0.5rem;">📤 Upload Documents</p>',
            unsafe_allow_html=True
        )

        uploaded_files = st.file_uploader(
            "files",
            type=["pdf", "txt", "doc", "docx"],
            accept_multiple_files=True,
            label_visibility="collapsed",
        )

        if uploaded_files:
            st.markdown(
                f'<div style="color:#66fcf1; font-size:0.83rem; margin:0.3rem 0 0.6rem; '
                f'padding:0.4rem 0.8rem; background:rgba(102,252,241,0.07); '
                f'border-radius:8px; border:1px solid rgba(102,252,241,0.2);">'
                f'📎 {len(uploaded_files)} file(s) ready</div>',
                unsafe_allow_html=True
            )
            if st.button("🚀 PROCESS FILES", use_container_width=True, type="primary"):
                if create_vector_embedding_from_files(uploaded_files):
                    st.success("✅ Files processed!")
                    st.rerun()

        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("📂 Use Existing", use_container_width=True):
                if create_vector_embedding_from_files():
                    st.success("✅ Ready!")
                    st.rerun()
        with col_b:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.chat_history = []
                st.session_state.query_cache = {}
                st.success("Cleared!")
                st.rerun()

        st.markdown(
            '<hr style="border:none; border-top:1px solid rgba(0,212,170,0.08); margin:0.9rem 0;">',
            unsafe_allow_html=True
        )

        # ── Recent Queries ────────────────────────────────────────────────
        st.markdown(
            '<p style="color:rgba(136,211,206,0.6); font-size:0.72rem; '
            'text-transform:uppercase; letter-spacing:1.5px; margin-bottom:0.5rem;">💬 Recent Queries</p>',
            unsafe_allow_html=True
        )

        history = st.session_state.get("chat_history", [])
        if history:
            for chat in reversed(history[-4:]):
                label = chat["question"][:42] + "…" if len(chat["question"]) > 42 else chat["question"]
                rt = chat.get("response_time", 0)
                cached = chat.get("cache_hit", False)
                with st.expander(f"Q: {label}", expanded=False):
                    voice_tag = "🎙️ " if chat.get("voice_query") else ""
                    cached_tag = (
                        '<span class="cache-badge" style="float:right;">⚡ cached</span>'
                        if cached else ""
                    )
                    st.markdown(
                        f'<div class="chat-bubble chat-question">'
                        f'<strong>Q:</strong> {voice_tag}{chat["question"]}'
                        f'{cached_tag}</div>',
                        unsafe_allow_html=True
                    )
                    preview = chat["answer"][:180] + "…" if len(chat["answer"]) > 180 else chat["answer"]
                    st.markdown(
                        f'<div class="chat-bubble chat-answer">'
                        f'<strong>A:</strong> {preview}'
                        f'</div>',
                        unsafe_allow_html=True
                    )
                    st.markdown(
                        f'<small style="color:rgba(69,162,158,0.7);">⏱️ {rt:.2f}s</small>',
                        unsafe_allow_html=True
                    )
        else:
            st.markdown(
                '<p style="color:rgba(93,122,138,0.7); font-size:0.83rem; '
                'text-align:center; font-style:italic; padding:0.5rem 0;">No queries yet.</p>',
                unsafe_allow_html=True
            )

        st.markdown(
            '<hr style="border:none; border-top:1px solid rgba(0,212,170,0.08); margin:0.9rem 0;">',
            unsafe_allow_html=True
        )

        # ── Tech Stack ────────────────────────────────────────────────────
        st.markdown(
            '<p style="color:rgba(136,211,206,0.6); font-size:0.72rem; '
            'text-transform:uppercase; letter-spacing:1.5px; margin-bottom:0.6rem;">⚡ Powered by</p>',
            unsafe_allow_html=True
        )
        badges = ["Streamlit", "LangChain", "Groq 70B", "FAISS", "OpenAI", "ElevenLabs"]
        badge_html = "".join(
            f'<span class="tech-badge" style="animation-delay:{i*0.35}s">{b}</span>'
            for i, b in enumerate(badges)
        )
        st.markdown(f'<div style="line-height:2.4;">{badge_html}</div>', unsafe_allow_html=True)

        st.markdown(
            f'<p style="color:rgba(69,162,158,0.55); font-size:0.72rem; '
            f'text-align:center; margin-top:1rem; letter-spacing:0.5px;">'
            f'Session started {datetime.now().strftime("%H:%M")}</p>',
            unsafe_allow_html=True
        )
