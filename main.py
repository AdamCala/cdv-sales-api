import functions_framework
from google.cloud import bigquery
import json

@functions_framework.http
def get_sales_summary(request):
    #test ci-cd
    client = bigquery.Client()
    project_id = client.project
    
    # Odpytanie warstwy Gold
    query = f"SELECT * FROM `{project_id}.gold.sales_summary`"
    
    try:
        results = client.query(query).result()
        
        # Konwersja wyników BigQuery do słownika
        data = []
        for row in results:
            data.append(dict(row))
            
        # Zwrócenie formatu JSON (default=str obsługuje formatowanie dat)
        return (json.dumps(data, default=str), 200, {'Content-Type': 'application/json'})
        
    except Exception as e:
        return (json.dumps({"error": str(e)}), 500, {'Content-Type': 'application/json'})
