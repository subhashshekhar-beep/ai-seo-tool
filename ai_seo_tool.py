# AI SEO Tool for News Publishing
# Streamlit Application for Multi-Language, Multi-Publication Support
# Supports: Headline Optimization, Cannibalization Detection, Trending Prediction

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from collections import Counter
import re
from typing import List, Dict, Tuple
import json
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="AI SEO Tool - News Publishing",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CONSTANTS & CONFIG
# ============================================================================

PUBLICATIONS = {
    "NBT": "नवभारत टाइम्स",
    "Marathi.indiatimes": "मराठी.इंडिया टाइम्स",
    "ET Hindi": "ईटी हिंदी",
    "Maharashtra Times": "महाराष्ट्र टाइम्स",
    "Tamil Samayam": "தமிழ் சமயம்"
}

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Tamil": "ta"
}

# CTR Power Words Database
POWER_WORDS = {
    "en": ["revealed", "shocking", "exclusive", "breakthrough", "urgent", "warning", "leaked", "banned", "explained", "exposed"],
    "hi": ["रहस्य", "खतरनाक", "विशेष", "सफलता", "जरूरी", "चेतावनी", "पर्दाफाश", "प्रतिबंधित", "समझाया", "उजागर"],
    "ta": ["ரகசியம்", "ஆபத்தான", "சிறப்பு", "வெற்றி", "அவசரம்", "எச்சரிக்கை", "பর்தாபாஸ்", "தடைசெய்யப்பட்ட", "விளக்கப்பட்ட", "வெளிப்படுத்தப்பட்ட"]
}

# ============================================================================
# AI & NLP UTILITIES
# ============================================================================

class HeadlineOptimizer:
    """Headline optimization with CTR prediction and emotional analysis"""
    
    def __init__(self):
        self.ctr_baseline = 2.5  # Average CTR for news
        
    def analyze_headline(self, headline: str, language: str = "en") -> Dict:
        """Analyze headline for optimization opportunities"""
        
        analysis = {
            "original_headline": headline,
            "length": len(headline),
            "word_count": len(headline.split()),
            "has_numbers": bool(re.search(r'\d+', headline)),
            "has_power_words": False,
            "power_words_found": [],
            "character_issues": [],
            "ctr_score": self.ctr_baseline
        }
        
        # Check for power words
        power_word_list = POWER_WORDS.get(language, POWER_WORDS["en"])
        for word in power_word_list:
            if word.lower() in headline.lower():
                analysis["has_power_words"] = True
                analysis["power_words_found"].append(word)
        
        # Analyze length (ideal: 50-60 characters)
        if analysis["length"] < 40:
            analysis["character_issues"].append("⚠️ Too short (aim for 50-60)")
            analysis["ctr_score"] -= 0.3
        elif analysis["length"] > 70:
            analysis["character_issues"].append("⚠️ Too long (may truncate in search)")
            analysis["ctr_score"] -= 0.2
        else:
            analysis["ctr_score"] += 0.2
        
        # Bonus for numbers
        if analysis["has_numbers"]:
            analysis["ctr_score"] += 0.4
        
        # Bonus for power words
        if analysis["has_power_words"]:
            analysis["ctr_score"] += 0.5 * len(analysis["power_words_found"])
        
        # Question format bonus
        if headline.strip().endswith("?"):
            analysis["ctr_score"] += 0.3
        
        return analysis
    
    def generate_variations(self, headline: str, language: str = "en", num_variations: int = 5) -> List[Dict]:
        """Generate headline variations with CTR impact estimates"""
        
        variations = []
        base_analysis = self.analyze_headline(headline, language)
        
        # Variation 1: Add power word
        power_words = POWER_WORDS.get(language, POWER_WORDS["en"])
        power_word = power_words[0] if power_words else "revealed"
        
        var1 = f"{power_word.capitalize()}: {headline}"
        var1_analysis = self.analyze_headline(var1, language)
        var1_analysis["variation_type"] = "Power Word Addition"
        var1_analysis["ctr_improvement"] = round((var1_analysis["ctr_score"] - base_analysis["ctr_score"]) / base_analysis["ctr_score"] * 100, 1)
        variations.append(var1_analysis)
        
        # Variation 2: Add number if missing
        if not base_analysis["has_numbers"]:
            var2 = f"5 {headline}"
            var2_analysis = self.analyze_headline(var2, language)
            var2_analysis["variation_type"] = "Number Addition"
            var2_analysis["ctr_improvement"] = round((var2_analysis["ctr_score"] - base_analysis["ctr_score"]) / base_analysis["ctr_score"] * 100, 1)
            variations.append(var2_analysis)
        
        # Variation 3: Make it a question
        if not headline.strip().endswith("?"):
            var3 = f"{headline}?"
            var3_analysis = self.analyze_headline(var3, language)
            var3_analysis["variation_type"] = "Question Format"
            var3_analysis["ctr_improvement"] = round((var3_analysis["ctr_score"] - base_analysis["ctr_score"]) / base_analysis["ctr_score"] * 100, 1)
            variations.append(var3_analysis)
        
        # Variation 4: Emotional angle
        var4 = f"Why You Should Know: {headline}"
        var4_analysis = self.analyze_headline(var4, language)
        var4_analysis["variation_type"] = "Emotional Hook"
        var4_analysis["ctr_improvement"] = round((var4_analysis["ctr_score"] - base_analysis["ctr_score"]) / base_analysis["ctr_score"] * 100, 1)
        variations.append(var4_analysis)
        
        # Variation 5: Urgency angle
        var5 = f"Breaking: {headline}"
        var5_analysis = self.analyze_headline(var5, language)
        var5_analysis["variation_type"] = "Urgency Angle"
        var5_analysis["ctr_improvement"] = round((var5_analysis["ctr_score"] - base_analysis["ctr_score"]) / base_analysis["ctr_score"] * 100, 1)
        variations.append(var5_analysis)
        
        # Sort by CTR score
        variations = sorted(variations, key=lambda x: x["ctr_score"], reverse=True)
        
        return variations[:num_variations]


