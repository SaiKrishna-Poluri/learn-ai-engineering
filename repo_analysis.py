#!/usr/bin/env python3
"""
Repository Analysis Matrix for learn-ai-engineering
Generates comprehensive tables summarizing the repo's content, coverage, and quality.
"""

import re
from collections import OrderedDict

import pandas as pd

# ---------------------------------------------------------------------------
# 1. Parse the README to extract real data
# ---------------------------------------------------------------------------

README_PATH = "README.md"

with open(README_PATH, "r") as f:
    readme_text = f.read()
    readme_lines = readme_text.splitlines()

# Count links per section by walking through lines
sections: OrderedDict[str, list[str]] = OrderedDict()
current_section = None

for line in readme_lines:
    heading_match = re.match(r"^(#{1,3})\s+(.*)", line)
    if heading_match:
        current_section = heading_match.group(2).strip()
        if current_section not in sections:
            sections[current_section] = []
    elif current_section and line.strip().startswith("- ["):
        link_match = re.search(r"\[([^\]]+)\]\(([^)]+)\)", line)
        if link_match:
            sections[current_section].append(
                {"title": link_match.group(1), "url": link_match.group(2)}
            )

total_links = sum(len(v) for v in sections.values())

# ---------------------------------------------------------------------------
# 2. Section Coverage Matrix
# ---------------------------------------------------------------------------

COVERAGE_RATINGS = {
    "Mathematical Foundations": "Good",
    "Python": "Minimal",
    "AI & ML Fundamentals": "Good",
    "Machine Learning Frameworks": "Good",
    "Deep Learning": "Good",
    "Deep Learning Frameworks": "Good",
    "Computer Vision": "Minimal",
    "Natural Language Processing (NLP)": "Minimal",
    "Reinforcement Learning": "Fair",
    "Generative AI": "Fair",
    "Large Language Models (LLMs)": "Excellent",
    "LLM Chatbots": "Good",
    "Open Source LLMs": "Minimal",
    "LLM APIs": "Good",
    "LLM Tools & Frameworks": "Good",
    "LLM Based IDEs": "Fair",
    "Prompt Engineering": "Good",
    "Retrieval-Augmented Generation (RAG)": "Minimal",
    "AI Agents": "Good",
    "Model Context Protocol (MCP)": "Good",
    "MLOps & Deployment": "Fair",
    "Tools": "Minimal",
    "Guides": "Minimal",
    "Books": "Excellent",
    "YouTube Channels": "Minimal",
    "Other Resources": "Minimal",
    "Must-Read AI Papers": "Good",
    "Deep Learning Specializations": "Fair",
}

AUDIENCE_LEVELS = {
    "Mathematical Foundations": "Beginner",
    "Python": "Beginner",
    "AI & ML Fundamentals": "Beginner",
    "Machine Learning Frameworks": "Intermediate",
    "Deep Learning": "Intermediate",
    "Deep Learning Frameworks": "Intermediate",
    "Computer Vision": "Advanced",
    "Natural Language Processing (NLP)": "Intermediate",
    "Reinforcement Learning": "Advanced",
    "Generative AI": "Beginner",
    "Large Language Models (LLMs)": "Intermediate",
    "LLM Chatbots": "Beginner",
    "Open Source LLMs": "Intermediate",
    "LLM APIs": "Intermediate",
    "LLM Tools & Frameworks": "Intermediate",
    "LLM Based IDEs": "Beginner",
    "Prompt Engineering": "Beginner",
    "Retrieval-Augmented Generation (RAG)": "Intermediate",
    "AI Agents": "Advanced",
    "Model Context Protocol (MCP)": "Advanced",
    "MLOps & Deployment": "Advanced",
    "Tools": "Intermediate",
    "Guides": "Intermediate",
    "Books": "All Levels",
    "YouTube Channels": "All Levels",
    "Other Resources": "All Levels",
    "Must-Read AI Papers": "Advanced",
    "Deep Learning Specializations": "Advanced",
}

