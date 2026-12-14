import os
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'fonts')
MAP = {
 'Inter-Regular': 'Inter-Regular', 'Inter-Medium': 'Inter-Medium', 'Inter-SemiBold': 'Inter-SemiBold', 'Inter-Bold': 'Inter-Bold',
 'Inter-ExtraBold': 'Inter-ExtraBold', 'Inter-Thin': 'InterTL-Thin', 'Inter-Light': 'InterTL-Light', 'Inter-Black': 'InterTL-Black',
 'Inter-Display': 'InterTL-Display', 'Inter-DisplayBold': 'InterTL-DisplayBold',
 'Mono': 'IBMPlexMono-Medium', 'MonoR': 'IBMPlexMono-Regular', 'Serif': 'IBMPlexSerif-Regular', 'Serif-Bold': 'IBMPlexSerif-Bold',
 'Serif-Italic': 'IBMPlexSerif-Italic', 'DMSerif': 'DMSerifDisplay-Regular', 'Abril': 'AbrilFatface-Regular', 'Bebas': 'BebasNeue-Regular',
 'SpaceMono': 'SpaceMono-Regular', 'SpaceMono-Bold': 'SpaceMono-Bold', 'Pacifico': 'Pacifico-Regular', 'ArchivoBlack': 'ArchivoBlack-Regular',
 'Instrument': 'InstrumentSerif-Regular', 'Instrument-Italic': 'InstrumentSerif-Italic', 'Poppins-Bold': 'Poppins-Bold', 'Poppins': 'Poppins-Regular',
 'Arvo-Bold': 'Arvo-Bold', 'Arvo': 'Arvo-Regular', 'Courier': 'CourierPrime-Regular', 'Fredoka': 'FredokaTL-SemiBold', 'Caveat': 'CaveatTL',
 'Playfair': 'PlayfairTL-Bold', 'SpaceGrotesk': 'SpaceGroteskTL', 'Oswald': 'OswaldTL', 'Garamond': 'GaramondTL', 'Garamond-OSF': 'GaramondTLOSF', 'Garamond-LF': 'GaramondTLLF', 'Garamond-SC': 'GaramondTLSC', 'Lora': 'LoraTL',
}
for k, v in MAP.items():
    pdfmetrics.registerFont(TTFont(k, os.path.join(F, v + '.ttf')))
