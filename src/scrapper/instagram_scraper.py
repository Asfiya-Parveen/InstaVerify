"""
OSINT Module - Collects live Instagram data
Uses saved session to avoid rate limits
"""

import instaloader
import time
import random
import os
from datetime import datetime

class InstagramScraper:
    def __init__(self):
        """Initialize the scraper with session"""
        self.loader = instaloader.Instaloader()
        
        # Try to load saved session (from cookies method)
        session_file = "instagram_session"
        if os.path.exists(session_file):
            try:
                self.loader.load_session_from_file(session_file)
                print("✅ Loaded Instagram session - ready to scrape!")
            except Exception as e:
                print(f"⚠️ Could not load session: {e}")
        else:
            print("⚠️ No session file found. Run create_session_from_cookies.py first")
        
        print("🕵️ OSINT Engine Initialized")
    
    def extract_username(self, url_or_username):
        """Extract username from URL or return as-is"""
        if 'instagram.com' in url_or_username:
            parts = url_or_username.split('/')
            for part in parts:
                if part and part not in ['https:', 'http:', '', 'instagram.com', 'www']:
                    return part
        return url_or_username.strip('@')
    
    def get_live_profile_data(self, url_or_username):
        """
        OSINT Collection: Scrapes LIVE Instagram profile data
        """
        username = self.extract_username(url_or_username)
        print(f"🕵️ OSINT Collection: Analyzing @{username}")
        
        # Add delay to avoid rate limiting
        delay=random.uniform(10,15)
        print(f"⏳ Waiting {delay:.1f} seconds before next request...")
        time.sleep(delay)
        
        
        try:
            profile = instaloader.Profile.from_username(self.loader.context, username)
            
            data = {
                'username': username,
                'full_name': profile.full_name,
                'followers': profile.followers,
                'following': profile.followees,
                'posts': profile.mediacount,
                'has_profile_pic': 1 if profile.profile_pic_url else 0,
                'bio_length': len(profile.biography) if profile.biography else 0,
                'has_external_url': 1 if profile.external_url else 0,
                'is_private': 1 if profile.is_private else 0,
                'is_verified': 1 if profile.is_verified else 0,
                'username_length': len(username),
                'username_has_numbers': 1 if any(c.isdigit() for c in username) else 0,
                'timestamp': datetime.now().isoformat()
            }
            
            if data['following'] > 0:
                data['follower_ratio'] = round(data['followers'] / data['following'], 3)
            else:
                data['follower_ratio'] = data['followers']
            
            print(f"✅ OSINT Collection Complete for @{username}")
            return data
            
        except instaloader.exceptions.ProfileNotExistsException:
            print(f"❌ Profile '{username}' does not exist")
            return None
        except Exception as e:
            print(f"❌ OSINT Collection Failed: {e}")
            return None
    
    def test_scraper(self):
        """Test with a sample profile"""
        test_url = "instagram"
        print("\n🧪 Testing OSINT Collection...")
        data = self.get_live_profile_data(test_url)
        
        if data:
            print(f"\n📊 OSINT Data Collected:")
            for key, value in data.items():
                print(f"   {key}: {value}")
        else:
            print("\n⚠️ Test failed. Instagram may be rate limiting.")

if __name__ == "__main__":
    scraper = InstagramScraper()
    scraper.test_scraper()