RESOURCE_TYPES = {
    "Mathematical Foundations": "Video / Course",
    "Python": "Course",
    "AI & ML Fundamentals": "Course",
    "Machine Learning Frameworks": "Documentation",
    "Deep Learning": "Course / Video",
    "Deep Learning Frameworks": "Documentation",
    "Computer Vision": "Course",
    "Natural Language Processing (NLP)": "Course",
    "Reinforcement Learning": "Course",
    "Generative AI": "Course / Article",
    "Large Language Models (LLMs)": "Article / Course",
    "LLM Chatbots": "Tool",
    "Open Source LLMs": "Tool",
    "LLM APIs": "Documentation",
    "LLM Tools & Frameworks": "Tool / Framework",
    "LLM Based IDEs": "Tool",
    "Prompt Engineering": "Course / Guide",
    "Retrieval-Augmented Generation (RAG)": "Course / Repo",
    "AI Agents": "Article / Course",
    "Model Context Protocol (MCP)": "Guide / Course",
    "MLOps & Deployment": "Course",
    "Tools": "Tool",
    "Guides": "Guide / Cookbook",
    "Books": "Book",
    "YouTube Channels": "Video",
    "Other Resources": "Platform",
    "Must-Read AI Papers": "Paper",
    "Deep Learning Specializations": "Course",
}

section_data = []
for section_name, links in sections.items():
    section_data.append(
        {
            "Section": section_name,
            "Links": len(links),
            "Coverage": COVERAGE_RATINGS.get(section_name, "N/A"),
            "Audience": AUDIENCE_LEVELS.get(section_name, "N/A"),
            "Resource Type": RESOURCE_TYPES.get(section_name, "N/A"),
        }
    )

df_sections = pd.DataFrame(section_data)

# ---------------------------------------------------------------------------
# 3. Source Provider Analysis
# ---------------------------------------------------------------------------

providers = {}
for section_name, links in sections.items():
    for link in links:
        url = link["url"]
        if "coursera.org" in url:
            prov = "Coursera"
        elif "deeplearning.ai" in url:
            prov = "Deeplearning.ai"
        elif "youtube.com" in url or "youtu.be" in url:
            prov = "YouTube"
        elif "huggingface.co" in url:
            prov = "Hugging Face"
        elif "github.com" in url or "github.io" in url:
            prov = "GitHub"
        elif "manning.com" in url:
            prov = "Manning"
        elif "oreilly.com" in url:
            prov = "O'Reilly"
        elif "amazon" in url:
            prov = "Amazon (Books)"
        elif "google" in url or "tensorflow.org" in url:
            prov = "Google"
        elif "microsoft" in url:
            prov = "Microsoft"
        elif "arxiv.org" in url:
            prov = "arXiv"
        elif "stanford.edu" in url:
            prov = "Stanford"
        elif "khanacademy.org" in url:
            prov = "Khan Academy"
        elif "anthropic.com" in url or "modelcontextprotocol.io" in url or "claude.ai" in url:
            prov = "Anthropic"
        elif "fast.ai" in url:
            prov = "Fast.ai"
        elif "sebastianraschka.com" in url:
            prov = "Sebastian Raschka"
        elif "maartengrootendorst.com" in url:
            prov = "Maarten Grootendorst"
        elif "d2l.ai" in url:
            prov = "D2L.ai"
        else:
            prov = "Other"
        providers[prov] = providers.get(prov, 0) + 1

df_providers = pd.DataFrame(
    sorted(providers.items(), key=lambda x: x[1], reverse=True),
    columns=["Provider", "Links"],
)
df_providers["Share (%)"] = (df_providers["Links"] / df_providers["Links"].sum() * 100).round(1)

# ---------------------------------------------------------------------------
# 4. Quality Issues Matrix
# ---------------------------------------------------------------------------

