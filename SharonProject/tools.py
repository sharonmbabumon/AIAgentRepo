"""
Tool definitions for the CrewAI agents
These tools help agents research, analyze, and process information
"""

from crewai.tools import tool
import json
from datetime import datetime


@tool("Research Tool")
def research_tool(topic: str) -> dict:
    """
    Research tool for gathering information about a topic.
    In production, this would connect to APIs like Google Search, Wikipedia, etc.
    """
    # Simulated research data
    research_data = {
        "topic": topic,
        "timestamp": datetime.now().isoformat(),
        "search_results": [
            f"Top trend in {topic}: AI-driven solutions gaining traction",
            f"Market size for {topic}: Growing at 25% CAGR",
            f"Key players in {topic}: Including both established and startups",
        ],
        "audience_insights": {
            "pain_points": [
                "Time constraints",
                "Cost optimization",
                "ROI measurement",
                "Staying current with trends"
            ],
            "preferences": [
                "Practical, actionable advice",
                "Case studies and examples",
                "Data-driven insights",
                "Step-by-step guides"
            ]
        },
        "content_gaps": [
            "Few practical implementation guides",
            "Limited case studies",
            "Need for beginner-friendly content"
        ]
    }
    return research_data


@tool("SEO Analyzer")
def seo_analyzer(content: str, keyword: str = "") -> dict:
    """
    Analyzes content for SEO optimization opportunities.
    Returns SEO metrics and recommendations.
    """
    # Simulated SEO analysis
    word_count = len(content.split())
    has_h2 = content.count("##") > 0
    has_h3 = content.count("###") > 0
    
    seo_analysis = {
        "readability_score": 75,
        "word_count": word_count,
        "target_range": "1500-2000",
        "word_count_status": "good" if 1500 <= word_count <= 2000 else "needs_adjustment",
        "structure_analysis": {
            "has_h2_headings": has_h2,
            "has_h3_headings": has_h3,
            "heading_score": 80,
            "suggestions": [
                "Ensure main heading is unique and keyword-rich",
                "Use 2-3 subheadings per 300 words",
                "Keep heading hierarchy logical"
            ]
        },
        "keyword_optimization": {
            "primary_keyword": keyword or "main topic",
            "keyword_density": "1-2%",
            "secondary_keywords": ["related_keyword_1", "related_keyword_2", "related_keyword_3"],
            "score": 85,
            "recommendations": [
                "Include primary keyword in first 100 words",
                "Use variations and related keywords naturally",
                "Avoid keyword stuffing"
            ]
        },
        "internal_linking_opportunity": 5,
        "external_linking_opportunity": 3,
        "estimated_ranking_potential": "High (page 1 potential)"
    }
    return seo_analysis


@tool("Social Media Template")
def social_media_template(content_type: str = "blog") -> dict:
    """
    Provides templates and guidelines for social media content creation.
    Returns platform-specific formatting and strategies.
    """
    templates = {
        "linkedin": {
            "format": "Professional thought leadership",
            "max_length": 3000,
            "hashtags": 5,
            "tone": "Professional, insightful, authoritative",
            "engagement_tactics": ["Ask questions", "Share data", "Tell stories", "Use visuals"],
            "hooks": [
                "What nobody is talking about...",
                "I learned X from Y years of...",
                "Here's what changed in our approach..."
            ]
        },
        "twitter": {
            "format": "Thread format (max 280 chars per tweet)",
            "threads": 5,
            "tone": "Conversational, punchy, engaging",
            "hashtags": 2,
            "engagement_tactics": ["First tweet is a hook", "Number your tweets", "End with CTA"],
            "trends_to_watch": ["Current trending topics", "Industry-specific hashtags"]
        },
        "instagram": {
            "format": "Visual-first with caption",
            "max_caption": 2200,
            "hashtags": 20,
            "tone": "Inspirational, relatable, visual",
            "content_types": ["Carousels", "Reels", "Stories", "Educational slides"],
            "engagement_tactics": ["Story highlights", "Stickers", "Polls", "CTAs in captions"]
        },
        "facebook": {
            "format": "Community-focused discussion starter",
            "max_length": 500,
            "hashtags": 3,
            "tone": "Friendly, community-building",
            "engagement_tactics": ["Start conversations", "Ask for opinions", "Create events"],
            "timing": "Published when audience is most active"
        },
        "tiktok_reels": {
            "format": "Short-form video (15-60 secs)",
            "hooks": "First 3 seconds critical",
            "tone": "Trendy, entertaining, authentic",
            "elements": ["Music/audio", "Trending sounds", "Visual effects", "Text overlays"],
            "engagement_tactics": ["Use trending audio", "Call to action in text", "Series format"]
        }
    }
    
    return {
        "platform_guidelines": templates,
        "best_practices": {
            "post_frequency": "Daily for Instagram, TikTok; 2-3x for Twitter; 3-4x/week for LinkedIn",
            "optimal_times": {
                "linkedin": "Tuesday-Thursday, 8-10 AM",
                "twitter": "3 times daily spread throughout day",
                "instagram": "Morning (8-10 AM) or Evening (7-9 PM)",
                "facebook": "Evening (7-9 PM)",
                "tiktok": "Evening and late night"
            },
            "engagement_metrics": ["Likes", "Shares", "Comments", "Click-through rate", "Video views"]
        }
    }
