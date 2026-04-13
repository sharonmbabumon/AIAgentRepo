"""
Task definitions for Content Marketing Automation
Defines what each agent should accomplish
"""

from crewai import Task
from datetime import datetime


def create_content_strategy_task(agent, topic: str, target_audience: str):
    """Task 1: Develop content strategy"""
    return Task(
        description=f"""Develop a comprehensive content strategy for the following:
        
Topic: {topic}
Target Audience: {target_audience}
Date: {datetime.now().strftime('%Y-%m-%d')}

Your strategy should include:
1. Key themes and topics to cover
2. Content pillars aligned with audience needs
3. Recommended content types and formats
4. Publishing cadence recommendations
5. Success metrics and KPIs
6. Competitive analysis insights

Be specific, actionable, and data-driven in your recommendations.""",
        agent=agent,
        expected_output="""A detailed content strategy document with:
- 3-5 main content pillars
- Suggested article topics and formats
- Publishing schedule
- Target metrics
- Audience insights
- Competitive positioning"""
    )


def create_content_writing_task(agent, topic: str, context=None):
    """Task 2: Write high-quality content"""
    return Task(
        description=f"""Based on the content strategy provided in the task context, write a compelling blog post/article.

Topic: {topic}

Requirements:
1. Length: 1500-2000 words
2. Structure: Introduction, 4-5 main sections, conclusion
3. Include practical examples and actionable insights
4. Use engaging headlines for each section
5. Include a call-to-action
6. Write in a conversational but professional tone
7. Ensure logical flow and readability

Make the content valuable, original, and tailored to the target audience.""",
        agent=agent,
    context=context,
        expected_output="""A complete, well-structured blog post with:
- Engaging headline and introduction
- 4-5 main sections with subheadings
- Practical examples and case studies
- Clear call-to-action
- Professional formatting
- Approximately 1500-2000 words"""
    )


def create_seo_optimization_task(agent, topic: str, context=None):
    """Task 3: Optimize content for SEO"""
    return Task(
        description=f"""Optimize the article provided in the task context for search engines while maintaining quality and readability.

Topic: {topic}

Please provide:
1. Primary and secondary keyword recommendations
2. Meta title (max 60 chars) and meta description (max 160 chars)
3. Suggested improvements for:
   - Heading structure (H1, H2, H3)
   - Keyword placement and density
   - Internal linking opportunities
   - Image alt text suggestions
4. Readability improvements
5. FAQ section with 4-5 relevant questions
6. Schema markup recommendations

Focus on sustainable, white-hat SEO practices.""",
        agent=agent,
    context=context,
        expected_output="""An SEO optimization report including:
- Meta title and description
- Primary and secondary keywords
- Heading optimization suggestions
- On-page SEO checklist
- Internal linking recommendations
- FAQ section (4-5 Q&A pairs)
- Schema markup suggestions"""
    )


def create_social_media_task(agent, topic: str, context=None):
    """Task 4: Create social media content variants"""
    return Task(
        description=f"""Repurpose the blog content and SEO guidance provided in the task context into social media content for multiple platforms.

Original Topic: {topic}

Create optimized content for:
1. LinkedIn (professional, 1000 char max, with hashtags)
2. Twitter/X (multiple threads, 280 char per tweet, engaging angle)
3. Instagram (caption + 5 caption variations, hashtag strategy)
4. Facebook (engaging post, conversation starter)
5. TikTok/Reels (trending audio suggestions, hook ideas)

For each platform:
- Match the platform's unique culture and norms
- Include platform-specific hashtags and mentions
- Optimize for that platform's algorithm
- Create compelling hooks and CTAs
- Include timestamps and scheduling suggestions

Include a content calendar showing optimal posting times.""",
        agent=agent,
    context=context,
        expected_output="""Social media content package including:
- LinkedIn post with professional angle
- Twitter thread (3-5 tweets)
- Instagram captions with variations
- Facebook post
- TikTok/Reels hook and script
- Hashtag strategies for each platform
- Content calendar with posting times"""
    )
