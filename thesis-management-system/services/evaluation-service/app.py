# services/evaluation-service/app.py
import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv; load_dotenv()

SERVICE_NAME = "Evaluation Service"
PORT = os.getenv("EVALUATION_PORT", 5004)
DB_FILE = "evaluation.db"

app = Flask(__name__)

SERVICE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(SERVICE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, DB_FILE)
os.makedirs(DB_DIR, exist_ok=True) 

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class GenericModel(db.Model):
    __tablename__ = 'evaluation_status_table'
    id = db.Column(db.Integer, primary_key=True)

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"service": SERVICE_NAME, "status": "Running", "port": PORT, "db_status": "Initialized"})

def init_db():
    with app.app_context():
        db.create_all()

if __name__ == '__main__':
    init_db()
    print(f"{SERVICE_NAME} running on http://127.0.0.1:{PORT}")
    app.run(port=PORT, debug=True, use_reloader=False)