"""
Reconnaissance d'une note de guitare par FFT.

Lit des enregistrements WAV des 6 cordes à vide, calcule leur spectre par FFT,
extrait la fréquence fondamentale de chaque note, puis identifie un son de test
et une note mystère.

Deux méthodes sont comparées :
  - pic dominant du spectre (méthode initiale) : souvent une harmonique ;
  - Harmonic Product Spectrum (HPS) : retrouve la vraie fondamentale.

Prévu pour être exécuté dans Jupyter (lecture audio avec IPython.display).
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.fft import fft, rfft, rfftfreq
from IPython.display import Audio, display

# Définir le dossier contenant les enregistrements audio
dossier_enregistrements = os.getcwd()

# Noms de fichiers
premier_son = 'Guitare_Mi1.wav'
deuxieme_son = 'Guitare_La2.wav'
troisieme_son = 'Guitare_Re3.wav'
quatrieme_son = 'Guitare_Sol4.wav'
cinquieme_son = 'Guitare_Si4.wav'
sixieme_son = 'Guitare_Mi6.wav'
son_test = 'Guitare_NoteTest_Do2.wav'      # Son de test
son_mystere = 'Guitare_NoteInconnue.wav'   # La note mystère


def lire_signal(chemin_fichier_audio):
    """Lit un fichier WAV et renvoie (taux d'échantillonnage, signal mono)."""
    taux_echantillonnage, signal = wavfile.read(chemin_fichier_audio)
    if signal.ndim > 1:          # enregistrement stéréo -> on garde un canal
        signal = signal[:, 0]
    return taux_echantillonnage, signal


# Fonction pour afficher le signal temporel
def afficher_signal_temporel(chemin_fichier_audio):
    taux_echantillonnage, signal = lire_signal(chemin_fichier_audio)

    plt.figure(figsize=(10, 4))
    temps = np.arange(len(signal)) / taux_echantillonnage
    plt.plot(temps, signal)
    plt.title('Signal Temporel - ' + os.path.basename(chemin_fichier_audio))
    plt.xlabel('Temps (secondes)')
    plt.ylabel('Amplitude')
    plt.show()


# Fonction pour afficher le spectre (fréquences positives uniquement)
def afficher_spectre(chemin_fichier_audio):
    taux_echantillonnage, signal = lire_signal(chemin_fichier_audio)

    spectre = fft(signal)
    freq = np.fft.fftfreq(len(signal), d=1 / taux_echantillonnage)
    positives = freq > 0

    plt.figure(figsize=(10, 4))
    plt.plot(freq[positives], np.abs(spectre[positives]))
    plt.title('Spectre - ' + os.path.basename(chemin_fichier_audio))
    plt.xlabel('Fréquence (Hz)')
    plt.ylabel('Amplitude du spectre')
    plt.show()


# Fonction pour identifier la fréquence fondamentale (pic dominant du spectre)
def identifier_frequence_fondamentale(chemin_fichier_audio):
    taux_echantillonnage, signal = lire_signal(chemin_fichier_audio)

    spectre = fft(signal)
    freq = np.fft.fftfreq(len(signal), d=1 / taux_echantillonnage)

    freq_positives = freq[freq > 0]
    spectre_positif = spectre[freq > 0]

    indice_max = np.argmax(np.abs(spectre_positif))
    frequence_fondamentale = freq_positives[indice_max]

    return frequence_fondamentale


# Méthode HPS : on multiplie le spectre par ses versions compressées (x2, x3, x4).
# Les harmoniques f0, 2f0, 3f0... se superposent toutes en f0, qui ressort nettement.
def identifier_frequence_hps(chemin_fichier_audio, n_harmoniques=4, fmin=60, fmax=1000):
    taux_echantillonnage, signal = lire_signal(chemin_fichier_audio)
    signal = signal.astype(float) * np.hanning(len(signal))   # fenêtre de Hann

    spectre = np.abs(rfft(signal))
    freq = rfftfreq(len(signal), d=1 / taux_echantillonnage)

    longueur = len(spectre) // n_harmoniques
    produit = spectre[:longueur].copy()
    for k in range(2, n_harmoniques + 1):
        produit *= spectre[::k][:longueur]

    plage = (freq[:longueur] > fmin) & (freq[:longueur] < fmax)
    return freq[:longueur][plage][np.argmax(produit[plage])]


NOMS_NOTES = ['Do', 'Do#', 'Ré', 'Ré#', 'Mi', 'Fa', 'Fa#', 'Sol', 'Sol#', 'La', 'La#', 'Si']


def nom_note(frequence):
    """Note tempérée la plus proche (La3 = 440 Hz) et écart en cents."""
    midi = 69 + 12 * np.log2(frequence / 440)
    midi_proche = int(round(midi))
    ecart_cents = 100 * (midi - midi_proche)
    octave = midi_proche // 12 - 2          # notation française : La3 = 440 Hz
    return f"{NOMS_NOTES[midi_proche % 12]}{octave}", ecart_cents


def analyser(son):
    """Écoute, trace et renvoie la fréquence fondamentale d'un fichier."""
    chemin_son = os.path.join(dossier_enregistrements, son)
    display(Audio(chemin_son))
    afficher_signal_temporel(chemin_son)
    afficher_spectre(chemin_son)
    f_pic = identifier_frequence_fondamentale(chemin_son)
    f0 = identifier_frequence_hps(chemin_son)
    note, cents = nom_note(f0)
    print(f"{son}: pic dominant = {f_pic:.1f} Hz | fondamentale (HPS) = {f0:.1f} Hz"
          f" -> {note} ({cents:+.0f} cents)")
    return f0


def comparer(nom, f_inconnue, references, noms_references):
    """Compare une fréquence aux cordes à vide (tolérance 3 %, soit un demi-ton environ)."""
    print(f"\n--- Comparaison de {nom} ---")
    trouve = False
    for i, (f_ref, nom_ref) in enumerate(zip(references, noms_references)):
        if np.isclose(f_inconnue, f_ref, rtol=0.03):
            print(f"{nom} correspond au {i+1}e son ({nom_ref}).")
            trouve = True
        else:
            print(f"{nom} ne correspond pas au {i+1}e son ({nom_ref}).")
    if not trouve:
        print(f"Aucune corde à vide ne correspond à {nom}.")


if __name__ == "__main__":
    references = [premier_son, deuxieme_son, troisieme_son,
                  quatrieme_son, cinquieme_son, sixieme_son]

    # Fréquences fondamentales des 6 cordes à vide
    freq_fondamentales = [analyser(son) for son in references]

    # Son de test
    f_test = analyser(son_test)
    comparer(son_test, f_test, freq_fondamentales, references)

    # Note mystère
    f_mystere = analyser(son_mystere)
    comparer(son_mystere, f_mystere, freq_fondamentales, references)