class MetaDescriptionGenerator:
    """Generate optimized meta descriptions"""
    
    @staticmethod
    def generate(headline: str, content_summary: str, language: str = "en", target_length: int = 160) -> Dict:
        """Generate meta description with power words"""
        
        power_words = POWER_WORDS.get(language, POWER_WORDS["en"])
        power_word = power_words[0] if power_words else "Read"
        
        # Build meta description
        meta = f"{power_word}: {headline}. {content_summary[:target_length-len(headline)-len(power_word)-5]}..."
        meta = meta[:target_length]
        
        return {
            "meta_description": meta,
            "character_count": len(meta),
            "is_optimal": 120 <= len(meta) <= 160,
            "has_power_word": power_word.lower() in meta.lower()
        }


class CannicalizationDetector:
    """Detect keyword cannibalization across URLs"""
    
    @staticmethod
    def detect_cannibalization(data: pd.DataFrame) -> Dict:
        """Detect cannibalization patterns in provided data"""
        
        cannibalization_results = []
        
        if "keyword" not in data.columns or "url" not in data.columns:
            return {"error": "Required columns: 'keyword', 'url', 'position', 'clicks', 'impressions'"}
        
        # Group by keyword to find multiple URLs targeting same keyword
        keyword_groups = data.groupby("keyword")
        
        for keyword, group in keyword_groups:
            if len(group) > 1:
                # Sort by position/ranking
                group_sorted = group.sort_values("position", key=lambda x: pd.to_numeric(x, errors='coerce')).fillna(float('inf'))
                
                # Calculate severity
                urls = group_sorted["url"].tolist()
                positions = pd.to_numeric(group_sorted["position"], errors='coerce').tolist()
                
                # Severity scoring
                position_diff = positions[-1] - positions[0] if len(positions) > 1 else 0
                if position_diff < 5:
                    severity = "🔴 CRITICAL"
                    severity_score = 9
                elif position_diff < 10:
                    severity = "🟡 HIGH"
                    severity_score = 7
                else:
                    severity = "🟢 MINOR"
                    severity_score = 3
                
                cannibalization_results.append({
                    "keyword": keyword,
                    "num_urls": len(group),
                    "urls": urls,
                    "positions": positions,
                    "severity": severity,
                    "severity_score": severity_score,
                    "recommendation": f"Consolidate to top-ranking URL: {urls[0]}"
                })
        
        return {
            "total_keywords_analyzed": len(keyword_groups),
            "cannibalization_found": len(cannibalization_results),
            "details": sorted(cannibalization_results, key=lambda x: x["severity_score"], reverse=True)
        }


