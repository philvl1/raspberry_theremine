#!/bin/env python

from modules import capteur_ultrason
from modules.capteur_ultrason import CapteurUltrason
from modules.capteur_rotary import CapteurRotary
from modules.convertisseur_frequence import ConvertisseurFrequence
from modules.speaker_plus import SpeakerPlus
from theremine import Theremine


def main():

    PIN_ULTRASON = 5  # Port D5 (Capteur Ultrason)
    CANAL_ROTARY = 0  # Port A0 (Portentiomètre)
    PIN_SPEAKER = 12  # Port PWM (Speaker Plus)

    DISTANCE_MIN = 3.0
    DISTANCE_MAX = 45.0

    capteur_distance = CapteurUltrason(
        pin=PIN_ULTRASON,
        distance_min=DISTANCE_MIN,
        distance_max=DISTANCE_MAX,
    )

    capteur_volume = CapteurRotary(
        canal=CANAL_ROTARY,
        inverser=False,
    )

    convertisseur = ConvertisseurFrequence(
        distance_min=DISTANCE_MIN,
        distance_max=DISTANCE_MAX,
        freq_min=220,  # La3 = 220, La2,
        freq_max=880.0,  # La5 = 880, La6 = 7040
        inverser=True,
    )

    speaker = SpeakerPlus(pin=PIN_SPEAKER)

    theremine = Theremine(
        capteur_ultrason=capteur_distance,
        capteur_rotary=capteur_volume,
        speaker=speaker,
        convertisseur=convertisseur,
        delai_boucle=0.1,  # 0.01 son lisse, 0.05, 0.1 effet arpege
    )

    theremine.demarrer()


if __name__ == "__main__":
    main()
