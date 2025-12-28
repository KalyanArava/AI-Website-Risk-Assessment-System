import hashlib

def generate_traffic_analytics(url):
    h = int(hashlib.md5(url.encode()).hexdigest(), 16)

    return {
        "visitors": 50000 + (h % 200000),
        "bounce_rate": 20 + (h % 60),
        "avg_session": round(2 + (h % 6), 2)
    }
