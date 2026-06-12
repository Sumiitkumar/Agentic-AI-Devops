import os
import json
from crewai import Agent, Task, Crew, LLM

# Ensure the API key is present
if "GEMINI_API_KEY" not in os.environ:
    raise ValueError("Please set your GEMINI_API_KEY environment variable.")

# Configure the Gemini Free Tier Brain
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.1
)

# Define our DevSecOps Engineer Agent
patch_agent = Agent(
    role="Autonomous Security Patching Engineer",
    goal="Read vulnerability reports and accurately rewrite local Dockerfiles to fix security issues.",
    backstory="You are an automated code remediation bot. You read dependency flaws and fix configuration files directly.",
    verbose=True,
    llm=gemini_llm
)

# Load our files to pass to the agent
with open("scan_report.json", "r") as f:
    scan_data = json.load(f)

with open("Dockerfile", "r") as f:
    current_dockerfile = f.read()

# Define the task
patch_task = Task(
    description=(
        f"Analyze this scan data: {json.dumps(scan_data)}.\n"
        f"Look at the current Dockerfile content:\n\n{current_dockerfile}\n\n"
        "Your task is to rewrite the Dockerfile content, updating the vulnerable package versions "
        "to matches the 'fixed_version' mentioned in the scan report. Do not change anything else."
    ),
    expected_output="The complete rewritten Dockerfile code, and absolutely nothing else. Do not wrap it in markdown block quotes.",
    agent=patch_agent,
    output_file="Dockerfile" # This tells CrewAI to overwrite the Dockerfile with the fix!
)

# Run the automation
crew = Crew(agents=[patch_agent], tasks=[patch_task])
print("🤖 Agent is analyzing and patching your local Dockerfile...")
crew.kickoff()
print("✅ Patching complete! Check your Dockerfile to see the upgraded version.")