from har.config.loader import load_protocol


def test_protocol_yaml_is_typed_and_config_driven():
    protocol = load_protocol("configs/protocol.yaml")
    assert protocol.steps[0].expects == ["red_box:removed_from_outer_container"]
    assert protocol.steps[1].safety_critical is True
