# Weather Data Analysis

A beginner-friendly Python project that analyzes daily weather data for Indian cities.

## Technologies
- Python and Pandas for data processing
- Matplotlib and Seaborn for charts
- SQLite for database storage and SQL queries
- Streamlit for the web dashboard

## Project contents
- `data/weather_daily.csv` - original dataset
- `preprocessing.py` - data cleaning and seasonal feature creation
- `database.py` - SQLite database functions
- `queries.sql` - seven example SQL queries
- `app.py` - interactive Streamlit dashboard
- `requirements.txt` - required Python packages

## Step-by-step: Run on Windows with VS Code

1. Extract the ZIP file.
2. Open the `Weather_Data_Analysis` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   `python -m venv .venv`
5. Activate it in PowerShell:
   `.\\.venv\\Scripts\\Activate.ps1`
   If PowerShell blocks activation, run:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   Then activate again.
6. Install packages:
   `python -m pip install -r requirements.txt`
7. Start the dashboard:
   `python -m streamlit run app.py`
8. The browser opens the Weather Data Analysis dashboard. Keep the terminal running while using it.

The app creates `data/cleaned_weather.csv` and `weather_database.db` when it first runs.

## Run preprocessing separately (optional)
`python preprocessing.py`

## Run the SQL queries
Open `weather_database.db` using DB Browser for SQLite, or use Python's sqlite3 package. The queries are in `queries.sql`. The Streamlit app also executes SQL queries and displays their results.

## Cleaning performed
- Removes exact duplicate rows.
- Converts date and numeric fields to suitable types.
- Fills missing numeric values with each column's median.
- Removes rows without a valid date or city.
- Creates year, month, month name and season columns.
- Flags possible outliers with the IQR rule. Outliers are retained because unusual weather can be real.

## Season definitions used
- Winter: December to February
- Summer: March to May
- Monsoon: June to September
- Post-Monsoon: October to November

## Dataset attribution
Weather data by Open-Meteo.com, with ERA5 from the Copernicus Climate Change Service. Dataset source: AkshayKarthick, India Weather and Air Quality dataset on Hugging Face/Kaggle. Check the dataset page for the current license and full attribution requirements.

## Team work division (4 members)
1. Dataset collection and preprocessing.
2. Data analysis and visualizations.
3. SQLite database and SQL queries.
4. Streamlit dashboard, integration and deployment.

All team members should understand the full workflow and be ready to explain their own contribution.
