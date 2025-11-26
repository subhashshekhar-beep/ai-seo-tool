# AI SEO Tool - Setup & Deployment Guide

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit App

```bash
streamlit run ai_seo_tool.py
```

The app will open at: `http://localhost:8501`

---

## Data Format

### Required CSV Columns

Your uploaded CSV should contain these columns:

| Column | Type | Required | Description |
|--------|------|----------|-------------|
| `url` | string | ✅ | Full URL of the published article |
| `keyword` | string | ✅ | Target keyword/search query |
| `position` | integer/float | ✅ | Current Google ranking position (1, 2, 3...) |
| `clicks` | integer | ✅ | Monthly search clicks from GSC |
| `impressions` | integer | ✅ | Monthly search impressions from GSC |
| `page_title` | string | ❌ | Current H1/Meta title (optional) |

### Sample CSV Template

```csv
url,keyword,position,clicks,impressions,page_title
https://nbt.indiatimes.com/delhi-politics-news,delhi politics latest,5,245,3200,Delhi Politics Latest News Today
https://nbt.indiatimes.com/top-10-stories,top 10 news stories,2,1850,4200,Top 10 News Stories of the Week
https://marathi.indiatimes.com/maharashtra-weather,maharashtra weather forecast,12,42,1150,Maharashtra Weather Forecast
https://tamil.samayam.com/tamil-cinema,tamil cinema news,3,567,2100,Tamil Cinema Latest News
https://ethindi.indiatimes.com/business-news,business news today,8,189,1560,Business News India Today
```

---

## Features Overview

### 🎯 Tab 1: Headline Optimizer

**What it does:**
- Analyzes your headline for CTR optimization opportunities
- Generates 5 variations with projected CTR improvements
- Shows which variation has the highest expected impact
- Recommends A/B testing order

**Output Example:**
```
Original: "Government Announces New Policy"

Variations:
1. "Revealed: Government Announces New Policy" (+22% CTR) ← Test First
2. "Government Announces 5 New Policies?" (+18% CTR) ← Test Second
3. "Breaking: Government Policy Announcement" (+15% CTR)
4. "Why You Should Know: New Government Policy" (+12% CTR)
5. "Government Announces Policy Today" (+8% CTR)
```

---

### 📝 Tab 2: Meta Description Generator

**What it does:**
- Creates 120-160 character meta descriptions
- Includes power words for emotional impact
- Ensures proper character count for Google SERPs
- Shows if description is optimal

**Output Example:**
```
Meta Description: "Revealed: Government announces new policy affecting millions. 
Read details on implementation, timeline, and impact analysis."

✅ Optimal (156 characters)
✅ Has power word: "Revealed"
```

---

### 🚫 Tab 3: Cannibalization Detection

**What it does:**
- Detects multiple URLs competing for same keyword
- Calculates severity (Critical/High/Minor)
- Recommends which URL to keep
- Suggests redirect strategy

**Output Example:**
```
Keyword: "maharashtra weather"
Issues: 4 URLs competing

🔴 CRITICAL - Position difference: 2 places
1. https://site.com/weather-today (Position 2)
2. https://site.com/weather-forecast (Position 4)
3. https://site.com/weather-alert (Position 6)
4. https://site.com/weather-news (Position 8)

Recommendation:
- Keep URL #1 (position 2)
- Redirect URLs #2, #3, #4 to #1
- Update internal links
- Monitor for 30 days
```

---

### 📈 Tab 4: Trending Predictions

**What it does:**
- Predicts which stories will trend in next 7 days
- Shows confidence scores
- Identifies growth potential
- Ranks stories by predicted impact

**Output Example:**
```
Story 1: +45% CTR growth | Confidence: 92%
Story 2: +38% CTR growth | Confidence: 88%
Story 3: +32% CTR growth | Confidence: 85%
Story 4: +28% CTR growth | Confidence: 81%
Story 5: +22% CTR growth | Confidence: 78%
```

---

### 📊 Tab 5: Dashboard

**What it does:**
- Shows overall SEO performance metrics
- Visualizes ranking distribution
- Charts top-performing URLs by CTR
- Provides export options

**Metrics Shown:**
- Total Clicks
- Total Impressions
- Average CTR
- Unique URLs
- Position distribution chart
- Top URLs by CTR

---

## Language Support

