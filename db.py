import sqlite3
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DB_FILE = "stms_hackathon.db"


# ==========================================================
#  STEP 1: SCHEMA CREATION
# ==========================================================
SCHEMA_SQL = """
-- Enable foreign keys in SQLite
PRAGMA foreign_keys = ON;

-- 1. traffic_lights
CREATE TABLE traffic_lights (
    id TEXT PRIMARY KEY,               -- Unique Signal ID (e.g., TL-01)
    location TEXT,                     -- Road/Intersection name
    current_phase TEXT,                -- Green, Yellow, Red
    time_remaining INTEGER,            -- Seconds left in current phase
    next_phase TEXT,                   -- Next phase (e.g., Red → Green)
    is_emergency INTEGER,              -- 0 = false, 1 = true
    updated_at DATETIME                -- Last update
);

-- 2. incidents
CREATE TABLE incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Auto ID
    type TEXT,                            -- Accident / Congestion / Roadblock
    location TEXT,                        -- Place of incident
    severity TEXT,                        -- Low / Medium / High
    created_at DATETIME                   -- Timestamp
);

-- 3. environmental_data
CREATE TABLE environmental_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Auto ID
    co2_emission REAL,                    -- g/km
    fuel_usage REAL,                      -- Liters/hour
    air_quality REAL,                     -- AQI Index
    recorded_at DATETIME                  -- Timestamp
);

-- 4. citizen_reports
CREATE TABLE citizen_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Auto ID
    user_id TEXT,                         -- Reporter ID
    category TEXT,                        -- Accident / Congestion / Roadblock
    location TEXT,                        -- Road name
    description TEXT,                     -- Extra notes
    created_at DATETIME                   -- Timestamp
);

-- 5. gamification
CREATE TABLE gamification (
    user_id TEXT PRIMARY KEY,             -- Unique citizen ID
    points INTEGER,                       -- Score
    badges TEXT                           -- Comma-separated badges
);

-- 6. traffic_logs
CREATE TABLE traffic_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Auto ID
    traffic_light_id TEXT,                -- Ref to traffic_lights.id
    phase TEXT,                           -- Phase (Green/Red/Yellow)
    duration INTEGER,                     -- Duration (seconds)
    timestamp DATETIME,                   -- When it occurred
    FOREIGN KEY (traffic_light_id) REFERENCES traffic_lights(id)
);

"""

# ==========================================================
#  STEP 2: DATABASE CLASS
# ==========================================================
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class STMSDatabase:
    def __init__(self, db_file=DB_FILE):
        self.db_file = db_file
        self.conn = sqlite3.connect(self.db_file)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        logger.info(f"Connected to database: {self.db_file}")

    def create_schema(self):
        self.cursor.executescript(SCHEMA_SQL)
        self.conn.commit()
        logger.info("Database schema created successfully")

    # --- Example Methods (adapted to schema) ---
    def log_incident(self, event_type, location, severity, created_at):
        """Insert a new road incident"""
        try:
            self.cursor.execute("""
                INSERT INTO incidents (type, location, severity, created_at)
                VALUES (?, ?, ?, ?)
            """, (event_type, location, severity, created_at))
            self.conn.commit()
            logger.info(f"Incident logged: {event_type} at {location}")
        except Exception as e:
            logger.error(f"Failed to log incident: {e}")

    def submit_citizen_report(self, user_id, category, location, description, created_at):
        """Citizen submits a traffic-related report"""
        try:
            self.cursor.execute("""
                INSERT INTO citizen_reports (user_id, category, location, description, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, category, location, description, created_at))
            self.conn.commit()
            logger.info(f"Report submitted by {user_id}")
        except Exception as e:
            logger.error(f"Failed to submit citizen report: {e}")

    def update_gamification(self, user_id, points, badges):
        """Update or insert citizen gamification points and badges"""
        try:
            self.cursor.execute("""
                INSERT INTO gamification (user_id, points, badges)
                VALUES (?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    points = points + excluded.points,
                    badges = excluded.badges
            """, (user_id, points, badges))
            self.conn.commit()
            logger.info(f"Gamification updated for {user_id}")
        except Exception as e:
            logger.error(f"Failed to update gamification: {e}")

    def get_citizen_leaderboard(self, limit=5):
        """Return top citizens by points"""
        try:
            self.cursor.execute("""
                SELECT user_id, points, badges FROM gamification
                ORDER BY points DESC LIMIT ?
            """, (limit,))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get leaderboard: {e}")
            return []

    def close(self):
        self.conn.close()
        logger.info("Database connection closed")


# ==========================================================
#  STEP 3: DEMO (Only when running this file directly)
# ==========================================================
if __name__ == "__main__":
    db = STMSDatabase()
    db.create_schema()

    # Insert demo data
    db.log_incident("Accident", "Main Road", "High", "2025-09-16 12:00:00")
    db.submit_citizen_report("U001", "Congestion", "5th Avenue", "Heavy traffic jam", "2025-09-16 12:10:00")
    db.update_gamification("U001", 50, "Reporter")
    db.update_gamification("U002", 80, "Helper")

    # Test operations
    print("Leaderboard:", db.get_citizen_leaderboard())

    db.close()