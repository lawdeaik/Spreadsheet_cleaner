from flask import Flask, request, jsonify
import pandas as pd

# Initialize the Flask app
app = Flask(__name__)

# Test endpoint to confirm the app is running
@app.route('/')
def home():
    print("Home route accessed")  # Debug statement
    return "Spreadsheet Cleaner API is running!", 200

# Endpoint for cleaning spreadsheets
@app.route('/process', methods=['POST'])
def process_file():
    try:
        print("Received a POST request to /process")  # Debug statement

        # Get request data
        data = request.get_json()
        placeholder = data.get("placeholder", "N/A")  # Default placeholder if not provided
        print(f"Placeholder value: {placeholder}")  # Debug statement

        # Simulated spreadsheet data (Replace with actual file handling logic later)
        df = pd.DataFrame({
            "Name": [" Alice ", "Bob", "Charlie"],
            "Date": ["2023-11-25", None, "2023/11/26"],
            "Sales": ["100.0", None, "200"]
        })
        print("Initial DataFrame created:\n", df)  # Debug statement

        # Perform cleaning
        df = df.drop_duplicates()
        print("Duplicates dropped:\n", df)  # Debug statement

        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        print("Whitespace stripped from string columns:\n", df)  # Debug statement

        df = df.fillna(placeholder)
        print("Missing values replaced with placeholder:\n", df)  # Debug statement

        # Convert cleaned data to a dictionary and send it as a JSON response
        response = {"status": "success", "cleaned_data": df.to_dict()}
        print("DataFrame cleaned successfully. Response ready.")  # Debug statement
        return jsonify(response), 200

    except Exception as e:
        print(f"Error during processing: {e}")  # Debug statement
        return jsonify({"status": "error", "message": str(e)}), 500

# Run the Flask app
if __name__ == '__main__':
    print("Starting Flask app...")  # Debug statement
    app.run(host='0.0.0.0', port=5001)
