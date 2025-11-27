# FatSecret API to Notion Integration

This Python script integrates the FatSecret API with a Notion database to automatically fetch food information and nutritional data.

## Features

- 🔍 Search for foods using the FatSecret API
- 📊 Retrieve detailed nutritional information
- 📝 Automatically add food data to your Notion database
- 🔐 Secure credential management using environment variables

## Prerequisites

Before using this script, you'll need:

1. **FatSecret API Credentials**:
   - Register at [FatSecret Platform](https://platform.fatsecret.com/api/)
   - Obtain your Consumer Key and Consumer Secret

2. **Notion Integration**:
   - Create an integration at [Notion Integrations](https://www.notion.so/my-integrations)
   - Create a Notion database with the following properties:
     - **Name** (Title)
     - **Calories** (Number)
     - **Protein (g)** (Number)
     - **Carbs (g)** (Number)
     - **Fat (g)** (Number)
     - **Fiber (g)** (Number, optional)
     - **Sugar (g)** (Number, optional)
   - Share your database with the integration
   - Get the database ID from the database URL

## Installation

1. Clone this repository or download the files.

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file based on the `env.example` template:
   ```bash
   cp env.example .env
   ```

4. Edit the `.env` file and add your credentials:
   ```
   FATSECRET_CONSUMER_KEY=your_actual_consumer_key
   FATSECRET_CONSUMER_SECRET=your_actual_consumer_secret
   NOTION_TOKEN=your_actual_notion_token
   NOTION_DATABASE_ID=your_actual_database_id
   ```

## Usage

Run the script:
```bash
python fatsecret_notion.py
```

The script will:
1. Search for example foods (apple, chicken breast, brown rice)
2. Retrieve their nutritional information
3. Add them to your Notion database

### Customizing the Search

Edit the `main()` function in `fatsecret_notion.py` to search for different foods:

```python
searches = [
    "avocado",
    "salmon",
    "quinoa",
    # Add your own food searches here
]
```

## How to Get Notion Database ID

1. Open your Notion database in a web browser
2. Look at the URL - it should look like:
   ```
   https://www.notion.so/YOUR_WORKSPACE/DATABASE_ID?v=...
   ```
3. The database ID is the long string after your workspace name and before the `?v=`
4. It typically has hyphens - make sure to include all of them

## Project Structure

```
fatsecret_api/
├── fatsecret_notion.py    # Main Python script
├── requirements.txt       # Python dependencies
├── env.example           # Template for environment variables
├── .env                  # Your actual credentials (not in git)
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## API Documentation

- [FatSecret API Documentation](https://platform.fatsecret.com/api/Default.aspx?screen=rapiref)
- [Notion API Documentation](https://developers.notion.com/)

## Troubleshooting

### Common Issues

1. **"FatSecret credentials not found"**
   - Make sure your `.env` file exists and contains the correct credentials
   - Check that the file is in the same directory as the script

2. **"Notion database ID not found"**
   - Verify you've copied the complete database ID from the URL
   - Make sure the integration has access to the database

3. **"Property names don't match"**
   - Ensure your Notion database has the exact property names:
     - Name, Calories, Protein (g), Carbs (g), Fat (g)
   - Or modify the property names in the `create_notion_page()` method

4. **Rate Limiting**
   - Both APIs have rate limits
   - If you encounter errors, try reducing the `max_results` parameter

## Security Notes

- Never commit your `.env` file to version control
- Keep your API credentials secure
- The `.gitignore` file is configured to exclude `.env`

## License

This project is provided as-is for educational and personal use.

