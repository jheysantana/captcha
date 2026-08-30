from core.models import BeatInfo, HighlightClip, KillEvent, Moment, MusicAnalysis, ProjectConfig


def test_dataclasses_are_constructible() -> None:
    kill = KillEvent(
        tick=120,
        timestamp_seconds=1.0,
        attacker="player1",
        victim="player2",
        weapon="ak47",
        is_headshot=True,
        round_number=3,
    )
    moment = Moment(events=[kill], score=8.5, start_tick=100, end_tick=140, duration=0.6)
    beat = BeatInfo(timestamp=0.5, strength=0.9, is_drop=True, energy_bass=0.8)
    analysis = MusicAnalysis(bpm=128.0, beats=[beat], drops=[beat], mood="hype")
    clip = HighlightClip(moment=moment, matched_beats=[beat], effects_config={"mood": "hype"})
    config = ProjectConfig(input_demo_path=None, soundtrack_path=None, mode="full_auto")

    assert kill.is_headshot is True
    assert moment.score == 8.5
    assert analysis.mood == "hype"
    assert clip.effects_config["mood"] == "hype"
    assert config.mode == "full_auto"
