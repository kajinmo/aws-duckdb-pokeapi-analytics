import duckdb
import os

class PokeAnalytics:
    def __init__(self, bucket_name: str):
        """
        Initializes DuckDB connection and configures AWS extensions.
        """
        self.bucket_name = bucket_name
        # Use an in-memory database for ultra-fast performance
        self.conn = duckdb.connect(':memory:')
        
        # Install and load required extensions for S3 connectivity
        self.conn.execute("INSTALL httpfs;")
        self.conn.execute("LOAD httpfs;")
        self.conn.execute("INSTALL aws;")
        self.conn.execute("LOAD aws;")
        
        # Load AWS credentials from the environment (local .env) or EC2 instance profile
        self.conn.execute("CALL load_aws_credentials();")

    def get_pokemon_base_stats(self):
        """
        Reads all JSON files directly from S3 and extracts base stats.
        Returns a DuckDB relation object (can be converted to df with .df()).
        """
        query = f"""
            SELECT 
                name,
                height,
                weight,
                base_experience
            FROM read_json_auto('s3://{self.bucket_name}/raw/pokemon/*.json')
        """
        return self.conn.sql(query)

    def get_type_distribution(self):
        """
        Aggregates Pokemon types directly from S3.
        Unnests the types array to count distributions.
        """
        query = f"""
            WITH unnested_types AS (
                SELECT 
                    name,
                    unnest(types).type.name AS type_name
                FROM read_json_auto('s3://{self.bucket_name}/raw/pokemon/*.json')
            )
            SELECT 
                type_name, 
                COUNT(*) as count
            FROM unnested_types
            GROUP BY type_name
            ORDER BY count DESC
        """
        return self.conn.sql(query)
