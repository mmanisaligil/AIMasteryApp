from typing import Dict


def run_email(content: str) -> Dict:
    subject = "Re: İş Birliği Fırsatı"
    body = f"Merhaba,\n\n{content.strip()}\n\nGörüşmek için uygun zamanınızı paylaşır mısınız?"
    cta = "Takvimde bir zaman paylaşabilir misiniz?"
    return {"subject": subject, "body": body, "cta": cta}


def run_brief(content: str) -> Dict:
    summary = content[:160] + "..." if len(content) > 160 else content
    key_points = ["Ana amaçlar", "Riskler", "Hızlı kazanımlar"]
    risks = ["Paydaş hizalanması", "Zamanlama belirsizliği"]
    next_actions = ["Öncelikleri netleştir", "Zaman çizelgesi oluştur"]
    return {
        "summary": summary,
        "key_points": key_points,
        "risks": risks,
        "next_actions": next_actions,
    }


def run_meeting_followup(content: str) -> Dict:
    recap = f"Toplantı özeti: {content.strip()[:140]}"
    decisions = ["Ana hedefler doğrulandı", "İletişim planı onaylandı"]
    action_items = [
        {"owner": "Ekip", "item": "Paydaş listesi güncelle"},
        {"owner": "Ürün", "item": "Yol haritası taslağı"},
    ]
    next_steps = ["Takvim daveti gönder", "Paylaşılan dokümanları revize et"]
    return {
        "recap": recap,
        "decisions": decisions,
        "action_items": action_items,
        "next_steps": next_steps,
    }


def run_decision_memo(content: str) -> Dict:
    options = ["Seçenek A", "Seçenek B", "Seçenek C"]
    tradeoffs = ["Maliyet vs hız", "Esneklik vs basitlik"]
    risks = ["Uygulama riski", "Değer algısı riski"]
    recommendation = "Seçenek A ile başlayıp 30 gün içinde gözden geçirme önerilir."
    return {
        "context": content.strip()[:200],
        "options": options,
        "tradeoffs": tradeoffs,
        "risks": risks,
        "recommendation": recommendation,
    }
