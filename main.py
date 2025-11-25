from pytrends.request import TrendReq
import time
import pandas as pd

# Örnek Instagram Hashtag Setleri
# Bu setleri içerik türünüze göre düzenleyebilirsiniz.
INSTAGRAM_HASHTAG_SETS = {
    "Reels & Viral": ["#reelsvideo", "#reelsinstagram", "#viral", "#kesfetteyiz", "#trending"],
    "Teknoloji & Yapay Zeka": ["#teknoloji", "#yapayzeka", "#ai", "#inovasyon", "#gelecek"],
    "Seyahat & Gezi": ["#travelgram", "#gezi", "#seyahat", "#gezgin", "#explore"],
    "Yemek & Tarif": ["#yemektarifleri", "#instafood", "#foodie", "#sunum", "#lezzet"],
    "Moda & Stil": ["#moda", "#fashion", "#stil", "#ootd", "#kombin"]
}

def get_google_trends(country_code='TR'):
    """Google Trendler'den son 24 saatteki en popüler aramaları çeker."""
    try:
        # Pytrends objesi oluşturma
        pytrends = TrendReq(hl='tr-TR', tz=360)
        
        print("🔍 Google Trendler (Son 24 Saat) Çekiliyor...")
        
        # Günlük trendleri çekme
        trending_searches = pytrends.trending_searches(pn=country_code)
        
        # İlk 10 trendi al ve listeye dönüştür
        top_trends = trending_searches[0].head(10).tolist()
        
        return top_trends
    except Exception as e:
        return f"Google Trendleri çekerken hata oluştu: {e}"

def display_instagram_hashtags(hashtag_sets):
    """Tanımlanan Instagram hashtag setlerini görüntüler."""
    print("\n--- 🏷️ Önerilen Instagram Hashtag Setleri ---")
    for category, tags in hashtag_sets.items():
        # Etiketleri tek bir satırda, aralarına boşluk koyarak birleştiriyoruz
        tag_string = " ".join(tags)
        print(f"\n## {category} Kategorisi:")
        print(tag_string)

def run_trend_automation():
    # 1. Google Trendleri Çekme
    trends = get_google_trends()
    
    print("\n" + "="*50)
    print("        🚀 GÜNDEM & İÇERİK ÖNERİLERİ 🚀")
    print("="*50)

    # Trendleri listele
    if isinstance(trends, list):
        print("### 📌 Güncel Google Trendler (İçerik Konusu İçin İlham)")
        for i, trend in enumerate(trends):
            print(f"{i+1}. {trend}")
    else:
        print(f"HATA: {trends}")

    # 2. Instagram Hashtaglerini Gösterme
    display_instagram_hashtags(INSTAGRAM_HASHTAG_SETS)
    
    print("\n" + "="*50)
    print("💡 İpucu: Bu trendleri kullanarak, ilgili hashtag setlerinden birini seçin.")

if __name__ == "__main__":
    run_trend_automation()