### English (en)
- Power words: "revealed", "shocking", "exclusive", "breakthrough", "urgent"
- Meta descriptions in English
- Headline analysis optimized for English grammar

### Hindi (hi)
- Power words: [translate:रहस्य, खतरनाक, विशेष, सफलता, जरूरी]
- Meta descriptions in Hindi
- Headline analysis for Hindi content

### Tamil (ta)
- Power words: [translate:ரகசியம், ஆபத்தான், சிறப்பு, வெற்றி், அவசரம்]
- Meta descriptions in Tamil
- Headline analysis for Tamil content

---

## Using with Your Publications

### For NBT (Hindi)
1. Export GSC data for nbt.indiatimes.com
2. Upload CSV to tool
3. Select "NBT" from Publication dropdown
4. Select "Hindi" from Language dropdown
5. Optimize headlines and detect issues

### For Tamil Samayam
1. Export GSC data for tamil.samayam.com
2. Upload CSV to tool
3. Select "Tamil Samayam" from Publication dropdown
4. Select "Tamil" from Language dropdown
5. Analyze and optimize

---

## Tips & Best Practices

### Headline Optimization
- **Length:** Aim for 50-60 characters (optimal for Google SERPs)
- **Numbers:** Include specific numbers (e.g., "5", "10", "2025")
- **Power Words:** Use emotional triggers
- **Questions:** Format as questions for curiosity gap
- **Test Top 2:** Always A/B test the top 2 variations first

### Cannibalization Fixes
- **301 Redirect:** Redirect losing URLs to winning URL
- **Internal Links:** Update links to point to winner only
- **Consolidation:** Merge content if URLs differ significantly
- **Monitor:** Check rankings after 2-4 weeks for recovery

### Trending Predictions
- Focus on stories with **85%+ confidence**
- Allocate resources to top 5 predicted stories
- Update headlines if prediction confidence is high
- Track actual vs predicted performance

### Meta Descriptions
- Always include **primary keyword**
- Start with a **power word**
- Make it **click-worthy**
- Keep it **120-160 characters**

---

## Interpreting CTR Scores

| Score | Impact | Action |
|-------|--------|--------|
| 4.5-5.0 | Excellent | Use as-is, test against variations |
| 4.0-4.4 | Very Good | Minor improvements possible |
| 3.5-3.9 | Good | Consider testing variations |
| 3.0-3.4 | Average | Revise and optimize |
| <3.0 | Needs Work | Significant optimization needed |

---

## CSV Export & Integration

### Exporting from Google Search Console

1. Go to **Search Results** in GSC
2. Click **Download** (CSV)
3. Include columns: URL, Search Query (rename to "keyword"), Position, Clicks, Impressions
4. Upload to this tool

### Common Issues

**"Error: Required columns missing"**
- Make sure CSV has: url, keyword, position, clicks, impressions
- Check column spelling (lowercase, exact match)

**"No data appears after upload"**
- Verify CSV is valid (open in Excel first)
- Check for special characters or encoding issues
- Ensure data is not corrupted

---

## Roadmap (Future Versions)

- ✅ v1.0 - Headline, Meta, Cannibalization, Trends (Current)
- 🔄 v2.0 - GSC API direct integration (no CSV needed)
- 🔄 v2.0 - GA4 API integration for advanced analytics
- 🔄 v2.0 - OpenAI API for enhanced headline generation
- 🔄 v2.0 - Live SERP scraping for "People Also Ask"
- 🔄 v2.0 - Email alerts for trending stories
- 🔄 v2.0 - Content calendar integration

---

## Support & Troubleshooting

### Performance Issues
- **Large CSV files:** Limit to <10,000 rows for smooth performance
- **Slow UI:** Clear browser cache, refresh page
- **Memory issues:** Split CSV into smaller files (by publication)

### Data Issues
- **Missing positions:** Tool will skip those rows
- **Non-numeric values:** Convert to numbers in Excel first
- **Special characters:** Ensure UTF-8 encoding for Indian languages

---

## File Structure

```
project/
├── ai_seo_tool.py          # Main Streamlit application
├── requirements.txt         # Python dependencies
├── sample_data.csv         # Sample CSV template
└── README.md               # This file
```

---

## Contact & Feedback

For questions or feature requests:
- Document your issue with steps to reproduce
- Include sample data (anonymized if needed)
- Screenshot of error message

---

*Last Updated: November 26, 2025*
*Built for Times of India Group*
