from open_subtitle_maker.subtitle import (
    SubtitleDocument,
    SubtitleSegment,
    format_timestamp,
)


def test_format_timestamp_rounding():
    assert format_timestamp(0.5) == "00:00:00,500"
    assert format_timestamp(65.4321) == "00:01:05,432"
    assert format_timestamp(-5) == "00:00:00,000"


def test_subtitle_document_to_srt():
    segments = [
        SubtitleSegment(index=1, start=0.0, end=2.5, text="Hello world."),
        SubtitleSegment(index=2, start=3.0, end=5.25, text="Second line."),
    ]
    document = SubtitleDocument(segments)

    expected = (
        "1\n00:00:00,000 --> 00:00:02,500\nHello world.\n\n"
        "2\n00:00:03,000 --> 00:00:05,250\nSecond line.\n\n"
    )
    assert document.to_srt() == expected
