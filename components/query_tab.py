"""
Query Tab UI Component — enhanced with RAG pipeline insights and improved animations
"""
import streamlit as st
from datetime import datetime
from services.llm_service import process_query
from services.voice_service import text_to_speech
from config.settings import ELEVENLABS_VOICES


def render_query_tab():
    """Render the main document query interface."""

    st.markdown('<div style="animation: fadeInUp 0.5s ease;">', unsafe_allow_html=True)

    col_main, col_info = st.columns([2, 1])

    with col_main:
        st.markdown(
            '<h3 style="color:#00d4aa; letter-spacing:1.5px; margin-bottom:0.6rem; '
            'font-size:1.1rem; text-transform:uppercase;">'
            '💬 Document Query Interface</h3>',
            unsafe_allow_html=True
        )

        # ── No documents loaded ───────────────────────────────────────────
        if "vectors" not in st.session_state:
            st.markdown(
                '<div class="upload-section">'
                '<div style="font-size:3.5rem; margin-bottom:0.8rem; '
                'animation: floatUpDown 3s ease-in-out infinite; '
                'filter: drop-shadow(0 0 16px rgba(0,212,170,0.5));">📁</div>'
                '<h3 style="color:#00d4aa; margin:0 0 0.4rem; font-size:1.3rem;">Upload Documents to Begin</h3>'
                '<p style="color:rgba(136,211,206,0.7); margin:0 0 0.6rem;">Supports PDF · TXT · DOCX</p>'
                '<p style="color:rgba(93,122,138,0.8); font-size:0.82rem; margin:0;">'
                'Or click <strong style="color:#00d4aa;">"Use Existing"</strong> '
                'in the sidebar to load sample research papers</p>'
                '</div>',
                unsafe_allow_html=True
            )

        else:
            # ── Query input ───────────────────────────────────────────────
            st.markdown(
                '<p style="color:rgba(136,211,206,0.7); font-size:0.85rem; margin-bottom:0.3rem;">'
                '📝 Ask anything about your documents</p>',
                unsafe_allow_html=True
            )
            user_prompt = st.text_area(
                "question",
                placeholder="e.g., What are the main findings? Summarise the key concepts…",
                height=130,
                label_visibility="collapsed",
            )

            btn_col1, btn_col2, _ = st.columns([2, 1, 1])
            with btn_col1:
                ask_button = st.button(
                    "🔍 ANALYSE DOCUMENTS", type="primary", use_container_width=True
                )
            with btn_col2:
                speak_button = st.button("🔊 SPEAK", use_container_width=True)

            # ── Run query ─────────────────────────────────────────────────
            if ask_button and user_prompt.strip():
                response, response_time = process_query(user_prompt)

                if response:
                    # Persist to history
                    st.session_state.chat_history.append({
                        "question": user_prompt,
                        "answer": response["answer"],
                        "timestamp": datetime.now(),
                        "response_time": response_time,
                        "cache_hit": response.get("cache_hit", False),
                    })

                    # ── Cache hit banner ──────────────────────────────────
                    if response.get("cache_hit"):
                        st.markdown(
                            '<div style="display:flex; align-items:center; gap:0.5rem; '
                            'margin-bottom:0.5rem;">'
                            '<span class="cache-badge">⚡ Cached response — instant!</span>'
                            '</div>',
                            unsafe_allow_html=True
                        )

                    # ── Section header ────────────────────────────────────
                    st.markdown(
                        '<h4 style="color:#66fcf1; letter-spacing:1px; margin-top:1.2rem; '
                        'font-size:0.95rem; text-transform:uppercase;">📋 Analysis Results</h4>',
                        unsafe_allow_html=True
                    )

                    # ── Response box ──────────────────────────────────────
                    st.markdown(
                        f'<div class="response-box">{response["answer"]}</div>',
                        unsafe_allow_html=True
                    )

                    # ── Metrics row ───────────────────────────────────────
                    m1, m2, m3, m4 = st.columns(4)
                    with m1:
                        st.markdown(
                            f'<div class="metric-card">⏱️ Response Time'
                            f'<h3>{response_time:.2f}s</h3></div>',
                            unsafe_allow_html=True
                        )
                    with m2:
                        st.markdown(
                            f'<div class="metric-card">📚 Sources Used'
                            f'<h3>{len(response["context"])}</h3></div>',
                            unsafe_allow_html=True
                        )
                    with m3:
                        raw = response.get("chunks_retrieved", len(response["context"]))
                        dedup = response.get("chunks_after_dedup", raw)
                        st.markdown(
                            f'<div class="metric-card">🔄 Dedup Rate'
                            f'<h3>{raw - dedup} removed</h3></div>',
                            unsafe_allow_html=True
                        )
                    with m4:
                        variants = len(response.get("query_variants", [1]))
                        st.markdown(
                            f'<div class="metric-card">🔀 Query Variants'
                            f'<h3>{variants}</h3></div>',
                            unsafe_allow_html=True
                        )

                    st.session_state.last_spoken_text = response["answer"]

                    # ── Query variants expander ───────────────────────────
                    variants_list = response.get("query_variants", [])
                    if len(variants_list) > 1:
                        with st.expander("🔀 Query Variants Used for Retrieval", expanded=False):
                            for i, v in enumerate(variants_list, 1):
                                emoji = "🔵" if i == 1 else "🟣"
                                label = "Original" if i == 1 else f"Variant {i}"
                                st.markdown(
                                    f'<div style="padding:0.5rem 0.8rem; margin:0.3rem 0; '
                                    f'background:rgba(0,212,170,0.05); border-radius:8px; '
                                    f'border-left:2px solid rgba(0,212,170,0.4); '
                                    f'color:#c8cad2; font-size:0.88rem;">'
                                    f'{emoji} <strong style="color:#00d4aa;">{label}:</strong> {v}'
                                    f'</div>',
                                    unsafe_allow_html=True
                                )

                    # ── Source chunks expander ────────────────────────────
                    with st.expander(
                        f"📚 View Source Chunks ({len(response['context'])} retrieved)",
                        expanded=False,
                    ):
                        for i, doc in enumerate(response["context"]):
                            source = doc.metadata.get("source", "Unknown")
                            source = source.split("/")[-1].split("\\")[-1]
                            page = doc.metadata.get("page", "")
                            label = f"**Chunk {i+1}**" + (f" · page {page}" if page else "")
                            st.markdown(label + f"  —  `{source}`")
                            st.markdown(
                                f'<div class="source-box">{doc.page_content}</div>',
                                unsafe_allow_html=True
                            )

            elif ask_button:
                st.warning("⚠️ Please enter a question before analysing.")

            # ── Speak answer ──────────────────────────────────────────────
            if speak_button and "last_spoken_text" in st.session_state:
                audio_response = text_to_speech(
                    st.session_state.last_spoken_text,
                    provider=st.session_state.tts_provider,
                    voice_id=ELEVENLABS_VOICES[st.session_state.selected_voice],
                )
                if audio_response:
                    st.markdown(audio_response, unsafe_allow_html=True)

    # ── Right info panel ──────────────────────────────────────────────────────
    with col_info:
        st.markdown(
            '<div class="glass-card" style="margin-top:2.8rem;">'
            '<h4 style="color:#00d4aa; margin:0 0 0.8rem; font-size:0.95rem;">💡 Tips</h4>'
            '<ul style="color:rgba(136,211,206,0.8); font-size:0.85rem; padding-left:1.2rem; line-height:2.1;">'
            '<li>Ask specific questions for best results</li>'
            '<li>Request summaries, comparisons, or findings</li>'
            '<li>Ask for definitions in the document</li>'
            '<li>Try "What does the document say about X?"</li>'
            '<li>Use voice mode for hands-free Q&amp;A</li>'
            '</ul>'
            '</div>',
            unsafe_allow_html=True
        )

        # ── RAG pipeline info card ────────────────────────────────────────
        st.markdown(
            '<div class="glass-card">'
            '<h4 style="color:#66fcf1; margin:0 0 0.8rem; font-size:0.92rem;">⚙️ RAG Pipeline</h4>'
            '<div style="color:rgba(136,211,206,0.75); font-size:0.82rem; line-height:1.9;">'
            '<div style="margin-bottom:0.4rem;">🔀 <strong style="color:#00d4aa;">Multi-query</strong> expansion</div>'
            '<div style="margin-bottom:0.4rem;">🔍 <strong style="color:#00d4aa;">MMR</strong> retrieval (diversity)</div>'
            '<div style="margin-bottom:0.4rem;">🧹 <strong style="color:#00d4aa;">Dedup</strong> chunk filtering</div>'
            '<div style="margin-bottom:0.4rem;">⚡ <strong style="color:#00d4aa;">Cache</strong> for repeat queries</div>'
            '<div>🤖 <strong style="color:#00d4aa;">Llama 3.3 70B</strong> generation</div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

        # ── Last query card ───────────────────────────────────────────────
        history = st.session_state.get("chat_history", [])
        if history:
            last = history[-1]
            cached_tag = (
                '<span class="cache-badge" style="float:right; margin-top:-2px;">⚡ cached</span>'
                if last.get("cache_hit") else ""
            )
            st.markdown(
                f'<div class="glass-card">'
                f'<h4 style="color:#a78bfa; margin:0 0 0.6rem; font-size:0.92rem;">'
                f'🕐 Last Query {cached_tag}</h4>'
                f'<p style="color:rgba(136,211,206,0.8); font-size:0.83rem; margin:0 0 0.3rem;">'
                f'{last["question"][:85]}{"…" if len(last["question"]) > 85 else ""}</p>'
                f'<small style="color:rgba(69,162,158,0.7);">⏱️ {last["response_time"]:.2f}s</small>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown('</div>', unsafe_allow_html=True)
