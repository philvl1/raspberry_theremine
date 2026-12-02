#!/bin/env python

from capteurs.capteur_ultrason import CapteurUltrason
from theremine import Theremine

def main():
    
    PIN_ULTRASON = 5

    capteur_distance = CapteurUltrason(pin=PIN_ULTRASON, distance_min=3.0, distance_max=45.0)

    theremine = Theremine(capteur_ultrason=capteur_distance, delai_boucle=0.1)
    theremine.demarrer()


if __name__ == "__main__":
    main()