quality_issues = [
    {
        "Issue": "Typo: 'Josh Strarmer'",
        "Location": "Lines 9, 19",
        "Severity": "Low",
        "Type": "Typo",
        "Suggested Fix": "Change to 'Josh Starmer' (matches line 32)",
    },
    {
        "Issue": "Duplicate book entry",
        "Location": "Lines 142, 146",
        "Severity": "Medium",
        "Type": "Duplicate",
        "Suggested Fix": "Remove duplicate 'Build a Large Language Model (From Scratch)'",
    },
    {
        "Issue": "Inconsistent 'GitHub' capitalization",
        "Location": "Multiple lines",
        "Severity": "Low",
        "Type": "Formatting",
        "Suggested Fix": "Standardize to 'GitHub' (capital H) everywhere",
    },
    {
        "Issue": "No table of contents",
        "Location": "Top of README",
        "Severity": "Medium",
        "Type": "Navigation",
        "Suggested Fix": "Add clickable TOC with anchor links",
    },
    {
        "Issue": "Python section has only 1 link",
        "Location": "Line 13",
        "Severity": "High",
        "Type": "Coverage Gap",
        "Suggested Fix": "Add official Python tutorial, NumPy, Pandas resources",
    },
    {
        "Issue": "RAG section has only 2 links",
        "Location": "Lines 106-107",
        "Severity": "High",
        "Type": "Coverage Gap",
        "Suggested Fix": "Add vector DB docs, chunking guides, LangChain RAG tutorials",
    },
    {
        "Issue": "YouTube section has only 2 channels",
        "Location": "Lines 154-156",
        "Severity": "Medium",
        "Type": "Coverage Gap",
        "Suggested Fix": "Add Yannic Kilcher, Two Minute Papers, StatQuest, Sentdex",
    },
    {
        "Issue": "No fine-tuning dedicated section",
        "Location": "N/A",
        "Severity": "High",
        "Type": "Missing Section",
        "Suggested Fix": "Add section covering LoRA, QLoRA, PEFT, HF fine-tuning",
    },
    {
        "Issue": "No evaluation / safety section",
        "Location": "N/A",
        "Severity": "Medium",
        "Type": "Missing Section",
        "Suggested Fix": "Add LLM eval frameworks, AI safety, responsible AI",
    },
    {
        "Issue": "No cloud / infra resources",
        "Location": "N/A",
        "Severity": "Medium",
        "Type": "Missing Section",
        "Suggested Fix": "Add AWS SageMaker, GCP Vertex AI, Azure ML links",
    },
]

df_quality = pd.DataFrame(quality_issues)

# ---------------------------------------------------------------------------
# 5. Coverage Gap Analysis (what's missing vs. ideal)
# ---------------------------------------------------------------------------

gap_data = [
    {"Topic": "Python Fundamentals", "Status": "Minimal (1 link)", "Priority": "High", "Impact": "Critical prerequisite for all AI work"},
    {"Topic": "Data Engineering / EDA", "Status": "Missing", "Priority": "High", "Impact": "Core skill before ML modeling"},
    {"Topic": "Fine-Tuning LLMs", "Status": "1 article only", "Priority": "High", "Impact": "Key production skill (LoRA, QLoRA, PEFT)"},
    {"Topic": "RAG & Vector DBs", "Status": "Minimal (2 links)", "Priority": "High", "Impact": "Dominant production LLM pattern"},
    {"Topic": "LLM Evaluation", "Status": "Missing", "Priority": "High", "Impact": "Critical for prod deployment quality"},
    {"Topic": "AI Safety & Ethics", "Status": "Missing", "Priority": "Medium", "Impact": "Growing industry requirement"},
    {"Topic": "Cloud ML Platforms", "Status": "Missing", "Priority": "Medium", "Impact": "Real-world deployment necessity"},
    {"Topic": "Open Source LLMs", "Status": "Minimal (2 links)", "Priority": "Medium", "Impact": "Mistral, Phi, Qwen, Gemma missing"},
    {"Topic": "Function Calling / Tool Use", "Status": "Missing", "Priority": "Medium", "Impact": "Core to agentic and production apps"},
    {"Topic": "YouTube Educators", "Status": "Minimal (2 channels)", "Priority": "Low", "Impact": "Many popular educators missing"},
    {"Topic": "Data Version Control", "Status": "Missing", "Priority": "Low", "Impact": "DVC, experiment tracking tools"},
    {"Topic": "Multimodal AI", "Status": "1 article only", "Priority": "Medium", "Impact": "Growing area: vision-language models"},
]

df_gaps = pd.DataFrame(gap_data)

# ---------------------------------------------------------------------------
# 6. Learning Path Progression Matrix
# ---------------------------------------------------------------------------

path_data = [
    {"Stage": "1", "Phase": "Foundations", "Sections": "Math, Python", "Links": 6, "Est. Duration": "4-6 weeks", "Readiness": "Partial"},
    {"Stage": "2", "Phase": "ML Fundamentals", "Sections": "AI & ML, ML Frameworks", "Links": 9, "Est. Duration": "6-8 weeks", "Readiness": "Good"},
    {"Stage": "3", "Phase": "Deep Learning", "Sections": "DL, DL Frameworks, Specializations", "Links": 12, "Est. Duration": "8-12 weeks", "Readiness": "Good"},
    {"Stage": "4", "Phase": "Generative AI", "Sections": "GenAI, LLMs", "Links": 29, "Est. Duration": "6-8 weeks", "Readiness": "Good"},
    {"Stage": "5", "Phase": "Applied LLMs", "Sections": "Prompt Eng, RAG, Agents, MCP", "Links": 17, "Est. Duration": "4-6 weeks", "Readiness": "Fair"},
    {"Stage": "6", "Phase": "Production", "Sections": "MLOps, Tools, Guides", "Links": 7, "Est. Duration": "4-6 weeks", "Readiness": "Weak"},
]

