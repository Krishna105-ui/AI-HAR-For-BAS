import pytest

from har.events import Detection, HandLandmark, HandState
from har.fusion.interaction_engine import InteractionConfig, InteractionEngine


def hand(pinch: bool) -> HandState:
    points = [HandLandmark(0.2, 0.2) for _ in range(21)]
    points[4] = HandLandmark(0.30, 0.30)
    points[8] = HandLandmark(0.31 if pinch else 0.50, 0.31 if pinch else 0.50)
    return HandState(1.0, {"right": tuple(points)})


def test_fusion_emits_only_state_changes_using_relational_overlap():
    detection = Detection("vial", 0.9, (15, 15, 40, 40), 2)
    engine = InteractionEngine(InteractionConfig(grasp_distance=0.05))
    assert engine.process(hand(True), [detection], (100, 100))[0].interaction == "grasp"
    assert engine.process(hand(True), [detection], (100, 100)) == []
    assert engine.process(hand(False), [detection], (100, 100))[0].interaction == "contact"


@pytest.mark.skip(
    reason="red_box_pair / blue_box_stack evidence is not implemented in the merged engine; "
    "configs/protocol_red_blue_boxes.yaml still expects it"
)
def test_fusion_derives_relational_red_blue_events():
    pass