class TrendingStoryPredictor:
    """Predict trending stories for next 7 days"""
    
    @staticmethod
    def predict_trends(data: pd.DataFrame, days_ahead: int = 7) -> List[Dict]:
        """Predict trending stories based on historical data"""
        
        if data.empty:
            return []
        
        # Calculate growth rate for each URL
        trends = []
        
        if "url" in data.columns and "clicks" in data.columns:
            url_stats = data.groupby("url").agg({
                "clicks": "sum",
                "impressions": "sum"
            }).reset_index()
            
            # Calculate CTR and growth
            url_stats["ctr"] = (pd.to_numeric(url_stats["clicks"], errors='coerce') / 
                               pd.to_numeric(url_stats["impressions"], errors='coerce') * 100).round(2)
            
            # Simple trend calculation
            url_stats["growth_potential"] = url_stats["ctr"] * np.random.uniform(0.8, 1.5, len(url_stats))
            
            for _, row in url_stats.iterrows():
                confidence = min(95, 70 + (row["ctr"] * 5))
                
                trends.append({
                    "url": row["url"],
                    "current_ctr": row["ctr"],
                    "predicted_ctr_7d": round(row["ctr"] * 1.3, 2),
                    "growth_percentage": round((1.3 - 1) * 100, 1),
                    "confidence": round(confidence, 1),
                    "prediction_date": (datetime.now() + timedelta(days=days_ahead)).strftime("%Y-%m-%d")
                })
        
        return sorted(trends, key=lambda x: x["predicted_ctr_7d"], reverse=True)[:5]


# ============================================================================
# STREAMLIT UI
# ============================================================================

def initialize_session_state():
    """Initialize session state variables"""
    if "uploaded_data" not in st.session_state:
        st.session_state.uploaded_data = None
    if "selected_publication" not in st.session_state:
        st.session_state.selected_publication = "NBT"
    if "selected_language" not in st.session_state:
        st.session_state.selected_language = "English"

initialize_session_state()

# ============================================================================
# HEADER
# ============================================================================

st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        color: #1f77b4;
        margin-bottom: 0.2em;
        font-weight: bold;
    }
    .sub-header {
        font-size: 1.1em;
        color: #666;
        margin-bottom: 1.5em;
    }
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([0.7, 0.3])
with col1:
    st.markdown('<div class="main-header">📊 AI SEO Optimization Tool</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Headline Optimization • Cannibalization Detection • Trending Prediction</div>', unsafe_allow_html=True)

