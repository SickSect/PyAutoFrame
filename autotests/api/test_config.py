def test_config_loaded(stand_config):
    assert stand_config.stand == "dev"
    assert stand_config["api.main"] == "http://localhost:8000"
    assert stand_config["db.main"] == "http://localhost:8000"