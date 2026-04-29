import json

def load_and_print_json(file_path):
    """
    Loads a JSON file and prints its contents to the console.
    """
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        print(json.dumps(data, indent=4))
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file '{file_path}'.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
if __name__ == "__main__":
    load_and_print_json("bimsim.bms_data-2.json")