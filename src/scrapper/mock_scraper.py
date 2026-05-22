"""
Mock OSINT Scraper - For reliable demonstration
Returns realistic data without calling Instagram
"""

import random
from datetime import datetime

class MockScraper:
    def get_profile_data(self, url_or_username):
        username = self._extract_username(url_or_username)
        
        # Generate realistic mock data based on username pattern
        is_suspicious = any(x in username.lower() for x in ['user', '123', 'bot', 'spam'])
        
        if is_suspicious: 
            # Fake account pattern
            data = {
                'username': username,
                'followers': random.randint(0, 100),
                'following': random.randint(500, 5000),
                'posts': random.randint(0, 10),
                'has_profile_pic': random.choice([0, 0, 0, 1]),
                'bio_length': random.randint(0, 20),
                'has_external_url': 0,
                'is_private': 0,
                'is_verified': 0,
                'follower_ratio': round(random.uniform(0, 0.1), 3),
                'is_mock': True,
                'timestamp': datetime.now().isoformat()
            }
        else:
            # Real account pattern
            data = {
                'username': username,
                'followers': random.randint(10000, 1000000),
                'following': random.randint(100, 1000),
                'posts': random.randint(100, 5000),
                'has_profile_pic': 1,
                'bio_length': random.randint(40, 150),
                'has_external_url': 1,
                'is_private': 0,
                'is_verified': random.choice([0, 0, 0, 1]),
                'follower_ratio': round(random.uniform(0.5, 5), 3),
                'is_mock': True,
                'timestamp': datetime.now().isoformat()
            }
        
        print(f"🕵️ [MOCK] OSINT Collection: @{username}")
        return data
    
    def _extract_username(self, url_or_username):
        if 'instagram.com' in url_or_username:
            parts = url_or_username.split('/')
            for part in parts:
                if part and part not in ['https:', 'http:', '', 'instagram.com', 'www']:
                    return part
        return url_or_username.strip('@') 