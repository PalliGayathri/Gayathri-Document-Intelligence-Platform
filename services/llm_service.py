"""
LLM and Document Processing Service
Enhanced RAG pipeline with query preprocessing, caching, deduplication,
multi-perspective retrieval, and contextual compression.
"""
import re
import time
import hashlib
import streamlit as st
from langchain_groq import ChatGroq
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_community.vectorstores import FAISS

from config.settings import (
    GROQ_API_KEY, LLM_MODEL, LLM_TEMPERATURE, LLM_MAX_TOKENS,
    CHUNK_SIZE, CHUNK_OVERLAP, BATCH_SIZE, SEPARATORS,
    RETRIEVAL_K, RETRIEVAL_SEARCH_TYPE
)
from config.prompts import DOCUMENT_ANALYSIS_PROMPT
from utils.document_loader import load_uploaded_documents, load_documents_from_directory


# ── LLM INITIALIZATION ──────────────────────────────────────────────────────

@st.cache_resource
def get_llm():
    """Initialize and cache the primary LLM."""
    try:
        return ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model=LLM_MODEL,
            temperature=LLM_TEMPERATURE,
            max_tokens=LLM_MAX_TOKENS,
        )
    except Exception as e:
        st.error(f"Error initializing LLM: {str(e)}")
        return None


@st.cache_resource
def get_fast_llm():
    """Lightweight LLM for query expansion (lower cost/latency)."""
    try:
        return ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model="llama-3.1-8b-instant",
            temperature=0.3,
            max_tokens=256,
        )
    except Exception:
        return get_llm()


# ── QUERY UTILITIES ──────────────────────────────────────────────────────────

def _query_hash(query: str) -> str:
    """Stable hash for caching repeated queries."""
    return hashlib.md5(query.strip().lower().encode()).hexdigest()


def preprocess_query(query: str) -> str:
    """
    Clean and normalise the user query for better retrieval.
    - Strips extra whitespace / newlines
    - Removes leading filler phrases (e.g. "can you tell me about …")
    - Trims to 500 chars to avoid prompt overflow
    """
    query = query.strip()
    query = re.sub(r'\s+', ' ', query)

    # Strip common filler openers
    filler = re.compile(
        r'^(can you (please |tell me |explain |describe |help me understand )?'
        r'|please |i want to know |i would like to know |what (is|are|does|do) )',
        re.IGNORECASE
    )
    cleaned = filler.sub('', query).strip()

    # Capitalise first letter for coherence
    if cleaned:
        cleaned = cleaned[0].upper() + cleaned[1:]

    return cleaned[:500] if cleaned else query[:500]


def _expand_query(query: str, llm) -> list[str]:
    """
    Generate 2 alternative phrasings of the query to improve recall.
    Falls back gracefully if the LLM call fails.
    """
    try:
        prompt = (
            "Generate 2 alternative phrasings of the following question to help "
            "retrieve relevant information from a document database. "
            "Return ONLY the 2 questions, one per line, no numbering, no extra text.\n\n"
            f"Original question: {query}"
        )
        response = llm.invoke(prompt)
        lines = [l.strip() for l in response.content.strip().split('\n') if l.strip()]
        return [query] + lines[:2]
    except Exception:
        return [query]


def _deduplicate_chunks(docs: list, similarity_threshold: float = 0.85) -> list:
    """
    Remove near-duplicate document chunks by comparing text overlap.
    Keeps the first occurrence of similar chunks.
    """
    if not docs:
        return docs

    unique = []
    seen_texts = []

    for doc in docs:
        text = doc.page_content.strip()
        is_duplicate = False
        for seen in seen_texts:
            # Simple Jaccard similarity on word sets
            words_a = set(text.lower().split())
            words_b = set(seen.lower().split())
            if not words_a or not words_b:
                continue
            overlap = len(words_a & words_b) / len(words_a | words_b)
            if overlap >= similarity_threshold:
                is_duplicate = True
                break
        if not is_duplicate:
            unique.append(doc)
            seen_texts.append(text)

    return unique


