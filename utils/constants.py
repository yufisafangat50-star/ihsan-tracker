# Task priorities with weights
TASK_PRIORITIES = {
    'urgent': {'label': 'Urgent', 'icon': '🔴', 'color': '#EF4444', 'weight': 4},
    'high': {'label': 'High', 'icon': '🟠', 'color': '#F97316', 'weight': 3},
    'medium': {'label': 'Medium', 'icon': '🟡', 'color': '#EAB308', 'weight': 2},
    'low': {'label': 'Low', 'icon': '🟢', 'color': '#22C55E', 'weight': 1},
}

# Task categories
TASK_CATEGORIES = {
    'akademik': {'label': 'Akademik', 'icon': '📚', 'color': '#3B82F6'},
    'penelitian': {'label': 'Penelitian', 'icon': '🔬', 'color': '#8B5CF6'},
    'organisasi': {'label': 'Organisasi', 'icon': '👥', 'color': '#F59E0B'},
    'karier': {'label': 'Karier', 'icon': '💼', 'color': '#10B981'},
    'personal': {'label': 'Personal', 'icon': '🏠', 'color': '#EC4899'},
}

# Task statuses
TASK_STATUSES = {'pending': 'Pending', 'in_progress': 'In Progress', 'completed': 'Completed', 'cancelled': 'Cancelled'}

# Prayer names and types
WAJIB_PRAYERS = [
    {'name': 'subuh', 'label': 'Subuh', 'icon': '☀️'},
    {'name': 'dzuhur', 'label': 'Dzuhur', 'icon': '🌤️'},
    {'name': 'ashar', 'label': 'Ashar', 'icon': '🌅'},
    {'name': 'maghrib', 'label': 'Maghrib', 'icon': '🌆'},
    {'name': 'isya', 'label': 'Isya', 'icon': '🌙'},
]

SUNNAH_PRAYERS = [
    {'name': 'dhuha', 'label': 'Dhuha', 'icon': '🌅'},
    {'name': 'tahajud', 'label': 'Tahajud', 'icon': '🌃'},
    {'name': 'witir', 'label': 'Witir', 'icon': '⭐'},
    {'name': 'rawatib', 'label': 'Rawatib', 'icon': '📿'},
]

PRAYER_STATUSES = {
    'on_time': {'label': 'Tepat Waktu', 'icon': '✅', 'color': '#22C55E', 'points': 20},
    'late': {'label': 'Terlambat', 'icon': '⚠️', 'color': '#F59E0B', 'points': 10},
    'missed': {'label': 'Tidak Dikerjakan', 'icon': '❌', 'color': '#EF4444', 'points': 0},
}

DHIKR_TYPES = [
    {'type': 'pagi', 'label': 'Dzikir Pagi', 'icon': '🌅'},
    {'type': 'petang', 'label': 'Dzikir Petang', 'icon': '🌆'},
]

# Ihsan Score Levels
IHSAN_LEVELS = [
    {'min': 96, 'max': 100, 'level': 10, 'title': 'Ihsan', 'stars': '⭐⭐⭐⭐⭐', 'color': '#FFD700'},
    {'min': 90, 'max': 95, 'level': 9, 'title': 'Siddiq', 'stars': '⭐⭐⭐⭐⭐', 'color': '#FFD700'},
    {'min': 80, 'max': 89, 'level': 8, 'title': 'Muhsin', 'stars': '⭐⭐⭐⭐', 'color': '#22C55E'},
    {'min': 70, 'max': 79, 'level': 7, 'title': 'Muttaqin', 'stars': '⭐⭐⭐⭐', 'color': '#22C55E'},
    {'min': 60, 'max': 69, 'level': 6, 'title': 'Mujtahid', 'stars': '⭐⭐⭐', 'color': '#3B82F6'},
    {'min': 50, 'max': 59, 'level': 5, 'title': 'Istiqomah', 'stars': '⭐⭐⭐', 'color': '#3B82F6'},
    {'min': 40, 'max': 49, 'level': 4, 'title': 'Pejuang', 'stars': '⭐⭐', 'color': '#F97316'},
    {'min': 30, 'max': 39, 'level': 3, 'title': 'Pencari', 'stars': '⭐⭐', 'color': '#F97316'},
    {'min': 20, 'max': 29, 'level': 2, 'title': 'Pejalan', 'stars': '⭐', 'color': '#EAB308'},
    {'min': 0, 'max': 19, 'level': 1, 'title': 'Pemula', 'stars': '—', 'color': '#EF4444'},
]

# Scoring weights
PRODUCTIVITY_TASK_WEIGHT = 0.65
PRODUCTIVITY_HABIT_WEIGHT = 0.35

SPIRITUAL_PRAYER_WEIGHT = 0.45
SPIRITUAL_SUNNAH_WEIGHT = 0.20
SPIRITUAL_DHIKR_WEIGHT = 0.20
SPIRITUAL_TILAWAH_WEIGHT = 0.15

