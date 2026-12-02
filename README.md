# Guitar note recognition by FFT (Python)

Identify a guitar note from a real recording, using the Fast Fourier Transform.

![Time signal and FFT spectrum of the A string](images/spectre_La2.png)

## Principle

1. **Read** WAV recordings of the six open strings (E2, A2, D3, G3, B3, E4), sampled at 44.1 kHz.
2. **Plot** each signal in the time domain.
3. **Compute the spectrum** with the FFT (`scipy.fft`), positive frequencies only.
4. **Extract the fundamental frequency**, with two methods:
   - **dominant peak** of the spectrum (first version of the project);
   - **Harmonic Product Spectrum (HPS)**: the spectrum is multiplied by copies of itself compressed by 2, 3 and 4. The harmonics f0, 2f0, 3f0… all line up on f0, so the true fundamental stands out even when a harmonic is louder. A Hann window is applied before the FFT to reduce spectral leakage.
5. **Name the note**: nearest equal-tempered note (A = 440 Hz) and deviation in cents.
6. **Identify a test note and an unknown note** by comparison with the open strings (3 % tolerance, about a semitone).

The same chain (time signal → FFT → peak detection → interpretation) is used in vibration analysis to post-process measured or simulated dynamic responses.

## Results on the real recordings

| Recording | Expected | Dominant peak | HPS fundamental | Detected note |
|---|---|---|---|---|
| `Guitare_Mi1.wav` | E2 – 82.4 Hz | 161.2 Hz (2nd harmonic) | **80.6 Hz** | E2 (−39 cents) |
| `Guitare_La2.wav` | A2 – 110.0 Hz | 325.7 Hz (3rd harmonic) | **108.6 Hz** | A2 (−23 cents) |
| `Guitare_Re3.wav` | D3 – 146.8 Hz | 289.8 Hz (2nd harmonic) | **145.0 Hz** | D3 (−21 cents) |
| `Guitare_Sol4.wav` | G3 – 196.0 Hz | 385.1 Hz (2nd harmonic) | **192.6 Hz** | G3 (−30 cents) |
| `Guitare_Si4.wav` | B3 – 246.9 Hz | 245.5 Hz | **245.8 Hz** | B3 (−8 cents) |
| `Guitare_Mi6.wav` | E4 – 329.6 Hz | 327.8 Hz | **327.8 Hz** | E4 (−9 cents) |
| `Guitare_NoteTest_Do2.wav` | C3 – 130.8 Hz | 260.8 Hz (2nd harmonic) | **130.7 Hz** | C3 (−2 cents) |
| `Guitare_NoteInconnue.wav` | ? | 163.8 Hz | **163.8 Hz** | E3 (−10 cents) |

*(Note names in English notation, A4 = 440 Hz. The script prints them in French notation, La3 = 440 Hz.)*

![Detected frequency per recording](images/resultats.png)

**What this shows**

- On a plucked string, the fundamental is often **not** the loudest peak: for 5 of the 8 recordings the dominant peak is the 2nd or 3rd harmonic. The dominant-peak method would have identified the test C3 as a B3.
- HPS recovers the correct fundamental for every recording. The test note is correctly found to be a C3, which matches none of the open strings.
- The unknown note is an **E3** (163.8 Hz), one octave between the low and high E strings, so it is a fretted note, not an open string.
- All strings are slightly flat (−8 to −39 cents): the guitar was a little under-tuned when recorded.

## Files

| File | Content |
|---|---|
| `reconnaissance_note_fft.py` | Full script: signal reading, plots, FFT, dominant peak, HPS, note identification |
| `Guitare_*.wav` | The 8 recordings (6 open strings, 1 test note, 1 unknown note) |
| `images/` | Figures used in this README |
| `requirements.txt` | Python dependencies |

## How to run

```bash
pip install -r requirements.txt
```

Run it in **Jupyter**, in the repository folder (audio playback uses `IPython.display`):

```python
%run reconnaissance_note_fft.py
```

For each recording the script plays the sound, plots the time signal and the spectrum, prints both frequencies and the detected note, then compares the test and unknown notes with the open strings.

## Possible improvements

- Compare against every note of the fretboard, not only the open strings.
- Refine the peak frequency by parabolic interpolation (resolution is limited to 1/T, about 0.2–0.4 Hz here).
- Analyse only the stable part of the signal, after the attack.

## Tools

Python · NumPy · SciPy · Matplotlib · Jupyter

---
Baroudi Hansali, mechanical engineering student (modelling and simulation).
