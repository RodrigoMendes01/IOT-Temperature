-- Tabela

CREATE TABLE IF NOT EXISTS temperature_readings (
    id TEXT PRIMARY KEY,
    room_id TEXT NOT NULL,
    noted_at TIMESTAMP,
    temperature INTEGER,
    location_type VARCHAR(10) -- "In" ou "Out"
);

-- Views

CREATE OR REPLACE VIEW avg_temp_by_room AS
SELECT room_id, AVG(temperature) AS avg_temp
FROM temperature_readings
GROUP BY room_id;

CREATE OR REPLACE VIEW daily_temp_range AS
SELECT DATE(noted_at) AS day,
       MIN(temperature) AS min_temp,
       MAX(temperature) AS max_temp
FROM temperature_readings
GROUP BY DATE(noted_at);

CREATE OR REPLACE VIEW count_in_out AS
SELECT location_type, COUNT(*) AS total
FROM temperature_readings
GROUP BY location_type;