from fastapi import FastAPI
import json

app = FastAPI(
    title="BMS Data API",
    description="API to load and retrieve BMS sensor data from JSON file",
    version="1.0.0"
)

@app.get("/data", summary="Get BMS Data", description="Loads and returns the BMS sensor data from the JSON file.")
def get_data():
    """
    Loads the JSON file containing BMS sensor data and returns it as a response.
    
    Returns:
        list: A list of sensor data dictionaries.
    """
    try:
        with open("bimsim.bms_data-2.json", 'r') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return {"error": "File 'bimsim.bms_data-2.json' not found."}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON in file."}
    except Exception as e:
        return {"error": str(e)}