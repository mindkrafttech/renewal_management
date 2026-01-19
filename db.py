# db.py
import os
from supabase import create_client, Client
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.url = os.getenv("SUPABASE_URL")
        self.key = os.getenv("SUPABASE_KEY")
        
        if not self.url or not self.key:
            raise ValueError("Supabase URL or Key not found in environment variables")
            
        self.client: Client = create_client(self.url, self.key)
        logger.info("Supabase client initialized")

    def login(self, username: str, password: str) -> dict | None:
        """Simple admin login - returns admin data or None"""
        try:
            response = self.client.table("admins") \
                .select("*") \
                .eq("username", username) \
                .execute()
                
            if not response.data:
                return None
                
            admin = response.data[0]
            import bcrypt
            if bcrypt.checkpw(password.encode('utf-8'), admin["password_hash"].encode('utf-8')):
                return admin
            return None
        except Exception as e:
            logger.error(f"Login error: {e}")
            return None

    def get_all_renewals(self, admin_id: int) -> list:
        try:
            response = self.client.table("renewals") \
                .select("*") \
                .eq("admin_id", admin_id) \
                .order("renewal_date") \
                .execute()
            return response.data
        except Exception as e:
            logger.error(f"Error fetching renewals: {e}")
            return []

    def add_renewal(self, data: dict) -> bool:
        try:
            response = self.client.table("renewals").insert(data).execute()
            return bool(response.data)
        except Exception as e:
            logger.error(f"Error adding renewal: {e}")
            return False

    def update_renewal(self, renewal_id: int, data: dict) -> bool:
        try:
            response = self.client.table("renewals") \
                .update(data) \
                .eq("id", renewal_id) \
                .execute()
            return bool(response.data)
        except Exception as e:
            logger.error(f"Error updating renewal: {e}")
            return False

    def delete_renewal(self, renewal_id: int) -> bool:
        try:
            response = self.client.table("renewals") \
                .delete() \
                .eq("id", renewal_id) \
                .execute()
            return bool(response.count)
        except Exception as e:
            logger.error(f"Error deleting renewal: {e}")
            return False

    # We'll add license check later

# For testing
if __name__ == "__main__":
    db = Database()
    print("Database connection OK")