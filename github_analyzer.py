import re
import requests
import google.generativeai as genai
import json
import os
from datetime import datetime

def parse_github_username(url):
    """Extracts GitHub username from a profile URL."""
    url = url.strip()
    if not url:
        return None
    # Remove trailing slash
    if url.endswith("/"):
        url = url[:-1]
    
    # Try to match github.com/username
    match = re.search(r"github\.com/([a-zA-Z0-9-_]+)$", url, re.IGNORECASE)
    if match:
        return match.group(1)
    
    # If the user just entered a username, return it
    if "/" not in url and re.match(r"^[a-zA-Z0-9-_]+$", url):
        return url
        
    return None

def fetch_github_profile(username, token=None):
    """Fetches user profile data, repositories, and recent events from GitHub API."""
    headers = {"User-Agent": "AI-Resume-Analyzer-Suite"}
    if token:
        headers["Authorization"] = f"token {token}"
        
    # 1. Fetch User details
    user_url = f"https://api.github.com/users/{username}"
    user_response = requests.get(user_url, headers=headers)
    
    if user_response.status_code == 404:
        raise ValueError("GitHub username not found.")
    elif user_response.status_code == 403:
        raise PermissionError("GitHub API rate limit exceeded or access forbidden. Provide a Personal Access Token (PAT) to continue.")
    elif user_response.status_code != 200:
        raise Exception(f"Failed to fetch profile: {user_response.reason}")
        
    user_data = user_response.json()
    
    # 2. Fetch Repositories
    repos_url = f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated"
    repos_response = requests.get(repos_url, headers=headers)
    repos_data = repos_response.json() if repos_response.status_code == 200 else []
    
    # 3. Fetch Events (Recent activity)
    events_url = f"https://api.github.com/users/{username}/events?per_page=100"
    events_response = requests.get(events_url, headers=headers)
    events_data = events_response.json() if events_response.status_code == 200 else []
    
    # Aggregate data
    total_stars = 0
    total_forks = 0
    languages = {}
    repos_list = []
    
    for repo in repos_data:
        if repo.get("fork"):
            continue  # Skip forked repos for high quality indicators
            
        stars = repo.get("stargazers_count", 0)
        forks = repo.get("forks_count", 0)
        lang = repo.get("language")
        
        total_stars += stars
        total_forks += forks
        
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
            
        repos_list.append({
            "name": repo.get("name"),
            "description": repo.get("description") or "No description provided",
            "stars": stars,
            "forks": forks,
            "language": lang or "Unknown",
            "updated_at": repo.get("updated_at")
        })
        
    # Get top 5 repos sorted by stars + forks
    top_repos = sorted(repos_list, key=lambda x: (x["stars"], x["forks"]), reverse=True)[:5]
    
    # Sort languages by frequency
    sorted_langs = dict(sorted(languages.items(), key=lambda item: item[1], reverse=True))
    
    # Calculate contribution activity in last 90 days (simple count of recent push/PR events)
    recent_events_count = len(events_data)
    
    return {
        "username": username,
        "name": user_data.get("name") or username,
        "bio": user_data.get("bio") or "No bio provided",
        "public_repos": user_data.get("public_repos", 0),
        "followers": user_data.get("followers", 0),
        "following": user_data.get("following", 0),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": sorted_langs,
        "top_repos": top_repos,
        "recent_events_count": recent_events_count
    }

