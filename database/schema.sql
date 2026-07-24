CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    xp INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL
);

CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    title TEXT NOT NULL,
    description TEXT NULL,
    priority TEXT CHECK (priority IN ('low','medium','high','urgent')) DEFAULT 'medium',
    category TEXT CHECK (category IN ('akademik','penelitian','organisasi','karier','personal')),
    status TEXT CHECK (status IN ('pending','in_progress','completed','cancelled')) DEFAULT 'pending',
    deadline DATE NULL,
    completed_at TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_tasks_user_id ON tasks(user_id);
CREATE INDEX IF NOT EXISTS idx_tasks_deadline ON tasks(deadline);

CREATE TABLE IF NOT EXISTS habits (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    name TEXT NOT NULL,
    description TEXT NULL,
    frequency TEXT CHECK (frequency IN ('daily','weekly')) DEFAULT 'daily',
    target_per_day INTEGER DEFAULT 1,
    icon TEXT DEFAULT '',
    color TEXT DEFAULT '#4CAF50',
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_habits_user_id ON habits(user_id);

CREATE TABLE IF NOT EXISTS habit_logs (
    id SERIAL PRIMARY KEY,
    habit_id INTEGER,
    user_id INTEGER,
    log_date DATE NOT NULL,
    completed BOOLEAN DEFAULT false,
    value REAL DEFAULT 0,
    notes TEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (habit_id) REFERENCES habits(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (habit_id, log_date)
);

CREATE INDEX IF NOT EXISTS idx_habit_logs_user_date ON habit_logs(user_id, log_date);

CREATE TABLE IF NOT EXISTS prayer_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    prayer_name TEXT NOT NULL,
    prayer_type TEXT CHECK (prayer_type IN ('wajib','sunnah')),
    status TEXT CHECK (status IN ('on_time','late','missed')),
    log_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, prayer_name, log_date)
);

CREATE INDEX IF NOT EXISTS idx_prayer_logs_user_date ON prayer_logs(user_id, log_date);

CREATE TABLE IF NOT EXISTS dhikr_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    dhikr_type TEXT CHECK (dhikr_type IN ('pagi','petang')),
    is_completed BOOLEAN DEFAULT false,
    log_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, dhikr_type, log_date)
);

CREATE INDEX IF NOT EXISTS idx_dhikr_logs_user_date ON dhikr_logs(user_id, log_date);

CREATE TABLE IF NOT EXISTS tilawah_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    surah_name TEXT NULL,
    page_count REAL DEFAULT 0,
    ayah_count INTEGER DEFAULT 0,
    duration_minutes INTEGER DEFAULT 0,
    log_date DATE NOT NULL,
    notes TEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_tilawah_logs_user_date ON tilawah_logs(user_id, log_date);

CREATE TABLE IF NOT EXISTS productivity_scores (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    score REAL NOT NULL CHECK (score >= 0 AND score <= 100),
    tasks_completed INTEGER DEFAULT 0,
    tasks_total INTEGER DEFAULT 0,
    habits_completed INTEGER DEFAULT 0,
    habits_total INTEGER DEFAULT 0,
    score_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, score_date)
);

CREATE INDEX IF NOT EXISTS idx_productivity_scores_user_date ON productivity_scores(user_id, score_date);

CREATE TABLE IF NOT EXISTS spiritual_scores (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    score REAL NOT NULL CHECK (score >= 0 AND score <= 100),
    prayer_score REAL DEFAULT 0,
    sunnah_score REAL DEFAULT 0,
    dhikr_score REAL DEFAULT 0,
    tilawah_score REAL DEFAULT 0,
    score_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, score_date)
);

CREATE INDEX IF NOT EXISTS idx_spiritual_scores_user_date ON spiritual_scores(user_id, score_date);

CREATE TABLE IF NOT EXISTS achievements (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    achievement_key TEXT NOT NULL,
    achievement_name TEXT NOT NULL,
    description TEXT NULL,
    category TEXT CHECK (category IN ('task','habit','spiritual','streak','special')),
    icon TEXT DEFAULT '',
    earned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, achievement_key)
);

CREATE INDEX IF NOT EXISTS idx_achievements_user_id ON achievements(user_id);

CREATE TABLE IF NOT EXISTS user_settings (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    setting_key TEXT NOT NULL,
    setting_value TEXT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, setting_key)
);

CREATE TABLE IF NOT EXISTS muhasabah_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    log_date DATE NOT NULL,
    gratitude TEXT NULL,
    improvement TEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE (user_id, log_date)
);

CREATE INDEX IF NOT EXISTS idx_muhasabah_logs_user_date ON muhasabah_logs(user_id, log_date);

ALTER TABLE users ADD COLUMN IF NOT EXISTS xp INTEGER DEFAULT 0;
