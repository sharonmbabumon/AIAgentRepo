"""
Content Marketing Automation with CrewAI
4-Agent System: Strategist, Writer, SEO Specialist, Social Media Manager
Uses Open Source LLMs via Ollama
"""

import argparse
import os
import sys
from dotenv import load_dotenv
from datetime import datetime
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Crew, Process, LLM
from config.agents import (
    create_strategist_agent,
    create_writer_agent,
    create_seo_agent,
    create_social_media_agent
)
from config.tasks import (
    create_content_strategy_task,
    create_content_writing_task,
    create_seo_optimization_task,
    create_social_media_task
)

# Load environment variables
load_dotenv()


def serialize_output(output):
    """Convert CrewAI outputs into JSON-safe data."""
    if output is None:
        return None

    if isinstance(output, (str, int, float, bool)):
        return output

    if isinstance(output, list):
        return [serialize_output(item) for item in output]

    if isinstance(output, dict):
        return {key: serialize_output(value) for key, value in output.items()}

    if hasattr(output, "model_dump"):
        try:
            return output.model_dump()
        except TypeError:
            pass

    serialized = {}
    for attr in ("raw", "summary", "description", "agent", "json_dict", "output_format"):
        if hasattr(output, attr):
            serialized[attr] = serialize_output(getattr(output, attr))

    return serialized or str(output)


def parse_args():
    """Parse optional command-line arguments."""
    parser = argparse.ArgumentParser(description="Run the content marketing automation workflow.")
    parser.add_argument("--topic", help="Topic or subject for the generated content.")
    parser.add_argument(
        "--audience",
        dest="target_audience",
        help="Target audience for the generated content.",
    )
    return parser.parse_args()

# Initialize LLM configuration for open source models
def get_ollama_llm():
    """
    Configure LLM to use Ollama with open source models
    Make sure Ollama is running: ollama serve
    Models available: mistral, llama2, neural-chat, starling-lm, etc.
    """
    try:
        model_name = os.getenv("OLLAMA_MODEL", "mistral")
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

        print(f"📚 Initializing Ollama LLM with model: {model_name}")
        print(f"📍 Ollama URL: {base_url}")

        llm = LLM(
            model=f"ollama/{model_name}",
            base_url=base_url,
            temperature=float(os.getenv("LLM_TEMPERATURE", 0.7)),
        )

        return llm
    except Exception as e:
        print(f"❌ Error initializing Ollama: {e}")
        print("Make sure Ollama is running with: ollama serve")
        print(f"And pull a model with: ollama pull {os.getenv('OLLAMA_MODEL', 'mistral')}")
        sys.exit(1)


