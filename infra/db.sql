CREATE TABLE events (
  id SERIAL PRIMARY KEY,
  event_name VARCHAR(128) NOT NULL,
  ts TIMESTAMP NOT NULL,
  url TEXT,
  user_agent TEXT,
  payload JSONB
);

CREATE INDEX idx_events_ts ON events (ts);