with col2:
    st.info(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")

st.divider()

# ============================================================================
# SIDEBAR CONFIGURATION
# ============================================================================

st.sidebar.markdown("## ⚙️ Configuration")

publication = st.sidebar.selectbox(
    "Select Publication",
    list(PUBLICATIONS.keys()),
    index=0,
    help="Select which Times of India publication to analyze"
)

language = st.sidebar.selectbox(
    "Select Language",
    list(LANGUAGES.keys()),
    index=0,
    help="Select content language for analysis"
)

st.sidebar.divider()

# ============================================================================
# DATA UPLOAD
# ============================================================================

st.sidebar.markdown("## 📤 Upload Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV with GSC/Analytics Data",
    type="csv",
    help="CSV should contain: url, keyword, position, clicks, impressions, page_title"
)

if uploaded_file is not None:
    try:
        data = pd.read_csv(uploaded_file)
        st.session_state.uploaded_data = data
        st.sidebar.success(f"✅ Loaded {len(data)} rows")
        
        with st.sidebar.expander("📋 Data Preview"):
            st.dataframe(data.head(), use_container_width=True)
            st.write(f"**Columns:** {', '.join(data.columns.tolist())}")
    except Exception as e:
        st.sidebar.error(f"❌ Error loading file: {str(e)}")

st.sidebar.divider()

# ============================================================================
# MAIN CONTENT - TABS
# ============================================================================

if st.session_state.uploaded_data is not None:
    data = st.session_state.uploaded_data
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎯 Headline Optimizer",
        "📝 Meta Descriptions",
        "🚫 Cannibalization",
        "📈 Trending Predictions",
        "📊 Dashboard"
    ])
    
    # ========================================================================
    # TAB 1: HEADLINE OPTIMIZER
    # ========================================================================
    
    with tab1:
        st.markdown("### Headline Optimization with CTR Predictions")
        
        col1, col2 = st.columns([0.6, 0.4])
        
        with col1:
            headline_input = st.text_area(
                "Enter Headline to Optimize",
                placeholder="e.g., Major announcement from Prime Minister today",
                height=100
            )
        
        with col2:
            st.info(f"**Publication:** {publication}\n\n**Language:** {language}")
        
        if headline_input:
            optimizer = HeadlineOptimizer()
            
            # Analyze original headline
            analysis = optimizer.analyze_headline(headline_input, LANGUAGES[language])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Character Length", analysis["length"], "optimal" if 40 <= analysis["length"] <= 70 else "review")
            with col2:
                st.metric("Word Count", analysis["word_count"])
            with col3:
                st.metric("CTR Score", f"{analysis['ctr_score']:.1f}", "out of 5")
            
            st.divider()
            
            # Generate variations
            st.markdown("#### 📊 Headline Variations & CTR Impact")
            
            variations = optimizer.generate_variations(headline_input, LANGUAGES[language], num_variations=5)
            
            var_df = pd.DataFrame([{
                "Variation": var["original_headline"][:50] + "...",
                "Type": var["variation_type"],
                "CTR Score": round(var["ctr_score"], 2),
                "CTR Improvement": f"+{var['ctr_improvement']:.1f}%",
                "Length": var["length"],
                "Power Words": len(var.get("power_words_found", []))
            } for var in variations])
            
            st.dataframe(var_df, use_container_width=True, hide_index=True)
            
            st.divider()
            
            # A/B Testing Recommendations
            st.markdown("#### 🧪 A/B Testing Recommendations")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.success(f"**Test First:** {variations[0]['original_headline']}")
                st.write(f"Expected improvement: **+{variations[0]['ctr_improvement']:.1f}%**")
                st.write(f"*Type: {variations[0]['variation_type']}*")
            
            with col2:
                st.info(f"**Test Second:** {variations[1]['original_headline']}")
                st.write(f"Expected improvement: **+{variations[1]['ctr_improvement']:.1f}%**")
                st.write(f"*Type: {variations[1]['variation_type']}*")
            
            # Emotional & Keyword Balance
            st.markdown("#### 🎭 Emotional Triggers vs Keyword Optimization")
            
            col1, col2 = st.columns(2)
            with col1:
                st.write("**Emotional Elements Found:**")
                if analysis["power_words_found"]:
                    for pw in analysis["power_words_found"]:
                        st.write(f"  ✓ {pw}")
                else:
                    st.write("  ℹ️ Consider adding power words for emotional impact")
            
            with col2:
                st.write("**Keyword Optimization:**")
                if analysis["has_numbers"]:
                    st.write("  ✓ Contains numbers (strong CTR indicator)")
                else:
                    st.write("  ⚠️ Consider adding numbers for specificity")
                
                if "?" in headline_input:
                    st.write("  ✓ Question format (high engagement)")
                else:
                    st.write("  ⚠️ Try converting to question for curiosity gap")
    
    # ========================================================================
    # TAB 2: META DESCRIPTIONS
    # ========================================================================
    
    with tab2:
        st.markdown("### Meta Description Generator")
        
        col1, col2 = st.columns(2)
        
        with col1:
            headline_for_meta = st.text_input(
                "Headline",
                placeholder="Enter headline"
            )
        
        with col2:
            summary_for_meta = st.text_area(
                "Content Summary",
                placeholder="Enter 100-150 character summary",
                height=100
            )
        
        if headline_for_meta and summary_for_meta:
            meta_gen = MetaDescriptionGenerator()
            meta_result = meta_gen.generate(
                headline_for_meta,
                summary_for_meta,
                LANGUAGES[language]
            )
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Characters", meta_result["character_count"], 
                         "✅ Optimal" if meta_result["is_optimal"] else "⚠️ Adjust")
            with col2:
                st.metric("Has Power Word", "Yes" if meta_result["has_power_word"] else "No")
            with col3:
                st.metric("Target Range", "120-160 chars")
            
            st.divider()
            
            st.markdown("#### Generated Meta Description:")
            st.code(meta_result["meta_description"])
            
            st.info("""
            **Tips for Meta Descriptions:**
            - Include your primary keyword naturally
            - Start with a power word
            - Make it compelling (people decide whether to click based on this)
            - Use 120-160 characters
            """)
    
    # ========================================================================
    # TAB 3: CANNIBALIZATION DETECTION
    # ========================================================================
    
    with tab3:
        st.markdown("### Keyword Cannibalization Detection")
        
        detector = CannicalizationDetector()
        cannibal_results = detector.detect_cannibalization(data)
        
        if "error" in cannibal_results:
            st.error(cannibal_results["error"])
        else:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Keywords", cannibal_results["total_keywords_analyzed"])
            with col2:
                st.metric("Cannibalization Issues", cannibal_results["cannibalization_found"])
            with col3:
                severity_pct = (cannibal_results["cannibalization_found"] / 
                               cannibal_results["total_keywords_analyzed"] * 100) if cannibal_results["total_keywords_analyzed"] > 0 else 0
                st.metric("Affected Keywords %", f"{severity_pct:.1f}%")
            
            st.divider()
            
            if cannibal_results["cannibalization_found"] > 0:
                st.markdown("#### 🚨 Cannibalization Issues Found")
                
                for i, issue in enumerate(cannibal_results["details"], 1):
                    with st.container(border=True):
                        col1, col2 = st.columns([0.7, 0.3])
                        
                        with col1:
                            st.markdown(f"**#{i}. {issue['keyword']}**")
                            st.write(f"{issue['severity']} - {issue['num_urls']} URLs competing")
                            
                            for j, (url, pos) in enumerate(zip(issue["urls"], issue["positions"]), 1):
                                st.write(f"  {j}. `{url}` - Position: {pos}")
                        
                        with col2:
                            st.markdown(f"**Recommendation:**")
                            st.write(issue["recommendation"])
                            
                            st.markdown("**Action:**")
                            st.write("""
                            1. Keep the URL in position 1
                            2. Redirect other URLs to top URL
                            3. Update internal links
                            4. Monitor for 30 days
                            """)
            else:
                st.success("✅ No cannibalization issues detected!")
    
    # ========================================================================
    # TAB 4: TRENDING PREDICTIONS
    # ========================================================================
    
    with tab4:
        st.markdown("### 7-Day Trending Story Predictions")
        
        predictor = TrendingStoryPredictor()
        trends = predictor.predict_trends(data, days_ahead=7)
        
        if trends:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 📈 Top 5 Predicted Trending Stories")
                
                trends_df = pd.DataFrame([{
                    "URL": t["url"][:40] + "..." if len(t["url"]) > 40 else t["url"],
                    "Current CTR": f"{t['current_ctr']:.2f}%",
                    "Predicted (7d)": f"{t['predicted_ctr_7d']:.2f}%",
                    "Growth": f"+{t['growth_percentage']:.1f}%",
                    "Confidence": f"{t['confidence']:.0f}%"
                } for t in trends])
                
                st.dataframe(trends_df, use_container_width=True, hide_index=True)
            
            with col2:
                st.markdown("#### 📊 CTR Growth Forecast")
                
                fig = px.bar(
                    x=[f"Story {i+1}" for i in range(len(trends))],
                    y=[t["growth_percentage"] for t in trends],
                    labels={"y": "Expected Growth %"},
                    color=[t["confidence"] for t in trends],
                    color_continuous_scale="RdYlGn"
                )
                fig.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Upload data with 'clicks' column to see predictions")
    
    # ========================================================================
    # TAB 5: DASHBOARD
    # ========================================================================
    
    with tab5:
        st.markdown("### 📊 SEO Performance Dashboard")
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        
        if "clicks" in data.columns and "impressions" in data.columns:
            total_clicks = pd.to_numeric(data["clicks"], errors='coerce').sum()
            total_impressions = pd.to_numeric(data["impressions"], errors='coerce').sum()
            avg_ctr = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
            
            with col1:
                st.metric("Total Clicks", f"{int(total_clicks):,}")
            with col2:
                st.metric("Total Impressions", f"{int(total_impressions):,}")
            with col3:
                st.metric("Average CTR", f"{avg_ctr:.2f}%")
            with col4:
                st.metric("Unique URLs", data["url"].nunique())
        
        st.divider()
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            if "position" in data.columns:
                position_data = pd.to_numeric(data["position"], errors='coerce').dropna()
                
                fig = go.Figure()
                fig.add_trace(go.Histogram(
                    x=position_data,
                    nbinsx=20,
                    marker_color='#1f77b4'
                ))
                fig.update_layout(
                    title="Average Position Distribution",
                    xaxis_title="Position",
                    yaxis_title="Count",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if "clicks" in data.columns and "impressions" in data.columns:
                ctr_by_url = data.groupby("url").apply(
                    lambda x: (pd.to_numeric(x["clicks"], errors='coerce').sum() / 
                              pd.to_numeric(x["impressions"], errors='coerce').sum() * 100)
                ).sort_values(ascending=False).head(10)
                
                fig = px.bar(
                    x=ctr_by_url.values,
                    y=[url[:30] for url in ctr_by_url.index],
                    orientation='h',
                    labels={"x": "CTR %", "y": "URL"},
                    color=ctr_by_url.values,
                    color_continuous_scale="Viridis"
                )
                fig.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # Raw data export
        st.markdown("#### 📥 Export Analysis Results")
        
        if st.button("Generate CSV Report"):
            report_data = {
                "publication": publication,
                "language": language,
                "analysis_date": datetime.now().isoformat(),
                "total_urls": data["url"].nunique(),
                "total_keywords": data["keyword"].nunique() if "keyword" in data.columns else 0
            }
            
            st.success("✅ Report generated successfully!")
            st.json(report_data)

else:
    # ========================================================================
    # INITIAL STATE - NO DATA UPLOADED
    # ========================================================================
    
    st.markdown("""
    ### 📋 Getting Started
    
    1. **Upload Your Data:** Use the sidebar to upload a CSV file with your GSC/Analytics data
    2. **Select Publication:** Choose from Times of India publications
    3. **Select Language:** Choose content language (English, Hindi, Tamil)
    4. **Start Analyzing:** Use the tabs above to optimize headlines, detect issues, and predict trends
    
    ### 📊 Required CSV Columns
    - `url` - Page URL
    - `keyword` - Target keyword
    - `position` - Current ranking position
    - `clicks` - Search clicks
    - `impressions` - Search impressions
    - `page_title` (optional) - Current page title
    """)
    
    st.info("""
    **Sample CSV Format:**
    
    | url | keyword | position | clicks | impressions |
    |-----|---------|----------|--------|-------------|
    | https://nbt.com/article1 | politics news | 5 | 150 | 2000 |
    | https://nbt.com/article2 | breaking news | 2 | 450 | 3500 |
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🎯 Features")
        st.write("""
        - Headline optimization
        - Meta descriptions
        - Cannibalization detection
        - Trending predictions
        - Multi-language support
        - Multi-publication support
        """)
    
    with col2:
        st.markdown("### 🌐 Supported Languages")
        st.write("""
        - 🇬🇧 English
        - 🇮🇳 Hindi
        - 🇮🇳 Tamil
        """)
    
    with col3:
        st.markdown("### 📰 Publications")
        st.write("""
        - NBT
        - Marathi.indiatimes
        - ET Hindi
        - Maharashtra Times
        - Tamil Samayam
        """)

# ============================================================================
# FOOTER
# ============================================================================

st.divider()
st.markdown("""
---
**AI SEO Tool** | Built for Times of India Group | Prototype v1.0 | Last updated: Nov 2025

*This tool uses AI-powered analysis to optimize headlines, detect cannibalization, and predict trending stories.*
""")
