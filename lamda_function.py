import pandas as pd
import json

def lambda_handler(event, context):
    """
    Lambda function to clean a messy spreadsheet.
    """
    try:
        # Extract input parameters from the event
        file_url = event.get('file_url')
        placeholder = event.get('placeholder', "N/A")
        format_columns = event.get('format_columns', None)

        # Example: Simulate downloading the file (Replace this in production)
        input_file = "/tmp/input_spreadsheet.xlsx"
        output_file = "cleaned_spreadsheet.xlsx"

        # Simulated DataFrame
        df = pd.DataFrame({
            "Name": [" Alice ", "Bob", "Charlie", " Alice ", "Eve"],
            "Date": ["2023-11-25", "2023/11/26", None, "2023-11-25 ", "11-27-2023"],
            "Sales": ["100.0", "200.00", None, "100.0 ", "300"]
        })

        # Perform cleaning operations
        df = df.drop_duplicates()
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        df = df.fillna(placeholder)
        if format_columns:
            for col, col_format in format_columns.items():
                if col in df.columns:
                    if col_format == "datetime":
                        df[col] = pd.to_datetime(df[col], errors="coerce")
                    elif col_format == "float":
                        df[col] = pd.to_numeric(df[col], errors="coerce")
                    elif col_format == "int":
                        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

        # Save cleaned file to /tmp
        df.to_excel(output_file, index=False)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Spreadsheet cleaned successfully",
                "output_file": output_file
            })
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }

print("Script ran successfully!")