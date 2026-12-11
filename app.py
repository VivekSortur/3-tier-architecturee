# Import Flask - This is our Application Tier
from flask import Flask, jsonify
import os
import pymysql

# Create Flask app
app = Flask(__name__)

# Function to create connection with RDS
# Credentials will come from EC2 Environment Variables (Secure way)
def get_db_connection():
    return pymysql.connect(
        host=os.environ.get('DB_HOST'),      # RDS Endpoint
        user=os.environ.get('DB_USER'),      # RDS Username
        password=os.environ.get('DB_PASS'),  # RDS Password
        database=os.environ.get('DB_NAME'),  # Database Name
        cursorclass=pymysql.cursors.DictCursor
    )

# Home Route - Runs when user opens ALB URL
@app.route('/')
def home():
    return "Hello from 3-Tier Architecture! Flask + EC2 + RDS Working!"

# Health Check Route - ALB uses this to check if EC2 is alive or not
@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

# DB Test Route - To check connection with Data Tier (RDS)
@app.route('/db')
def check_db():
    try:
        conn = get_db_connection()  # Connect to RDS
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1")  # Test query
            result = cursor.fetchone()
        conn.close()
        return jsonify({"db": "connected", "result": result})
    except Exception as e:
        return jsonify({"db": "failed", "error": str(e)}), 500

# Run app on 0.0.0.0 so ALB can reach it
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
