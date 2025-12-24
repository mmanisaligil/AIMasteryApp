from app.services.er.pipeline import run_pipeline, Entity


def test_er_confidence_gate():
    entities = [
        Entity(entity_id="1", name="Anka Teknoloji A.Ş.", entity_type="company", city="İstanbul", country="TR", email_domain="anka.com"),
        Entity(entity_id="2", name="Orion Lojistik", entity_type="company", city="Ankara", country="TR", email_domain="orionlog.com"),
    ]
    csv_text = "name,email_domain,city\nAnka Teknoloji A.S.,anka.com,Istanbul\n"
    results, _ = run_pipeline(csv_text, entities, "crm_dedup")
    assert results[0]["status"] in {"MATCHED", "NEEDS_REVIEW"}