IHSAN_PRODUCTIVITY_WEIGHT = 0.40
IHSAN_SPIRITUAL_WEIGHT = 0.45
IHSAN_CONSISTENCY_WEIGHT = 0.15

# Achievement definitions
ACHIEVEMENTS = [
    {'key': 'task_first', 'name': 'Langkah Pertama', 'icon': '🎯', 'description': 'Menyelesaikan task pertama', 'category': 'task'},
    {'key': 'task_10', 'name': 'Pekerja Tekun', 'icon': '📋', 'description': 'Menyelesaikan 10 task', 'category': 'task'},
    {'key': 'task_50', 'name': 'Produktivitas Tinggi', 'icon': '🏆', 'description': 'Menyelesaikan 50 task', 'category': 'task'},
    {'key': 'task_100', 'name': 'Centurion', 'icon': '💯', 'description': 'Menyelesaikan 100 task', 'category': 'task'},
    {'key': 'task_urgent_master', 'name': 'Penakluk Deadline', 'icon': '⚡', 'description': 'Menyelesaikan 10 task urgent tepat waktu', 'category': 'task'},
    {'key': 'habit_7_streak', 'name': 'Seminggu Konsisten', 'icon': '🔥', 'description': '7 hari streak pada habit apapun', 'category': 'habit'},
    {'key': 'habit_30_streak', 'name': 'Sebulan Konsisten', 'icon': '💪', 'description': '30 hari streak pada habit apapun', 'category': 'habit'},
    {'key': 'habit_perfect_week', 'name': 'Minggu Sempurna', 'icon': '⭐', 'description': 'Semua habit selesai dalam 1 minggu penuh', 'category': 'habit'},
    {'key': 'habit_5_active', 'name': 'Multi-Habit Master', 'icon': '🎪', 'description': 'Memiliki 5+ habit aktif', 'category': 'habit'},
    {'key': 'habit_100_percent', 'name': 'Perfect Day', 'icon': '🌟', 'description': '100% habit completion dalam 1 hari', 'category': 'habit'},
    {'key': 'prayer_perfect_day', 'name': 'Sholat Sempurna', 'icon': '🕌', 'description': '5/5 sholat wajib tepat waktu dalam 1 hari', 'category': 'spiritual'},
    {'key': 'prayer_7_perfect', 'name': 'Pekan Khusyuk', 'icon': '🤲', 'description': '7 hari berturut-turut sholat wajib lengkap', 'category': 'spiritual'},
    {'key': 'prayer_30_perfect', 'name': 'Bulan Mubarok', 'icon': '🌙', 'description': '30 hari sholat wajib lengkap', 'category': 'spiritual'},
    {'key': 'tahajud_7', 'name': 'Qiyamul Lail', 'icon': '🌃', 'description': '7 hari berturut-turut sholat tahajud', 'category': 'spiritual'},
    {'key': 'dhuha_30', 'name': 'Pecinta Dhuha', 'icon': '☀️', 'description': '30 hari berturut-turut sholat dhuha', 'category': 'spiritual'},
    {'key': 'dhikr_pagi_30', 'name': 'Penjaga Pagi', 'icon': '🌅', 'description': '30 hari dzikir pagi', 'category': 'spiritual'},
    {'key': 'dhikr_petang_30', 'name': 'Penjaga Petang', 'icon': '🌆', 'description': '30 hari dzikir petang', 'category': 'spiritual'},
    {'key': 'tilawah_100_pages', 'name': 'Pencinta Al-Quran', 'icon': '📖', 'description': 'Membaca total 100 halaman', 'category': 'spiritual'},
    {'key': 'streak_7_overall', 'name': '7 Hari Istiqomah', 'icon': '🔥', 'description': '7 hari streak Ihsan Score ≥ 50', 'category': 'streak'},
    {'key': 'streak_30_overall', 'name': '30 Hari Istiqomah', 'icon': '💎', 'description': '30 hari streak Ihsan Score ≥ 50', 'category': 'streak'},
    {'key': 'streak_60_overall', 'name': '60 Hari Mujahadah', 'icon': '👑', 'description': '60 hari streak Ihsan Score ≥ 50', 'category': 'streak'},
    {'key': 'streak_100_overall', 'name': '100 Hari Ihsan', 'icon': '🏅', 'description': '100 hari streak Ihsan Score ≥ 50', 'category': 'streak'},
    {'key': 'score_90', 'name': 'Skor Muhsin', 'icon': '🌟', 'description': 'Ihsan Score mencapai 90+', 'category': 'special'},
    {'key': 'all_features', 'name': 'Explorer', 'icon': '🗺️', 'description': 'Menggunakan semua fitur dalam 1 hari', 'category': 'special'},
    {'key': 'ramadan_perfect', 'name': 'Ramadan Warrior', 'icon': '🕋', 'description': '30 hari sempurna selama Ramadan', 'category': 'special'},
]
