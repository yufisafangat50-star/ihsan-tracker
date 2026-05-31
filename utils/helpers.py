import datetime
from utils.constants import IHSAN_LEVELS

def get_greeting():
    hour = datetime.datetime.now().hour
    if 4 <= hour < 10:
        return "Selamat Pagi"
    elif 10 <= hour < 15:
        return "Selamat Siang"
    elif 15 <= hour < 18:
        return "Selamat Sore"
    else:
        return "Selamat Malam"

def format_score(score):
    if score is None:
        return "0.0"
    return f"{score:.1f}"

def get_ihsan_level(score):
    if score is None:
        score = 0
    for level in IHSAN_LEVELS:
        if level['min'] <= score <= level['max']:
            return level
    return IHSAN_LEVELS[-1]  # Default to lowest if not found

def get_score_color(score):
    if score is None:
        return '#EF4444'
    if score >= 75:
        return '#22C55E'
    elif score >= 50:
        return '#3B82F6'
    elif score >= 25:
        return '#F97316'
    else:
        return '#EF4444'

def format_percentage(value, total):
    if not total:
        return 0.0
    return (value / total) * 100.0

def truncate_text(text, max_length=50):
    if not text:
        return ""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text
