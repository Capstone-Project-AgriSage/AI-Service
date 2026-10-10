from agrisage_ai.labels import CLASS_CODES


def test_codes_match_the_backend_disease_seed():
    # Backend: src/AgriSage.Infrastructure/Persistence/Seed/DiseaseSeeder.cs. The backend maps a prediction to a
    # disease by this code, so a rename here must be made there too.
    assert set(CLASS_CODES) == {"LEAF_BLAST", "BACTERIAL_LEAF_BLIGHT", "BROWN_SPOT", "SHEATH_BLIGHT", "HEALTHY"}


def test_output_order_is_fixed():
    # Trained models depend on this order; changing it needs a new model.
    assert CLASS_CODES == ("LEAF_BLAST", "BACTERIAL_LEAF_BLIGHT", "BROWN_SPOT", "SHEATH_BLIGHT", "HEALTHY")