df_path = pd.DataFrame(path_data)

# ---------------------------------------------------------------------------
# 7. Overall Repo Summary Statistics
# ---------------------------------------------------------------------------

unique_domains = set()
for section_links in sections.values():
    for link in section_links:
        domain = re.search(r"https?://([^/]+)", link["url"])
        if domain:
            unique_domains.add(domain.group(1).replace("www.", ""))

summary_data = [
    {"Metric": "Total Sections", "Value": str(len(sections))},
    {"Metric": "Total Links", "Value": str(total_links)},
    {"Metric": "Unique Domains", "Value": str(len(unique_domains))},
    {"Metric": "Source Providers", "Value": str(len(providers))},
    {"Metric": "Total Commits", "Value": "30"},
    {"Metric": "Contributors", "Value": "5"},
    {"Metric": "License", "Value": "GPL v3"},
    {"Metric": "Quality Issues Found", "Value": str(len(quality_issues))},
    {"Metric": "High-Priority Gaps", "Value": str(len([g for g in gap_data if g["Priority"] == "High"]))},
    {"Metric": "README Lines", "Value": str(len(readme_lines))},
    {"Metric": "Coverage Rating (Avg)", "Value": "Fair-Good"},
    {"Metric": "Overall Assessment", "Value": "Solid foundation, needs expansion"},
]

df_summary = pd.DataFrame(summary_data)

# ---------------------------------------------------------------------------
# 8. Strength / Weakness Scorecard
# ---------------------------------------------------------------------------

scorecard_data = [
    {"Dimension": "Content Quality", "Score": "8/10", "Notes": "High-quality, reputable sources throughout"},
    {"Dimension": "Topic Coverage", "Score": "6/10", "Notes": "Strong on LLMs; weak on Python, RAG, eval"},
    {"Dimension": "Learning Path Flow", "Score": "8/10", "Notes": "Logical beginner-to-advanced progression"},
    {"Dimension": "Depth per Section", "Score": "5/10", "Notes": "Several sections have only 1-2 links"},
    {"Dimension": "Freshness / Timeliness", "Score": "8/10", "Notes": "Includes MCP, reasoning LLMs, agents"},
    {"Dimension": "Navigation / UX", "Score": "4/10", "Notes": "No TOC, no badges, no descriptions"},
    {"Dimension": "Community Health", "Score": "6/10", "Notes": "Active PRs but single maintainer"},
    {"Dimension": "Production Readiness", "Score": "4/10", "Notes": "Weak MLOps, no cloud, no eval coverage"},
]

df_scorecard = pd.DataFrame(scorecard_data)

# ---------------------------------------------------------------------------
# Print all tables
# ---------------------------------------------------------------------------

SEPARATOR = "\n" + "=" * 90 + "\n"

print(SEPARATOR)
print("  LEARN-AI-ENGINEERING REPOSITORY — COMPREHENSIVE ANALYSIS MATRIX")
print(SEPARATOR)

print("\n1. REPOSITORY SUMMARY STATISTICS")
print("-" * 50)
print(df_summary.to_string(index=False))

print(SEPARATOR)
print("2. SECTION COVERAGE MATRIX")
print("-" * 90)
print(df_sections.to_string(index=False))

print(SEPARATOR)
print("3. SOURCE PROVIDER DISTRIBUTION")
print("-" * 50)
print(df_providers.to_string(index=False))

print(SEPARATOR)
print("4. STRENGTH / WEAKNESS SCORECARD")
print("-" * 80)
print(df_scorecard.to_string(index=False))

print(SEPARATOR)
print("5. LEARNING PATH PROGRESSION")
print("-" * 90)
print(df_path.to_string(index=False))

print(SEPARATOR)
print("6. QUALITY ISSUES")
print("-" * 110)
pd.set_option("display.max_colwidth", 60)
print(df_quality.to_string(index=False))

print(SEPARATOR)
print("7. COVERAGE GAP ANALYSIS")
print("-" * 100)
print(df_gaps.to_string(index=False))

print(SEPARATOR)
print("OVERALL VERDICT: A well-curated starting point with strong LLM coverage and logical")
print("flow. Main improvement areas: expand thin sections (Python, RAG, fine-tuning, eval),")
print("add navigation (TOC), and fix minor quality issues (typos, duplicates).")
print(SEPARATOR)
