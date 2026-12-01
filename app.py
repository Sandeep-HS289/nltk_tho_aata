"""Responsive Streamlit NLP Dashboard matching reference.jpg."""

from __future__ import annotations

import html
from typing import Any

import plotly.graph_objects as go
import streamlit as st

import metrics

SAMPLE_TEXT = (
    "Python is interesting. Python is powerful.\n"
    "I love Python! Have you tried building interactive dashboards?\n\n"
    "In 2026, data teams opened their browser tabs forty-five minutes later "
    "to review 120 reports and 35 experiments."
)

DARK_BG = "#0b0d17"
CARD_BG = "#141728"
BORDER_COLOR = "rgba(139, 92, 246, 0.22)"
PURPLE = "#7c3aed"
CYAN = "#06b6d4"
PINK = "#ec4899"
AMBER = "#f59e0b"
TEXT_PRIMARY = "#f8fafc"
TEXT_MUTED = "#94a3b8"


def inject_custom_css() -> None:
    """Apply dark-theme styling and responsive layout rules."""
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: radial-gradient(circle at top left, #181330 0%, {DARK_BG} 48%);
            color: {TEXT_PRIMARY};
        }}
        .block-container {{
            max-width: 1280px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }}
        .header-wrap {{
            display: flex;
            align-items: center;
            gap: 0.9rem;
            margin-bottom: 1.25rem;
        }}
        .logo-badge {{
            width: 46px;
            height: 46px;
            border-radius: 50%;
            background: linear-gradient(135deg, #f59e0b, #f97316);
            color: #ffffff;
            font-weight: 800;
            font-size: 1.15rem;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 4px 18px rgba(245, 158, 11, 0.35);
        }}
        .header-title {{
            font-size: clamp(1.35rem, 2.5vw, 1.85rem);
            font-weight: 700;
            color: #38bdf8;
            margin: 0;
            line-height: 1.2;
        }}
        .header-subtitle {{
            font-size: 0.9rem;
            color: {TEXT_MUTED};
            margin: 0.15rem 0 0 0;
        }}
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 1rem 0;
        }}
        .kpi-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 14px;
            padding: 1rem 1.1rem;
            text-align: center;
        }}
        .kpi-label {{
            font-size: 0.72rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: {TEXT_MUTED};
            margin-bottom: 0.35rem;
        }}
        .kpi-value {{
            font-size: clamp(1.35rem, 2.2vw, 1.85rem);
            font-weight: 700;
            color: {TEXT_PRIMARY};
        }}
        .split-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 14px;
            padding: 1rem 1.25rem;
            margin: 0.85rem 0;
        }}
        .split-labels {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 0.55rem;
            gap: 0.5rem;
            flex-wrap: wrap;
        }}
        .split-track {{
            width: 100%;
            height: 10px;
            border-radius: 999px;
            background: #0f3d4c;
            overflow: hidden;
        }}
        .split-fill {{
            height: 100%;
            border-radius: 999px;
            background: linear-gradient(90deg, #38bdf8, {CYAN});
        }}
        .stats-strip {{
            display: grid;
            grid-template-columns: repeat(6, minmax(0, 1fr));
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 14px;
            margin: 0.85rem 0 1.15rem 0;
            overflow: hidden;
        }}
        .stat-cell {{
            padding: 1rem 0.75rem;
            text-align: center;
            border-right: 1px solid rgba(148, 163, 184, 0.1);
        }}
        .stat-cell:last-child {{
            border-right: none;
        }}
        .stat-pending {{
            font-size: 0.85rem;
            color: #64748b;
            font-style: italic;
        }}
        .chart-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 16px;
            padding: 1rem 1.1rem 0.65rem 1.1rem;
            height: 100%;
        }}
        .chart-title {{
            font-size: 1.05rem;
            font-weight: 700;
            color: {TEXT_PRIMARY};
            margin: 0;
        }}
        .chart-subtitle {{
            font-size: 0.8rem;
            color: {TEXT_MUTED};
            margin: 0.15rem 0 0.75rem 0;
        }}
        .stub-box {{
            border: 1px dashed rgba(148, 163, 184, 0.3);
            border-radius: 12px;
            padding: 2.25rem 1rem;
            text-align: center;
            color: {TEXT_MUTED};
            font-size: 0.88rem;
            margin-bottom: 0.75rem;
        }}
        .stub-box code {{
            color: #38bdf8;
        }}
        @media (max-width: 960px) {{
            .kpi-grid {{
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }}
            .stats-strip {{
                grid-template-columns: repeat(3, minmax(0, 1fr));
            }}
            .stat-cell {{
                border-bottom: 1px solid rgba(148, 163, 184, 0.1);
            }}
        }}
        @media (max-width: 560px) {{
            .kpi-grid {{
                grid-template-columns: 1fr;
            }}
            .stats-strip {{
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def format_stat(value: Any, suffix: str = "") -> str:
    """Format implemented values or render a clean pending badge when None."""
    if value is None:
        return '<span class="stat-pending">Pending (pass)</span>'
    if isinstance(value, float):
        text = f"{value:.1f}".rstrip("0").rstrip(".")
    else:
        text = f"{value:,}" if isinstance(value, int) else html.escape(str(value))
    return f"{text}{html.escape(suffix)}"


def render_stub_placeholder(func_name: str, expected: str) -> None:
    """Render an informative placeholder inside a chart card for unimplemented stubs."""
    st.markdown(
        f"""
        <div class="stub-box">
            Implement <code>{html.escape(func_name)}</code> in <code>metrics.py</code><br/>
            <span>Expected return: {html.escape(expected)}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def apply_plotly_theme(fig: go.Figure, height: int = 300) -> go.Figure:
    """Apply consistent transparent dark-theme layout to Plotly charts."""
    fig.update_layout(
        height=height,
        margin=dict(l=12, r=12, t=12, b=16),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXT_MUTED, size=12),
    )
    return fig


def build_top_words_chart(data: list[tuple[str, int]] | dict[str, int]) -> go.Figure:
    """Create horizontal bar chart for most frequent words."""
    items = list(data.items()) if isinstance(data, dict) else list(data)
    items = sorted(items, key=lambda pair: pair[1])
    words = [str(w) for w, _ in items]
    counts = [c for _, c in items]

    fig = go.Figure(
        go.Bar(
            x=counts,
            y=words,
            orientation="h",
            marker=dict(color=PURPLE, cornerradius=6),
        )
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(148,163,184,0.12)", zeroline=False)
    fig.update_yaxes(showgrid=False, tickfont=dict(color=TEXT_PRIMARY))
    return apply_plotly_theme(fig, height=310)


def build_word_length_chart(dist: dict[int, int]) -> go.Figure:
    """Create vertical bar chart for word length distribution."""
    lengths = sorted(dist.keys())
    counts = [dist[length] for length in lengths]

    fig = go.Figure(
        go.Bar(
            x=[str(length) for length in lengths],
            y=counts,
            marker=dict(color=CYAN, cornerradius=6),
        )
    )
    fig.update_xaxes(title_text="Letters per word", showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.12)", zeroline=False)
    return apply_plotly_theme(fig, height=310)


def build_composition_chart(comp: dict[str, int]) -> go.Figure:
    """Create donut chart for text character composition."""
    labels = ["Letters", "Spaces", "Punctuation", "Numbers"]
    values = [comp.get(label, 0) for label in labels]
    colors = [PURPLE, CYAN, PINK, AMBER]

    fig = go.Figure(
        go.Pie(
            labels=labels,
            values=values,
            hole=0.62,
            marker=dict(colors=colors),
            textinfo="none",
            hovertemplate="%{label}: %{value} (%{percent})<extra></extra>",
        )
    )
    fig.update_layout(
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.18,
            xanchor="center",
            x=0.5,
            font=dict(color=TEXT_MUTED, size=11),
        )
    )
    return apply_plotly_theme(fig, height=310)


def build_gauge_chart(
    value: float, title: str, max_val: float, suffix: str, bar_color: str
) -> go.Figure:
    """Create a radial gauge indicator."""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": suffix, "font": {"color": TEXT_PRIMARY, "size": 30}},
            title={"text": title, "font": {"color": TEXT_MUTED, "size": 14}},
            gauge={
                "axis": {"range": [0, max_val], "tickcolor": TEXT_MUTED},
                "bar": {"color": bar_color},
                "bgcolor": "rgba(148, 163, 184, 0.12)",
                "borderwidth": 0,
            },
        )
    )
    return apply_plotly_theme(fig, height=240)


def main() -> None:
    """Render the Streamlit NLP Dashboard."""
    st.set_page_config(
        page_title="Analyze Your Text",
        page_icon="📊",
        layout="wide",
    )
    metrics.ensure_nltk_resources()
    inject_custom_css()

    st.markdown(
        """
        <div class="header-wrap">
            <div class="logo-badge">A<sub>T</sub></div>
            <div>
                <h1 class="header-title">Analyze Your Text</h1>
                <p class="header-subtitle">Deep text intelligence, instantly.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "input_text" not in st.session_state:
        st.session_state.input_text = SAMPLE_TEXT

    with st.expander("Input Text & Controls", expanded=True):
        ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([1, 1, 2])
        if ctrl_col1.button("Load Sample", use_container_width=True):
            st.session_state.input_text = SAMPLE_TEXT
        if ctrl_col2.button("Clear Text", use_container_width=True):
            st.session_state.input_text = ""
        uploaded = ctrl_col3.file_uploader(
            "Or upload a .txt file", type=["txt"], label_visibility="collapsed"
        )
        if uploaded is not None:
            st.session_state.input_text = uploaded.read().decode("utf-8", errors="replace")

        text = st.text_area(
            "Enter or paste your text to analyze",
            key="input_text",
            height=140,
            placeholder="Paste an article, essay, or paragraph here...",
        )

    # Run implemented NLTK functions safely
    try:
        chars = metrics.count_characters(text)
        words = metrics.count_words(text)
        sentences = metrics.count_sentences(text)
        unique_words = metrics.count_unique_words(text)
    except LookupError as exc:
        st.error(
            "Missing NLTK tokenizer data (`punkt_tab` / `punkt`). "
            "Run `python -c \"import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')\"` "
            f"and reload. Details: {exc}"
        )
        return

    # Run stub functions (returning None until implemented by you)
    content_func = metrics.content_vs_function_words(text)
    paragraphs = metrics.count_paragraphs(text)
    avg_sentence = metrics.average_sentence_length(text)
    questions = metrics.count_questions(text)
    exclamations = metrics.count_exclamations(text)
    num_count = metrics.count_numbers(text)
    num_sum = metrics.sum_numbers(text)
    freq_words = metrics.top_words(text)
    len_dist = metrics.word_length_distribution(text)
    composition = metrics.text_composition(text)
    diversity = metrics.lexical_diversity(text)
    reading_mins = metrics.estimated_reading_time(text)

    # Top 4 KPI Cards (powered by your implemented functions)
    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Characters</div>
                <div class="kpi-value">{chars:,}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Words</div>
                <div class="kpi-value">{words:,}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Sentences</div>
                <div class="kpi-value">{sentences:,}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Unique Words</div>
                <div class="kpi-value">{unique_words:,}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Content vs. Function Words Bar
    if content_func is not None:
        content_pct, function_pct = content_func
        clamped_content = max(0.0, min(100.0, float(content_pct)))
        st.markdown(
            f"""
            <div class="split-card">
                <div class="split-labels">
                    <span style="color: #818cf8;">Content {clamped_content:.0f}%</span>
                    <span style="color: {TEXT_MUTED}; font-size: 0.72rem; letter-spacing: 0.08em;">CONTENT VS. FUNCTION WORDS</span>
                    <span style="color: #2dd4bf;">Function {float(function_pct):.0f}%</span>
                </div>
                <div class="split-track">
                    <div class="split-fill" style="width: {clamped_content:.1f}%;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="split-card">
                <div class="split-labels">
                    <span style="color: #818cf8;">Content --%</span>
                    <span style="color: {TEXT_MUTED}; font-size: 0.72rem; letter-spacing: 0.08em;">CONTENT VS. FUNCTION WORDS</span>
                    <span style="color: #2dd4bf;">Function --%</span>
                </div>
                <div class="stat-pending" style="text-align:center;">
                    Implement <code>content_vs_function_words(text)</code> in <code>metrics.py</code>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 6-Card Secondary Stats Strip
    st.markdown(
        f"""
        <div class="stats-strip">
            <div class="stat-cell">
                <div class="kpi-label">Paragraphs</div>
                <div class="kpi-value">{format_stat(paragraphs)}</div>
            </div>
            <div class="stat-cell">
                <div class="kpi-label">Avg Sentence</div>
                <div class="kpi-value">{format_stat(avg_sentence, " words")}</div>
            </div>
            <div class="stat-cell">
                <div class="kpi-label">Questions</div>
                <div class="kpi-value">{format_stat(questions)}</div>
            </div>
            <div class="stat-cell">
                <div class="kpi-label">Exclamations</div>
                <div class="kpi-value">{format_stat(exclamations)}</div>
            </div>
            <div class="stat-cell">
                <div class="kpi-label">Numbers Found</div>
                <div class="kpi-value">{format_stat(num_count)}</div>
            </div>
            <div class="stat-cell">
                <div class="kpi-label">Sum of Numbers</div>
                <div class="kpi-value">{format_stat(num_sum)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Primary 3 Charts (matching reference.jpg)
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            '<div class="chart-card"><p class="chart-title">Top Words</p>'
            '<p class="chart-subtitle">Most frequent (stop words excluded)</p>',
            unsafe_allow_html=True,
        )
        if freq_words:
            st.plotly_chart(
                build_top_words_chart(freq_words),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        else:
            render_stub_placeholder(
                "top_words(text, n=12)", "[('word', 4), ...] or {'word': 4}"
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown(
            '<div class="chart-card"><p class="chart-title">Word Length Distribution</p>'
            '<p class="chart-subtitle">How long are your words?</p>',
            unsafe_allow_html=True,
        )
        if len_dist:
            st.plotly_chart(
                build_word_length_chart(len_dist),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        else:
            render_stub_placeholder(
                "word_length_distribution(text)", "{3: 12, 4: 8, ...}"
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown(
            '<div class="chart-card"><p class="chart-title">Text Composition</p>'
            '<p class="chart-subtitle">What\'s your text made of?</p>',
            unsafe_allow_html=True,
        )
        if composition:
            st.plotly_chart(
                build_composition_chart(composition),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        else:
            render_stub_placeholder(
                "text_composition(text)",
                "{'Letters': 100, 'Spaces': 20, 'Punctuation': 5, 'Numbers': 2}",
            )
        st.markdown("</div>", unsafe_allow_html=True)

    # Gauges Row (for the gauges requested in information.txt)
    g_col1, g_col2 = st.columns(2, gap="medium")

    with g_col1:
        st.markdown(
            '<div class="chart-card"><p class="chart-title">Lexical Diversity Gauge</p>'
            '<p class="chart-subtitle">Vocabulary richness percentage</p>',
            unsafe_allow_html=True,
        )
        if diversity is not None:
            st.plotly_chart(
                build_gauge_chart(
                    float(diversity), "Unique / Total Words", 100.0, "%", PURPLE
                ),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        else:
            render_stub_placeholder("lexical_diversity(text)", "float (0.0 to 100.0)")
        st.markdown("</div>", unsafe_allow_html=True)

    with g_col2:
        st.markdown(
            '<div class="chart-card"><p class="chart-title">Estimated Reading Time Gauge</p>'
            '<p class="chart-subtitle">Reading duration at ~200 WPM</p>',
            unsafe_allow_html=True,
        )
        if reading_mins is not None:
            max_minutes = max(5.0, float(reading_mins) * 1.5)
            st.plotly_chart(
                build_gauge_chart(
                    float(reading_mins), "Minutes", max_minutes, " min", CYAN
                ),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        else:
            render_stub_placeholder("estimated_reading_time(text)", "float (minutes)")
        st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
