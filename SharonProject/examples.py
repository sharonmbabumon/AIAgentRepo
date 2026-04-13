"""
Example: Running the Content Marketing Automation
This script shows how to use the framework with the default example
"""

# EXAMPLE 1: Default Usage
# ========================
if __name__ == "__main__":
    from src.main import run_content_marketing_automation
    
    # Default example: Tech content for business leaders
    result = run_content_marketing_automation(
        topic="Artificial Intelligence in Business",
        target_audience="Business leaders and executives interested in AI adoption"
    )


# EXAMPLE 2: Custom Topic
# =======================
"""
def custom_example():
    from src.main import run_content_marketing_automation
    
    result = run_content_marketing_automation(
        topic="Remote Work Best Practices",
        target_audience="HR professionals and team managers"
    )

# Call it:
# custom_example()
"""


# EXAMPLE 3: Batch Processing Multiple Topics
# =============================================
"""
def batch_content_generation():
    from src.main import run_content_marketing_automation
    import json
    from datetime import datetime
    
    topics = [
        {
            "topic": "Machine Learning Basics",
            "audience": "Software developers"
        },
        {
            "topic": "Cloud Security",
            "audience": "IT security professionals"
        },
        {
            "topic": "Digital Transformation",
            "audience": "Enterprise executives"
        }
    ]
    
    results = []
    
    for item in topics:
        print(f"\nProcessing: {item['topic']}")
        result = run_content_marketing_automation(
            topic=item['topic'],
            target_audience=item['audience']
        )
        results.append({
            "topic": item['topic'],
            "audience": item['audience'],
            "result": str(result),
            "timestamp": datetime.now().isoformat()
        })
    
    # Save batch results
    with open("outputs/batch_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    return results

# Call it:
# batch_content_generation()
"""


# EXAMPLE 4: Advanced - Custom Agent Configuration
# ==================================================
"""
def advanced_example_custom_agents():
    from crewai import Crew, Process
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
    from src.main import get_ollama_llm
    
    # Your custom config
    topic = "Emerging Technologies"
    audience = "Tech enthusiasts and developers"
    
    # Get LLM
    llm = get_ollama_llm()
    
    # Create agents with custom configuration
    strategist = create_strategist_agent(llm)
    writer = create_writer_agent(llm)
    seo_specialist = create_seo_agent(llm)
    social_media_manager = create_social_media_agent(llm)
    
    # Create tasks
    task1 = create_content_strategy_task(strategist, topic, audience)
    task2 = create_content_writing_task(writer, "insights", topic)
    task3 = create_seo_optimization_task(seo_specialist, "content", topic)
    task4 = create_social_media_task(social_media_manager, "optimized", topic)
    
    # Create crew
    crew = Crew(
        agents=[strategist, writer, seo_specialist, social_media_manager],
        tasks=[task1, task2, task3, task4],
        process=Process.SEQUENTIAL,
        verbose=True
    )
    
    # Execute
    result = crew.kickoff()
    return result

# Call it:
# advanced_example_custom_agents()
"""


# EXAMPLE 5: Performance Monitoring
# ===================================
"""
def monitored_execution():
    import time
    from src.main import run_content_marketing_automation
    
    topic = "Blockchain Technology"
    audience = "Financial institutions"
    
    start_time = time.time()
    
    result = run_content_marketing_automation(topic, audience)
    
    elapsed_time = time.time() - start_time
    
    print(f"\n📊 Performance Metrics:")
    print(f"Total execution time: {elapsed_time:.2f} seconds")
    print(f"Time per agent (avg): {elapsed_time/4:.2f} seconds")
    
    return {
        "result": result,
        "execution_time": elapsed_time,
        "performance": "good" if elapsed_time < 300 else "slow"
    }

# Call it:
# monitored_execution()
"""


# EXAMPLE 6: Error Handling & Retries
# ====================================
"""
def robust_execution():
    import time
    from src.main import run_content_marketing_automation
    
    topic = "Quantum Computing"
    audience = "Research scientists"
    
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            result = run_content_marketing_automation(topic, audience)
            print("✅ Execution succeeded!")
            return result
        except Exception as e:
            retry_count += 1
            print(f"❌ Attempt {retry_count} failed: {e}")
            
            if retry_count < max_retries:
                wait_time = 2 ** retry_count  # Exponential backoff
                print(f"⏳ Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                print("❌ All retry attempts failed")
                raise

# Call it:
# robust_execution()
"""

print("✅ Examples file loaded successfully!")
print("\nAvailable examples:")
print("1. Default usage - Run main.py directly")
print("2. Custom topic - See EXAMPLE 2 code")
print("3. Batch processing - See EXAMPLE 3 code")
print("4. Custom agents - See EXAMPLE 4 code")
print("5. Performance monitoring - See EXAMPLE 5 code")
print("6. Error handling - See EXAMPLE 6 code")
