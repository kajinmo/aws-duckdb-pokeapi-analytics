import sys
import os

# Add the 'deps' directory to the Python path so Lambda can find the packaged 'requests' library
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'deps'))

import json
import requests
import boto3
from datetime import datetime

# Environment variables from Lambda
BUCKET_NAME = os.environ.get("BUCKET_NAME")

s3_client = boto3.client('s3')

def handler(event, context):
    """
    AWS Lambda Handler.
    Expects event: {"pokemon": "pikachu"}
    """
    pokemon_name = event.get('pokemon')
    if not pokemon_name:
        return {
            'statusCode': 400,
            'body': json.dumps('Error: "pokemon" name not provided in the event payload.')
        }
    
    pokemon_name = pokemon_name.lower().strip()
    api_url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    
    try:
        # Fetching data using the requested 'requests' library
        response = requests.get(api_url, headers={'User-Agent': 'Mozilla/5.0'})
        
        if response.status_code == 404:
            return {
                'statusCode': 404,
                'body': json.dumps(f"Pokemon {pokemon_name} not found in PokeAPI.")
            }
            
        response.raise_for_status()
        data = response.json()
            
        # Add metadata for our lakehouse
        data['_ingested_at'] = datetime.utcnow().isoformat()
        
        # Save to Bronze Layer (S3)
        s3_key = f"raw/pokemon/{pokemon_name}.json"
        
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Body=json.dumps(data),
            ContentType='application/json'
        )
        
        return {
            'statusCode': 200,
            'body': json.dumps(f"Successfully ingested {pokemon_name} to {s3_key}")
        }
        
    except requests.exceptions.RequestException as e:
        print(f"HTTP Error for {pokemon_name}: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps(f"HTTP Error: {str(e)}")
        }
    except Exception as e:
        print(f"Error ingesting {pokemon_name}: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps(f"Internal Error: {str(e)}")
        }
