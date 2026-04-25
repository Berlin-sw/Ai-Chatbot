import json
import random

roles = [
    "Software Engineer", "Frontend Developer", "Backend Developer", "Full Stack Developer",
    "Data Scientist", "Machine Learning Engineer", "DevOps Engineer", "Cloud Architect",
    "QA Automation Engineer", "Mobile App Developer", "UI/UX Designer", "Product Manager",
    "Data Analyst", "Cybersecurity Analyst", "System Administrator", "Technical Architect",
    "Blockchain Developer", "Embedded Systems Engineer", "Java Developer", "Python Developer",
    "React Developer", "Node.js Developer", "Angular Developer", "PHP Developer"
]

locations = [
    "Pune", "Bangalore", "Mumbai", "Delhi", "Hyderabad", "Chennai", 
    "Ahmedabad", "Kolkata", "Gurgaon", "Noida", "Remote", "Indore", "Jaipur"
]

companies = [
    "Tech Giants", "Innovate Labs", "Cloud Nine", "Data Sphere", "Web Solutions",
    "NextGen Systems", "Future Soft", "Global Tech", "Alpha Corp", "Pinnacle IT",
    "Swift Logic", "Zenith Apps", "Core Dynamics", "Vantage Point", "Skyline Tech",
    "Logic Gate", "Pixel Perfect", "Byte Master", "Coders Hub", "Tech Synergy"
]

skills_pool = [
    "Python", "Java", "JavaScript", "React", "Angular", "Vue", "Node.js", "Express",
    "Django", "Flask", "Spring Boot", "SQL", "MongoDB", "PostgreSQL", "AWS", "Azure",
    "Docker", "Kubernetes", "Git", "C++", "C#", "Go", "Rust", "Swift", "Kotlin",
    "Flutter", "TensorFlow", "PyTorch", "Pandas", "Spark", "Hadoop", "Tableau"
]

jobs = []
for i in range(1, 126):
    role = random.choice(roles)
    location = random.choice(locations)
    company = random.choice(companies)
    skills = random.sample(skills_pool, random.randint(3, 5))
    
    job = {
        "id": i,
        "title": role,
        "company": company,
        "location": location,
        "skills": skills,
        "description": f"Exciting opportunity for a {role} at {company} in {location}. Join our dynamic team to work on cutting-edge projects involving {', '.join(skills[:2])}."
    }
    jobs.append(job)

with open('data/jobs.json', 'w') as f:
    json.dump(jobs, f, indent=2)

print(f"Generated {len(jobs)} jobs in backend/data/jobs.json")
