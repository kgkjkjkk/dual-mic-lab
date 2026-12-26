from stereo import inspect
import struct
import wave
from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as d:
    path = Path(d) / "fixture.wav"
    def run(pairs):
        with wave.open(str(path), "wb") as f:
            f.setparams((2, 2, 16000, 0, "NONE", ""))
            f.writeframes(b"".join(struct.pack("<hh", *p) for p in pairs))
        return inspect(path)
    x = run([(1200, 600), (-1200, -600)] * 2500)
    assert x["frames"] == 5000 and x["similarity"] == 1
    assert abs(x["rms_dbfs"][0] - x["rms_dbfs"][1] - 6.0206) < .001
    assert run([(123, -123)])["similarity"] == -1
    assert run([(0, 100)])["similarity"] is None
    assert run([(-32768, 32767)])["rails"] == [1, 1]
    try:
        run([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty file accepted")
    print("PASS: gain, inverted polarity, silence, full scale and empty input")
