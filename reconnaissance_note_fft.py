"""
Reconnaissance d'une note de guitare par FFT.

Lit des enregistrements WAV des 6 cordes à vide, calcule leur spectre par FFT,
extrait la fréquence dominante de chaque note, puis compare un son de test
(et une note mystère) à cette référence.

Prévu pour être exécuté dans Jupyter (lecture audio avec IPython.display).
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.fft import fft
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


def analyser(son):
    """Écoute, trace et renvoie la fréquence fondamentale d'un fichier."""
    chemin_son = os.path.join(dossier_enregistrements, son)
    display(Audio(chemin_son))
    afficher_signal_temporel(chemin_son)
    afficher_spectre(chemin_son)
    f0 = identifier_frequence_fondamentale(chemin_son)
    print(f"Fréquence fondamentale de {son}: {f0:.1f} Hz")
    return f0


def comparer(nom, f_inconnue, references, noms_references):
    """Compare une fréquence aux fréquences de référence (tolérance 10 %)."""
    print(f"\n--- Comparaison de {nom} ---")
    trouve = False
    for i, (f_ref, nom_ref) in enumerate(zip(references, noms_references)):
        if np.isclose(f_inconnue, f_ref, rtol=0.1):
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