def analyze_github_profile(profile_data):
    """Sends aggregated GitHub statistics to Gemini AI for score card analysis."""
    # Ensure api_key is configured
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return get_mock_analysis(profile_data, "Gemini API key is not configured in .env file.")
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    username = profile_data["username"]
    bio = profile_data["bio"]
    public_repos = profile_data["public_repos"]
    followers = profile_data["followers"]
    following = profile_data["following"]
    total_stars = profile_data["total_stars"]
    total_forks = profile_data["total_forks"]
    languages_str = ", ".join([f"{k} ({v} repos)" for k, v in profile_data["languages"].items()])
    events_count = profile_data["recent_events_count"]
    
    repos_desc = ""
    for r in profile_data["top_repos"]:
        repos_desc += f"- Repo: {r['name']}, Language: {r['language']}, Stars: {r['stars']}, Forks: {r['forks']}\n  Description: {r['description']}\n"
        
    prompt = f"""
    You are an expert developer relations manager and technical recruiter.
    Analyze the following GitHub profile data for the developer '{username}':
    
    Name: {profile_data['name']}
    Bio: {bio}
    Public Repositories: {public_repos}
    Followers: {followers}
    Following: {following}
    Total Stars (excluding forks): {total_stars}
    Total Forks (excluding forks): {total_forks}
    Languages breakdown: {languages_str}
    Recent activity (last 100 API events count): {events_count}
    
    Top Repositories Info:
    {repos_desc}
    
    Evaluate and score this GitHub profile across 4 criteria (each out of 20-30 points, summing to 100):
    1. Profile Completeness & Bio (out of 20): Assess bio, name, organization, layout.
    2. Project Quality & Complexity (out of 30): Assess top repositories, their descriptions, stars, forks.
    3. Coding Activity & Consistency (out of 25): Assess recent contribution event volume.
    4. Repo Documentation & Best Practices (out of 25): Assess if top repos have clear descriptions, sensible naming.
    
    Generate a JSON response with the following keys:
    - github_score: integer (sum of criteria scores, between 0 and 100)
    - breakdown: dictionary mapping the 4 criteria names to their respective scores
    - strengths: list of strings (strengths of the profile)
    - weaknesses: list of strings (weaknesses or missing best practices)
    - recommendations: list of strings (actionable, concrete steps to improve)
    
    Rules for output:
    - Return ONLY a JSON object.
    - Format as:
    ```json
    {{
       "github_score": 85,
       "breakdown": {{
          "Profile Completeness & Bio": 17,
          "Project Quality & Complexity": 25,
          "Coding Activity & Consistency": 21,
          "Repo Documentation & Best Practices": 22
       }},
       "strengths": ["...", "..."],
       "weaknesses": ["...", "..."],
       "recommendations": ["...", "..."]
    }}
    ```
    Do not add markdown formatting outside of the ```json block. Do not write normal conversational text.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        # Clean potential markdown wrappers
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()
            
        result = json.loads(text)
        return result
    except Exception as e:
        return get_mock_analysis(profile_data, f"Gemini error or JSON parsing error: {str(e)}")

def get_mock_analysis(profile_data, error_reason=""):
    """Generates a default programmatic analysis as a fallback if Gemini fails."""
    # Programmatic heuristic scoring
    bio_score = 15 if len(profile_data["bio"]) > 20 else 10
    
    stars = profile_data["total_stars"]
    if stars > 50:
        quality_score = 28
    elif stars > 10:
        quality_score = 24
    elif stars > 2:
        quality_score = 20
    else:
        quality_score = 15
        
    activity_score = min(25, 10 + int(profile_data["recent_events_count"] * 0.15))
    doc_score = 22 if all(r["description"] != "No description provided" for r in profile_data["top_repos"][:3]) else 16
    
    total = bio_score + quality_score + activity_score + doc_score
    
    strengths = []
    if profile_data["total_stars"] > 10:
        strengths.append(f"Good community engagement with {profile_data['total_stars']} repository stars.")
    if len(profile_data["languages"]) >= 3:
        strengths.append(f"Demonstrates multi-language capability: {', '.join(list(profile_data['languages'].keys())[:3])}.")
    if profile_data["recent_events_count"] > 20:
        strengths.append("Active coding activity detected on public events feed.")
    if not strengths:
        strengths.append("Has setup a public GitHub profile with repos.")
        
    weaknesses = []
    recommendations = []
    
    if len(profile_data["bio"]) < 10 or profile_data["bio"] == "No bio provided":
        weaknesses.append("Profile bio is brief or missing details about key specializations.")
        recommendations.append("Enhance your GitHub profile bio: outline your tech stack, goals, and link to your portfolio.")
        
    for r in profile_data["top_repos"]:
        if r["description"] == "No description provided":
            weaknesses.append(f"Repository '{r['name']}' lacks a description.")
            recommendations.append(f"Add a brief description and target keywords to your repository '{r['name']}'.")
            
    if profile_data["total_stars"] < 5:
        weaknesses.append("Low overall stargazers / forks count on public repositories.")
        recommendations.append("Share your projects on LinkedIn, Dev.to or technical forums to build community engagement and stars.")
        
    if not recommendations:
        recommendations.append("Add custom pinned repositories and write a profile README (create a repo with your username).")
        recommendations.append("Contribute consistently to maintain your contribution streak.")
        
    return {
        "github_score": total,
        "breakdown": {
            "Profile Completeness & Bio": bio_score,
            "Project Quality & Complexity": quality_score,
            "Coding Activity & Consistency": activity_score,
            "Repo Documentation & Best Practices": doc_score
        },
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations,
        "error": error_reason
    }
