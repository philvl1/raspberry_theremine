#!/bin/env python

from modules.capteur_ultrason import CapteurUltrason
from modules.convertisseur_frequence import ConvertisseurFrequence
from modules.speaker_plus import SpeakerPlus
from theremine import Theremine


def main():

    PIN_ULTRASON = 5
    PIN_SPEAKER = 12

    DISTANCE_MIN = 3.0
    DISTANCE_MAX = 45.0

    capteur_distance = CapteurUltrason(
        pin=PIN_ULTRASON,
        distance_min=DISTANCE_MIN,
        distance_max=DISTANCE_MAX,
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
        speaker=speaker,
        convertisseur=convertisseur,
        delai_boucle=0.01, # 0.01 son lisse, 0.05, 0.1 effet arpege
    )

    theremine.demarrer()


if __name__ == "__main__":
    main()
