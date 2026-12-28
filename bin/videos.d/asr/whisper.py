"""Whisper turbo on the Mac's GPU (MLX): which language, and the words with their times. No worse than large-v3 and twice as
fast; a prompt of terms does not mend the terms (T517)."""
import mlx.core as mx
import mlx_whisper
import numpy as np
from mlx_whisper.audio import N_SAMPLES, log_mel_spectrogram, pad_or_trim
from mlx_whisper.transcribe import ModelHolder
from speech import Cut

MODEL = "mlx-community/whisper-large-v3-turbo"
OURS = ("uk", "ru", "en")
WINDOWS = 5


def language(speech: np.ndarray) -> dict:
    """By up to five half-minutes spread over the speech: one window is easily all names of classes."""
    model, sums = ModelHolder.get_model(MODEL, mx.float16), dict.fromkeys(OURS, 0.0)
    starts = np.linspace(0, max(0, len(speech) - N_SAMPLES), WINDOWS if len(speech) > WINDOWS * N_SAMPLES else 1).astype(int)
    for s in starts:
        mel = log_mel_spectrogram(pad_or_trim(mx.array(speech[s:s + N_SAMPLES])), n_mels=model.dims.n_mels)
        probs = model.detect_language(mel.astype(mx.float16))[1]
        for x in OURS:
            sums[x] += float(probs[x]) / len(starts)
    best = max(sums, key=sums.get)
    return {"lang": best, "sure": round(sums[best], 3)}


def lines(cut: Cut, lang: str) -> list[dict]:
    got = mlx_whisper.transcribe(cut.audio, path_or_hf_repo=MODEL, language=lang, condition_on_previous_text=False, word_timestamps=True)
    out = []
    for s in got["segments"]:
        words = []
        for w in s["words"]:
            if words and not w["word"].startswith(" "):  # об|'єкт: it cuts at an apostrophe
                words[-1][1:3] = cut.at(w["end"]), words[-1][2] + w["word"].rstrip()
            else:
                words.append([cut.at(w["start"]), cut.at(w["end"]), w["word"].strip(), round(float(w["probability"]), 2)])
        if words:
            out.append({"start": words[0][0], "end": words[-1][1], "text": s["text"].strip(), "words": words})
    return out
