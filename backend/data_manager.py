import json
import os

class DataManager:
    def __init__(self, jobs_path='data/jobs.json'):
        self.jobs_path = jobs_path
        self.jobs = []
        self.load_jobs()

    def load_jobs(self):
        if os.path.exists(self.jobs_path):
            with open(self.jobs_path, 'r') as f:
                self.jobs = json.load(f)
        else:
            self.jobs = []

    def search_jobs(self, query):
        """
        Simple keyword-based entity extraction and filtering.
        """
        query = query.lower()
        results = []
        
        # Keywords for matching
        # In a real scenario, you might use Spacy or complex regex
        # For this project, we'll check for location and title keywords
        
        for job in self.jobs:
            # Match title, location, or skills
            title_match = job['title'].lower() in query or any(word in query for word in job['title'].lower().split())
            location_match = job['location'].lower() in query
            skills_match = any(skill.lower() in query for skill in job['skills'])
            
            if title_match or location_match or skills_match:
                results.append(job)
        
        # If no specific match, return all (or top 5)
        if not results and "job" in query:
            return self.jobs[:5]
            
        return results[:10] # Limit to top 10 results

if __name__ == "__main__":
    dm = DataManager(jobs_path='data/jobs.json')
    print(f"Jobs in Pune: {len(dm.search_jobs('jobs in Pune'))}")
    print(f"Jobs in Bangalore: {len(dm.search_jobs('jobs in Bangalore'))}")
