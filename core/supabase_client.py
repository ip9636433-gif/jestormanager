from dotenv import load_dotenv
from supabase import create_client, Client
import os

load_dotenv()

class SupabaseClient:
    def _init_(self):
        self.url = os.getenv('SUPABASE_URL')
        self.key = os.getenv('SUPABASE_ANON_KEY')
        self.client: Client = create_client(str(self.url), str(self.key))
    
    def get_client(self):
        return self.client