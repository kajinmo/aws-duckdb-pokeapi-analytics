import os
from dotenv import load_dotenv
from src.analytics.duckdb_client import PokeAnalytics

# Load environment variables from .env file (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY)
# This is ONLY necessary for local testing. On EC2, DuckDB reads from the Instance Profile.
load_dotenv()

# The bucket name from our Terraform outputs
BUCKET_NAME = "pokedata-tf-bronze-layer"

def main():
    print(f"Connecting to DuckDB and configuring S3 access for bucket {BUCKET_NAME}...")
    analytics = PokeAnalytics(bucket_name=BUCKET_NAME)
    
    print("\n--- Base Stats ---")
    try:
        stats = analytics.get_pokemon_base_stats()
        print(stats)
    except Exception as e:
        print(f"Error fetching stats: {e}")

    print("\n--- Type Distribution ---")
    try:
        types = analytics.get_type_distribution()
        print(types)
    except Exception as e:
        print(f"Error fetching types: {e}")

if __name__ == "__main__":
    main()