def _score_chunks(docs: list, query: str) -> list:
    """
    Heuristic relevance scoring: boost chunks whose text contains
    exact query terms, demoting very short chunks.
    Returns docs sorted by score descending (best first).
    """
    query_words = set(query.lower().split())

    def score(doc):
        text = doc.page_content.lower()
        term_hits = sum(1 for w in query_words if w in text)
        length_bonus = min(len(doc.page_content) / 400, 1.5)
        return term_hits * length_bonus

    return sorted(docs, key=score, reverse=True)


# ── DOCUMENT EMBEDDING ───────────────────────────────────────────────────────

def create_vector_embedding_from_files(uploaded_files=None):
    """
    Full ingestion pipeline:
      1. Load documents (uploaded or from disk)
      2. Split into overlapping chunks
      3. Embed with OpenAI ada-002 in batches
      4. Store in FAISS vector index
    """
    try:
        progress_bar = st.progress(0)
        status_text = st.empty()
        time_elapsed = st.empty()
        start_time = time.time()

        # ── Step 1: Load ──────────────────────────────────────────────────
        status_text.markdown("**📄 Loading documents…**")
        progress_bar.progress(8)

        if uploaded_files:
            docs = load_uploaded_documents(uploaded_files)
            source_type = "uploaded files"
        else:
            docs = load_documents_from_directory()
            source_type = "research_papers directory"

        if not docs:
            st.error("❌ No documents found or could be loaded.")
            return False

        st.info(f"📑 Loaded **{len(docs)}** document(s) from *{source_type}*")
        progress_bar.progress(22)

        # ── Step 2: Embeddings ────────────────────────────────────────────
        status_text.markdown("**🔢 Initialising OpenAI embeddings…**")
        embeddings = OpenAIEmbeddings(chunk_size=1000, max_retries=3)
        progress_bar.progress(38)

        # ── Step 3: Smart chunking ────────────────────────────────────────
        status_text.markdown("**✂️ Splitting documents into semantic chunks…**")
        progress_bar.progress(52)

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            separators=SEPARATORS,
            length_function=len,
            add_start_index=True,   # preserve position metadata
        )
        final_documents = text_splitter.split_documents(docs)

        if not final_documents:
            st.error("❌ No text could be extracted from the documents.")
            return False

        st.info(f"📑 Created **{len(final_documents)}** text chunks")

        # ── Step 4: Build FAISS vector store in batches ───────────────────
        status_text.markdown("**🔍 Building vector database…**")
        vectors = None
        total_batches = (len(final_documents) + BATCH_SIZE - 1) // BATCH_SIZE

        for batch_idx, i in enumerate(range(0, len(final_documents), BATCH_SIZE)):
            batch = final_documents[i: i + BATCH_SIZE]
            if vectors is None:
                vectors = FAISS.from_documents(batch, embeddings)
            else:
                batch_vectors = FAISS.from_documents(batch, embeddings)
                vectors.merge_from(batch_vectors)

            pct = 55 + int(40 * (batch_idx + 1) / total_batches)
            progress_bar.progress(min(95, pct))
            elapsed = time.time() - start_time
            time_elapsed.markdown(
                f"⏱️ **{elapsed:.1f}s** elapsed  |  Batch **{batch_idx+1}/{total_batches}**"
            )

        # ── Persist to session state ──────────────────────────────────────
        st.session_state.vectors = vectors
        st.session_state.final_documents = final_documents
        st.session_state.document_source = source_type
        st.session_state.embeddings = embeddings
        st.session_state.query_cache = {}   # clear cache on new ingestion

        progress_bar.progress(100)
        status_text.markdown("**✅ Vector database ready!**")
        time_elapsed.empty()

        total_time = time.time() - start_time

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Documents Processed", len(docs))
        with col2:
            st.metric("Text Chunks Created", len(final_documents))
        with col3:
            st.metric("Processing Time", f"{total_time:.1f}s")

        return True

    except Exception as e:
        st.error(f"❌ Error creating vector embeddings: {str(e)}")
        return False


