"""
FatSecret API to Notion Database Integration

This script fetches food information from FatSecret API and sends it to a Notion database.
"""

import os
from dotenv import load_dotenv
from fatsecret import Fatsecret
from notion_client import Client

# Load environment variables from .env file
load_dotenv()

class FatSecretNotionIntegration:
    """Class to handle FatSecret API calls and Notion database updates."""
    
    def __init__(self):
        """Initialize FatSecret and Notion clients."""
        # FatSecret credentials
        self.fs_consumer_key = os.getenv('FATSECRET_CONSUMER_KEY')
        self.fs_consumer_secret = os.getenv('FATSECRET_CONSUMER_SECRET')
        
        # Notion credentials
        self.notion_token = os.getenv('NOTION_TOKEN')
        self.notion_database_id = os.getenv('NOTION_DATABASE_ID')
        
        # Validate credentials
        if not all([self.fs_consumer_key, self.fs_consumer_secret]):
            raise ValueError("FatSecret credentials not found in environment variables")
        
        if not self.notion_token:
            raise ValueError("Notion token not found in environment variables")
        
        if not self.notion_database_id:
            raise ValueError("Notion database ID not found in environment variables")
        
        # Initialize clients
        self.fatsecret = Fatsecret(self.fs_consumer_key, self.fs_consumer_secret)
        self.notion = Client(auth=self.notion_token)
    
    def search_foods(self, query, max_results=10):
        """
        Search for foods in FatSecret API.
        
        Args:
            query (str): Food search query
            max_results (int): Maximum number of results to return
        
        Returns:
            dict: Search results from FatSecret API
        """
        try:
            results = self.fatsecret.foods_search(
                query=query,
                max_results=max_results
            )
            return results
        except Exception as e:
            print(f"Error searching foods in FatSecret: {e}")
            return {}
    
    def get_food_details(self, food_id):
        """
        Get detailed nutritional information for a specific food.
        
        Args:
            food_id (str): FatSecret food ID
        
        Returns:
            dict: Food details with nutritional information
        """
        try:
            food_info = self.fatsecret.food_get(food_id=food_id)
            return food_info
        except Exception as e:
            print(f"Error getting food details from FatSecret: {e}")
            return {}
    
    def parse_nutrition_info(self, food_info):
        """
        Parse nutritional information from FatSecret food data.
        
        Args:
            food_info (dict): Food information from FatSecret
        
        Returns:
            dict: Parsed nutritional information
        """
        nutrition = {}
        
        if 'food' in food_info and 'servings' in food_info['food']:
            # Get the first serving (usually the standard 100g or generic serving)
            serving = food_info['food']['servings']['serving'][0]
            
            # Extract nutritional values
            nutrition = {
                'calories': serving.get('calories', 0),
                'carbohydrate': serving.get('carbohydrate', 0),
                'protein': serving.get('protein', 0),
                'fat': serving.get('fat', 0),
                'fiber': serving.get('fiber', 0),
                'sugar': serving.get('sugar', 0),
                'sodium': serving.get('sodium', 0),
            }
        
        return nutrition
    
    def create_notion_page(self, food_name, nutrition_info):
        """
        Create a page in Notion database with food information.
        
        Args:
            food_name (str): Name of the food
            nutrition_info (dict): Nutritional information
        """
        try:
            # Prepare properties for Notion page
            properties = {
                "Name": {
                    "title": [{"text": {"content": food_name}}]
                }
            }
            
            # Add nutritional properties if available
            if nutrition_info:
                properties.update({
                    "Calories": {"number": int(nutrition_info.get('calories', 0))},
                    "Protein (g)": {"number": float(nutrition_info.get('protein', 0))},
                    "Carbs (g)": {"number": float(nutrition_info.get('carbohydrate', 0))},
                    "Fat (g)": {"number": float(nutrition_info.get('fat', 0))},
                })
                
                # Optional nutritional fields
                if 'fiber' in nutrition_info and nutrition_info['fiber']:
                    properties["Fiber (g)"] = {"number": float(nutrition_info.get('fiber', 0))}
                
                if 'sugar' in nutrition_info and nutrition_info['sugar']:
                    properties["Sugar (g)"] = {"number": float(nutrition_info.get('sugar', 0))}
            
            # Create page in Notion
            self.notion.pages.create(
                parent={"database_id": self.notion_database_id},
                properties=properties
            )
            
            print(f"✓ Added {food_name} to Notion database")
            
        except Exception as e:
            print(f"Error creating Notion page for {food_name}: {e}")
    
    def search_and_add_to_notion(self, query, max_results=5):
        """
        Search for foods and add them to Notion database.
        
        Args:
            query (str): Food search query
            max_results (int): Maximum number of foods to add
        """
        print(f"\n🔍 Searching for '{query}' in FatSecret...")
        
        # Search for foods
        search_results = self.search_foods(query, max_results=max_results)
        
        if not search_results or 'foods' not in search_results:
            print("No foods found for this query.")
            return
        
        food_list = search_results['foods'].get('food', [])
        
        if not isinstance(food_list, list):
            food_list = [food_list]
        
        print(f"Found {len(food_list)} food(s)\n")
        
        # Process each food
        for food in food_list[:max_results]:
            food_id = food.get('food_id')
            food_name = food.get('food_name', 'Unknown')
            
            print(f"Processing: {food_name} (ID: {food_id})...")
            
            # Get detailed nutritional information
            food_details = self.get_food_details(food_id)
            
            # Parse nutrition info
            nutrition_info = self.parse_nutrition_info(food_details)
            
            # Add to Notion
            self.create_notion_page(food_name, nutrition_info)
        
        print(f"\n✅ Added {min(len(food_list), max_results)} food(s) to Notion database")


def main():
    """Main function to run the integration."""
    print("=" * 60)
    print("FatSecret to Notion Integration")
    print("=" * 60)
    
    try:
        # Initialize integration
        integration = FatSecretNotionIntegration()
        
        # Example: Search and add foods to Notion
        # You can modify these queries as needed
        searches = [
            "apple",
            "chicken breast",
            "brown rice",
        ]
        
        for search_query in searches:
            integration.search_and_add_to_notion(search_query, max_results=3)
            print()  # Add spacing between searches
        
        print("=" * 60)
        print("Integration complete!")
        print("=" * 60)
        
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\nPlease ensure you have set up the required environment variables.")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()

