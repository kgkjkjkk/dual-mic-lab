"""Inspect signed 16-bit stereo PCM without third-party dependencies."""
import math
import struct
import sys
import wave


def inspect(path):
    with wave.open(str(path), "rb") as wav:
        if wav.getnchannels() != 2 or wav.getsampwidth() != 2:
            raise ValueError("expected 16-bit stereo PCM")
        n = wav.getnframes()
        if not n:
            raise ValueError("empty recording")
        power, peak, clips, cross = [0, 0], [0, 0], [0, 0], 0
        count = 0
        while chunk := wav.readframes(4096):
            for left, right in struct.iter_unpack("<hh", chunk):
                count += 1
                cross += left * right
                for i, v in enumerate((left, right)):
                    power[i] += v * v
                    peak[i] = max(peak[i], abs(v))
                    clips[i] += v in (-32768, 32767)
        if count != n:
            raise ValueError("truncated PCM")
        rms = [math.sqrt(p / n) for p in power]
        return dict(rate=wav.getframerate(), frames=n, peak=peak, rails=clips,
                    rms_dbfs=[20 * math.log10(v / 32768) if v else None for v in rms],
                    similarity=cross / math.sqrt(power[0]*power[1]) if all(power) else None)


if __name__ == "__main__":
    print(inspect(sys.argv[1]))
