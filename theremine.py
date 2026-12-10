import time
from modules import convertisseur_frequence
from modules.capteur_ultrason import CapteurUltrason
from modules.capteur_rotary import CapteurRotary
from modules.speaker_plus import SpeakerPlus

from modules.convertisseur_frequence import ConvertisseurFrequence


class Theremine:
    """ """

    def __init__(self, capteur_ultrason: CapteurUltrason, capteur_rotary: CapteurRotary, speaker: SpeakerPlus, convertisseur: ConvertisseurFrequence, delai_boucle: float = 0.05):
        """ """

        self.capteur_ultrason = capteur_ultrason
        self.capteur_rotary = capteur_rotary
        self.convertisseur = convertisseur
        self.speaker = speaker

        self.delai_boucle = delai_boucle
        self.running = False
        

        # test

    def executer_cycle(self) -> None:
        """ """

        distance = self.capteur_ultrason.lire_distance_main()
        volume = self.capteur_rotary.lire_volume()

        if distance is not None:
            frequence = self.convertisseur.distance_vers_frequence(distance)
            self.speaker.jouer_frequence(frequence, volume=volume)
            print(f"Main détecté à {distance:5.1f} cm, Fréquence : {frequence:6.1f} Hz, Volume : {volume:3d}%")
        else:
            self.speaker.couper_son()
            print(f"Pas de main détecté -> Son Coupé")

    def demarrer(self) -> None:
        """ """

        self.running = True
        print(
            "Thérémine démarré. Approchez votre main du capteur (Ctrl+C pour quitter)"
        )

        try:
            while self.running:
                self.executer_cycle()
                time.sleep(self.delai_boucle)

        except KeyboardInterrupt:
            print("\nInterruption.")

        finally:
            self.arreter()

    def arreter(self) -> None:
        """ """

        self.running = False
        self.speaker.nettoyer()
        print("Thérémine arrêté")
