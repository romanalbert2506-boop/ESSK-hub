from flask import Flask, render_template, request, redirect
import cloudscraper
import re
import requests

app = Flask(__name__)

# CONFIGURAȚII
WEBHOOK_URL = "https://discord.com/api/webhooks/1489272849935106129/uxqY2Bl5G7XfW39zU6IeSSz70bHnhJ-OuZ6S8gR4YdnkF0HngUjLiL0pw54J8zssNLjj"
REVOLUT_LINK = "https://revolut.me/ceciliaadriana77"

def get_live_stats(url, default_rating, default_kd):
    try:
        scraper = cloudscraper.create_scraper()
        html = scraper.get(url, timeout=5).text
        # Căutăm Rating-ul (ex: +1.12)
        rating_match = re.search(r'([\+\-]\d+\.\d+)', html)
        # Căutăm K/D-ul (ex: 1.08)
        kd_match = re.search(r'(\d\.\d{2})', html)
        return {
            "rating": rating_match.group(1) if rating_match else default_rating,
            "kd": kd_match.group(1) if kd_match else default_kd
        }
    except:
        return {"rating": default_rating, "kd": default_kd}

@app.route('/')
def index():
    # Date live pentru jucători
    abyssa = get_live_stats("https://leetify.com/app/profile/76561199240052002", "+1.12", "1.10")
    nik = get_live_stats("https://leetify.com/app/profile/7656119815020267", "+0.95", "1.02")
    return render_template('index.html', abyssa=abyssa, nik=nik)

@app.route('/trimite', methods=['POST'])
def trimite():
    email = request.form.get('email_utilizator')
    steam = request.form.get('steam_link')
    payload = {"embeds": [{"title": "🛒 COMANDĂ +REP", "color": 65345, "fields": [{"name": "Email", "value": email}, {"name": "Steam", "value": steam}]}]}
    requests.post(WEBHOOK_URL, json=payload)
    return redirect(REVOLUT_LINK)

if __name__ == '__main__':
    app.run(debug=True)