def run_content_marketing_automation(topic: str, target_audience: str):
    """
    Run the complete content marketing automation workflow
    
    Args:
        topic: The content topic/subject
        target_audience: Who the content is for
    """
    
    print("\n" + "="*70)
    print("🚀 CONTENT MARKETING AUTOMATION WITH CREWAI")
    print("="*70)
    print(f"📝 Topic: {topic}")
    print(f"👥 Target Audience: {target_audience}")
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70 + "\n")
    
    # Initialize LLM
    llm = get_ollama_llm()
    
    # Create all agents
    print("\n📋 Creating specialized agents...\n")
    
    strategist = create_strategist_agent(llm)
    writer = create_writer_agent(llm)
    seo_specialist = create_seo_agent(llm)
    social_media_manager = create_social_media_agent(llm)
    
    print("✓ Content Strategist agent created")
    print("✓ Content Writer agent created")
    print("✓ SEO Specialist agent created")
    print("✓ Social Media Manager agent created")
    
    # Create tasks in sequence
    print("\n📌 Defining tasks for agents...\n")
    
    task_1 = create_content_strategy_task(strategist, topic, target_audience)
    task_2 = create_content_writing_task(writer, topic, context=[task_1])
    task_3 = create_seo_optimization_task(seo_specialist, topic, context=[task_2])
    task_4 = create_social_media_task(social_media_manager, topic, context=[task_2, task_3])
    
    print("✓ Task 1: Content Strategy defined")
    print("✓ Task 2: Content Writing defined")
    print("✓ Task 3: SEO Optimization defined")
    print("✓ Task 4: Social Media Content defined")
    
    # Create crew with sequential process
    print("\n👥 Assembling the crew...\n")
    
    crew = Crew(
        agents=[strategist, writer, seo_specialist, social_media_manager],
        tasks=[task_1, task_2, task_3, task_4],
        process=Process.sequential,  # Tasks execute one after another
        verbose=True,
        max_retries=2,
    )
    
    print("✓ Crew assembled with SEQUENTIAL process")
    print("\n" + "-"*70)
    print("🎬 STARTING CONTENT AUTOMATION WORKFLOW")
    print("-"*70 + "\n")
    
    # Execute the crew
    try:
        result = crew.kickoff()
        
        print("\n" + "="*70)
        print("✅ CONTENT MARKETING AUTOMATION COMPLETE!")
        print("="*70)
        
        # Save results to file
        output_dir = os.getenv("OUTPUT_FOLDER", "./outputs")
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = os.path.join(output_dir, f"content_marketing_{timestamp}.json")
        
        output_data = {
            "topic": topic,
            "target_audience": target_audience,
            "created_at": datetime.now().isoformat(),
            "results": serialize_output(result),
            "task_outputs": {
                "strategy": serialize_output(task_1.output),
                "content": serialize_output(task_2.output),
                "seo_optimization": serialize_output(task_3.output),
                "social_media": serialize_output(task_4.output),
            }
        }

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        
        # Also save as text file
        output_file_txt = os.path.join(output_dir, f"content_marketing_{timestamp}.txt")
        with open(output_file_txt, 'w', encoding='utf-8') as f:
            f.write(f"CONTENT MARKETING AUTOMATION RESULTS\n")
            f.write(f"{'='*70}\n")
            f.write(f"Topic: {topic}\n")
            f.write(f"Target Audience: {target_audience}\n")
            f.write(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*70}\n\n")
            f.write(f"CONTENT STRATEGIST OUTPUT:\n{'-'*70}\n{task_1.output}\n\n")
            f.write(f"CONTENT WRITER OUTPUT:\n{'-'*70}\n{task_2.output}\n\n")
            f.write(f"SEO SPECIALIST OUTPUT:\n{'-'*70}\n{task_3.output}\n\n")
            f.write(f"SOCIAL MEDIA MANAGER OUTPUT:\n{'-'*70}\n{task_4.output}\n\n")
            f.write(f"FINAL CREW RESULT:\n{'-'*70}\n{result}\n")
        
        print(f"\n📁 Results saved to: {output_file_txt}")
        print(f"📁 JSON output saved to: {output_file}")
        
        return result
        
    except Exception as e:
        print(f"\n❌ Error during crew execution: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure Ollama is running: ollama serve")
        print(f"2. Make sure the model is pulled: ollama pull {os.getenv('OLLAMA_MODEL', 'mistral')}")
        print("3. Check that all dependencies are installed: pip install -r requirements.txt")
        raise


def main():
    """Main entry point"""
    args = parse_args()
    
    # Example use case: Tech Blog Content
    default_topic = "Any One can dance"
    default_target_audience = "Dancers"
    topic = args.topic or default_topic
    target_audience = args.target_audience or default_target_audience
    
    # You can also customize these:
    # topic = "Remote Work Best Practices"
    # target_audience = "HR professionals and team managers"
    
    if args.topic or args.target_audience:
        print("\n🎯 CUSTOM RUN:")
    else:
        print("\n🎯 DEFAULT EXAMPLE USE CASE:")
    print(f"   Topic: {topic}")
    print(f"   Audience: {target_audience}")
    print("\n💡 To customize, edit the defaults in main() or pass --topic and --audience")
    
    # Run the automation
    result = run_content_marketing_automation(topic, target_audience)
    
    print("\n" + "="*70)
    print("📊 WORKFLOW SUMMARY")
    print("="*70)
    print("\n✓ Agent 1: Content Strategist")
    print("  └─ Developed content strategy and market insights")
    print("\n✓ Agent 2: Content Writer")
    print("  └─ Created high-quality, engaging blog content")
    print("\n✓ Agent 3: SEO Specialist")
    print("  └─ Optimized content for search engines")
    print("\n✓ Agent 4: Social Media Manager")
    print("  └─ Repurposed content for social platforms")
    print("\n" + "="*70)


if __name__ == "__main__":
    main()
