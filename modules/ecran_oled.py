from luma.core.interface.serial import i2c
from luma.core.render import canvas
from luma.oled.device import sh1106

serial = i2c(port=1, address=0x3C)
device = sh1106(serial, width=128, height=128)

def afficher(frequence, volume):
    """Affiche les informations du theremine."""
    with canvas(device) as draw:
        draw.text((5, 5), "THEREMINE", fill=255)
        draw.text((5, 55), f"Freq : {frequence:.1f} Hz", fill=255)
        draw.text((5, 75), f"Volume : {volume} %", fill=255)
