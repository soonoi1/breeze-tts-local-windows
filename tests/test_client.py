import io
import sys
import wave

import pytest

from examples import http_client as client


def test_upload_omits_local_name(tmp_path):
    audio = tmp_path / "private-speaker.wav"
    audio.write_bytes(b"sample")
    part = client.file_field("boundary", "ref_audio", audio)
    assert b"private-speaker" not in part
    assert b"sample" in part


@pytest.mark.parametrize("data", [b"", b"x", b"\x00\x01" * 128])
def test_stream_to_wave(monkeypatch, tmp_path, data):
    output = tmp_path / "output.wav"
    monkeypatch.setattr(sys, "argv", ["client", "--text", "test", "--output", str(output)])

    def respond(request, timeout):
        assert request.full_url == "http://127.0.0.1:9000/v1/audio/speech"
        response = io.BytesIO(data)
        response.headers = {"X-Sample-Rate": "24000"}
        return response

    monkeypatch.setattr(client.urllib.request, "urlopen", respond)
    if len(data) < 2:
        with pytest.raises(ValueError):
            client.main()
        assert not output.exists()
        return
    client.main()
    with wave.open(str(output)) as wav:
        assert (wav.getnchannels(), wav.getframerate(), wav.getsampwidth()) == (1, 24000, 2)
        assert wav.readframes(128) == data
