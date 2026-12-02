# Guitar note recognition by FFT (Python)

Identify a guitar note from a recorded sound, using the Fast Fourier Transform.

## Principle

1. **Read** recorded WAV signals of the six open strings (E2, A2, D3, G3, B3, E4).
2. **Plot** each signal in the time domain.
3. **Compute the spectrum** with the FFT (`scipy.fft`) and keep the positive frequencies.
4. **Extract the fundamental frequency**, taken as the dominant peak of the spectrum.
5. **Identify an unknown note**: compare its frequency to the six reference strings with a 10 % tolerance.

The same chain (time signal → FFT → peak detection → interpretation) is what you use for vibration analysis and post-processing measured or simulated dynamic responses.

## Files

| File | Content |
|---|---|
| `reconnaissance_note_fft.py` | Full script: signal reading, plots, FFT, comparison |
| `requirements.txt` | Python dependencies |

The `.wav` recordings expected by the script are:
`Guitare_Mi1.wav`, `Guitare_La2.wav`, `Guitare_Re3.wav`, `Guitare_Sol4.wav`, `Guitare_Si4.wav`, `Guitare_Mi6.wav`, `Guitare_NoteTest_Do2.wav`, `Guitare_NoteInconnue.wav`.

## How to run

```bash
pip install -r requirements.txt
```

Put the `.wav` files in the same folder as the script, then run it in **Jupyter** (audio playback uses `IPython.display`):

```python
%run reconnaissance_note_fft.py
```

## Results

For each note, the script plays the sound, plots the time signal and the spectrum, then prints the detected frequency and whether the test note matches one of the open strings.

<!-- Ajoute ici une capture d'un spectre, par ex. : ![Spectre](images/spectre_La2.png) -->

## Limits and possible improvements

- The dominant peak is not always the fundamental (a harmonic can be stronger): a harmonic product spectrum or autocorrelation method would be more robust.
- Apply a window (Hann) before the FFT to reduce spectral leakage.
- Extend the reference to all notes of the fretboard instead of only the open strings.

## Tools

Python · NumPy · SciPy · Matplotlib · Jupyter

---
Baroudi Hansali, mechanical engineering student (modelling and simulation).
