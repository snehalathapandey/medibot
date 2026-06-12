import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path
sys_path = Path(__file__).resolve().parent
db_path = sys_path / "data" / "mediassist.db"
db_path.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(str(db_path))
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS claims")
cursor.execute("DROP TABLE IF EXISTS maintenance_tickets")

cursor.execute("""
CREATE TABLE claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id TEXT UNIQUE,
    patient_name TEXT,
    department TEXT,
    insurance_provider TEXT,
    claim_amount REAL,
    status TEXT,
    claim_date TEXT,
    service_date TEXT
)
""")

cursor.execute("""
CREATE TABLE maintenance_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id TEXT UNIQUE,
    equipment_name TEXT,
    equipment_category TEXT,
    issue_type TEXT,
    priority TEXT,
    status TEXT,
    reported_date TEXT,
    resolved_date TEXT
)
""")

departments = ["Cardiology", "Orthopedics", "Neurology", "Oncology", "Pediatrics", "General Medicine"]
insurance_providers = ["Star Health", "HDFC Ergo", "ICICI Lombard", "Bajaj Allianz", "New India Assurance"]
statuses_claim = ["pending", "approved", "escalated", "denied"]
equipment_categories = ["Imaging", "Surgical", "Diagnostic", "Life Support", "Laboratory"]
equipment_names = {
    "Imaging": ["CT Scanner MRI Machine", "X-Ray System", "Ultrasound Machine"],
    "Surgical": ["Surgical Laser", "Electrosurgical Unit", "Anesthesia Machine"],
    "Diagnostic": ["Blood Analyzer", "ECG Monitor", "Pulse Oximeter"],
    "Life Support": ["Ventilator", "Defibrillator", "Infusion Pump"],
    "Laboratory": ["Centrifuge", "Microscope", "Autoclave"],
}
issue_types = {
    "Imaging": ["Calibration drift", "Software error", "Sensor malfunction"],
    "Surgical": ["Power supply issue", "Laser alignment", "Filter replacement"],
    "Diagnostic": ["Sensor calibration", "Display malfunction", "Data sync error"],
    "Life Support": ["Battery warning", "Pressure sensor error", "Alarm malfunction"],
    "Laboratory": ["Temperature variance", "Speed calibration", "Seal leak"],
}
priorities = ["low", "medium", "high", "critical"]
statuses_maint = ["open", "in_progress", "resolved", "closed"]

random.seed(42)

base_date = datetime(2025, 1, 1)
for i in range(200):
    claim_date = base_date + timedelta(days=random.randint(0, 180))
    service_date = claim_date - timedelta(days=random.randint(0, 30))
    cursor.execute("""
        INSERT INTO claims (claim_id, patient_name, department, insurance_provider, claim_amount, status, claim_date, service_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        f"CLM-{1000 + i}",
        f"Patient_{random.randint(1000, 9999)}",
        random.choice(departments),
        random.choice(insurance_providers),
        round(random.uniform(5000, 500000), 2),
        random.choice(statuses_claim),
        claim_date.strftime("%Y-%m-%d"),
        service_date.strftime("%Y-%m-%d"),
    ))

for i in range(100):
    cat = random.choice(equipment_categories)
    reported = base_date + timedelta(days=random.randint(0, 180))
    resolved = reported + timedelta(days=random.randint(1, 30)) if random.random() > 0.3 else None
    cursor.execute("""
        INSERT INTO maintenance_tickets (ticket_id, equipment_name, equipment_category, issue_type, priority, status, reported_date, resolved_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        f"TKT-{2000 + i}",
        random.choice(equipment_names[cat]),
        cat,
        random.choice(issue_types[cat]),
        random.choice(priorities),
        random.choice(statuses_maint),
        reported.strftime("%Y-%m-%d"),
        resolved.strftime("%Y-%m-%d") if resolved else None,
    ))

conn.commit()
conn.close()
print(f"Database created at {db_path}")
print(f"  Claims: 200 records")
print(f"  Maintenance tickets: 100 records")
