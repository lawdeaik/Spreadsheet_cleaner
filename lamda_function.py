from flask import Flask, request, jsonify
import pandas as pd
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Spreadsheet Cleaner API is running!", 200

@app.route('/process', methods=['POST'])
def process_file():
    try:
        data = request.get_json()
        placeholder = data.get("placeholder", "N/A")

        # Simulated spreadsheet cleaning
        df = pd.DataFrame({
            "Name": [" Alice ", "Bob", "Charlie"],
            "Date": ["2023-11-25", None, "2023/11/26"],
            "Sales": ["100.0", None, "200"]
        })
        df = df.drop_duplicates()
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        df = df.fillna(placeholder)

        return jsonify({"status": "success", "cleaned_data": df.to_dict()}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))  # Use Render's $PORT or fallback to 5000
    app.run(host="0.0.0.0", port=port)
