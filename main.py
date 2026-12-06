import json
import os
from flask import Flask, Response
from google.cloud import bigquery

app = Flask(__name__)

# test cicd 01
@app.route("/", methods=["GET"])
def get_sales_summary():
    client = bigquery.Client()
    project_id = client.project
    query = f"SELECT * FROM `{project_id}.gold.sales_summary`"

    try:
        results = client.query(query).result()
        data = [dict(row) for row in results]
        return Response(
            json.dumps(data, default=str),
            status=200,
            mimetype="application/json",
        )
    except Exception as e:
        return Response(
            json.dumps({"error": str(e)}),
            status=500,
            mimetype="application/json",
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