# ── QUERY PROCESSING ─────────────────────────────────────────────────────────

def process_query(user_prompt: str):
    """
    Enhanced RAG query pipeline:
      1. Preprocess & normalise query
      2. Check session cache (avoid redundant LLM calls)
      3. Expand query into multiple phrasings
      4. MMR retrieval across all phrasings
      5. Deduplicate & relevance-sort chunks
      6. Build context string with source attribution
      7. Generate answer via LCEL chain
      8. Cache result

    Returns: (result_dict | None, elapsed_seconds)
    """
    try:
        llm = get_llm()
        if llm is None:
            return None, 0

        # ── 1. Preprocess ─────────────────────────────────────────────────
        clean_query = preprocess_query(user_prompt)

        # ── 2. Cache check ────────────────────────────────────────────────
        cache = st.session_state.get("query_cache", {})
        q_hash = _query_hash(clean_query)
        if q_hash in cache:
            cached = cache[q_hash]
            return {**cached, "cache_hit": True}, cached["elapsed"]

        with st.spinner("🔍 Analysing documents…"):
            # ── 3. Query expansion ────────────────────────────────────────
            fast_llm = get_fast_llm()
            query_variants = _expand_query(clean_query, fast_llm)

            # ── 4. Multi-phrasing MMR retrieval ───────────────────────────
            retriever = st.session_state.vectors.as_retriever(
                search_type=RETRIEVAL_SEARCH_TYPE,
                search_kwargs={
                    "k": RETRIEVAL_K,
                    "fetch_k": RETRIEVAL_K * 4,   # larger candidate pool
                    "lambda_mult": 0.65,           # slight diversity boost
                }
            )

            # Collect docs across all query variants
            all_docs = []
            for variant in query_variants:
                try:
                    variant_docs = retriever.invoke(variant)
                    all_docs.extend(variant_docs)
                except Exception:
                    pass

            if not all_docs:
                st.warning("⚠️ No relevant chunks found. Try rephrasing your question.")
                return None, 0

            # ── 5. Deduplicate & sort by relevance ────────────────────────
            unique_docs = _deduplicate_chunks(all_docs)
            ranked_docs = _score_chunks(unique_docs, clean_query)
            # Keep top-K after deduplication
            top_docs = ranked_docs[:RETRIEVAL_K]

            # ── 6. Build context with attribution ─────────────────────────
            context_parts = []
            for i, doc in enumerate(top_docs, 1):
                source = doc.metadata.get("source", "Unknown")
                # Shorten path to just filename
                source = source.split("/")[-1].split("\\")[-1]
                page = doc.metadata.get("page", "")
                page_info = f" · p.{page}" if page else ""
                context_parts.append(
                    f"[Source {i}{page_info} — {source}]\n{doc.page_content}"
                )
            context = "\n\n---\n\n".join(context_parts)

            # ── 7. Generate answer ────────────────────────────────────────
            chain = (
                {"context": lambda _: context, "input": RunnablePassthrough()}
                | DOCUMENT_ANALYSIS_PROMPT
                | llm
                | StrOutputParser()
            )

            t0 = time.time()
            answer = chain.invoke(clean_query)
            elapsed = time.time() - t0

        # ── 8. Cache & return ─────────────────────────────────────────────
        result = {
            "answer": answer,
            "context": top_docs,
            "query_variants": query_variants,
            "chunks_retrieved": len(all_docs),
            "chunks_after_dedup": len(unique_docs),
            "elapsed": elapsed,
            "cache_hit": False,
        }

        if "query_cache" not in st.session_state:
            st.session_state.query_cache = {}
        # Limit cache to last 20 queries
        if len(st.session_state.query_cache) >= 20:
            oldest_key = next(iter(st.session_state.query_cache))
            del st.session_state.query_cache[oldest_key]
        st.session_state.query_cache[q_hash] = result

        return result, elapsed

    except Exception as e:
        st.error(f"❌ Error processing query: {str(e)}")
        return None, 0
