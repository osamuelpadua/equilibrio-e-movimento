# Paletas de cada profissional, aplicadas sobre a base bordô/dourado de assets/style.css.
# Cada entrada troca uma cor da base pela cor equivalente da paleta pessoal.
# Cores que não estão aqui (branco, preto, cores do Google) ficam como estão.
import re

# Dr. Dorivaldo: marrom, bege, café, off-white e champagne (#382820 #70513F #AC9078 #D9C6B0 #F5EFE6),
# com dourado suave só nos detalhes. Nada muito saturado.
DORIVALDO = {
    # escuros (bordô -> café)
    '3A0618': '382820', '2A0411': '2A1E18', '1E030B': '1D1511', '2A0712': '2A1E18',
    '3D0F1E': '3E2D24', '5C0A28': '4D382D', '6E0B2F': '70513F', '3C0E18': '3A2A21',
    '3C1E0C': '3A2A1E', '140608': '140E0B', '281A16': '2A1E18', '050A14': '1D1511', '0A101C': '1D1511',
    # dourados (mais suaves)
    'D4B05A': 'C9A96E', 'E3CB86': 'DDC79F', '8A6A1C': '7D6038', '9A7B22': '8C6E45', 'C29B3A': 'B8965E',
    'EED9A0': 'E8D7B4', 'E3C77A': 'D8BF8F', 'FFF1B8': 'F6EACB', '5A4300': '4E3B22', 'B38D58': 'AC9078',
    '9C7646': '8E6E52', 'F0E0BE': 'EEE2CC', 'ECC88C': 'E2CAA2', 'D6A050': 'C9A270', 'D6AA60': 'CDAA78',
    'FFE2AA': 'F3E2C4',
    # claros (bege, off-white, champagne)
    'FBF6EF': 'F8F3EC', 'F7F0E6': 'F5EFE6', 'F8EFE3': 'F1E8DC', 'EADBC8': 'D9C6B0', 'F2E6D8': 'ECE1D3',
    'FDF9F3': 'FAF7F2', 'E3CBB4': 'D9C6B0', 'EADCCB': 'EADFD0', 'F6F7F4': 'F5EFE6',
    # textos e neutros
    '4A3A33': '43352D', '7E5C47': '70513F', '9C8475': '957C66', '6E4430': '70513F',
}

# Dra. Geovana: café, rosé queimado, nude, champagne e off-white
# (#624B42 #AE8581 #CFB3A1 #D9C8AA #F5EFE8). O rosé assume o papel do dourado.
GEOVANA = {
    # escuros (bordô -> café)
    '3A0618': '4F3C35', '2A0411': '3D2E28', '1E030B': '2B201C', '2A0712': '3D2E28',
    '3D0F1E': '5A453D', '5C0A28': '624B42', '6E0B2F': '8A645F', '3C0E18': '4A3630',
    '3C1E0C': '4A3630', '140608': '1E1613', '281A16': '3D2E28', '050A14': '2B201C', '0A101C': '2B201C',
    # dourados -> rosé queimado e nude
    'D4B05A': 'C49A92', 'E3CB86': 'E2C6BB', '8A6A1C': '87595A', '9A7B22': '956660', 'C29B3A': 'B5857D',
    'EED9A0': 'EBD8CE', 'E3C77A': 'D8B3A8', 'FFF1B8': 'F7E8E1', '5A4300': '5A3B38', 'B38D58': 'AE8581',
    '9C7646': '93706A', 'F0E0BE': 'EFE2DA', 'ECC88C': 'E3C2B5', 'D6A050': 'C8968C', 'D6AA60': 'CDA49A',
    'FFE2AA': 'F5DDD3',
    # claros (nude, champagne, off-white)
    'FBF6EF': 'F9F4EF', 'F7F0E6': 'F5EFE8', 'F8EFE3': 'F2E7E0', 'EADBC8': 'E3D0C4', 'F2E6D8': 'EFE3DA',
    'FDF9F3': 'FBF8F5', 'E3CBB4': 'CFB3A1', 'EADCCB': 'EEDFD6', 'F6F7F4': 'F5EFE8',
    # textos e neutros
    '4A3A33': '4A3B36', '7E5C47': '7A5F57', '9C8475': '977F77', '6E4430': '6E4E47',
}

_HEX = re.compile(r'(#|%23)([0-9a-fA-F]{6})\b')
_RGB = re.compile(r'(rgba?\(\s*)(\d+)\s*,\s*(\d+)\s*,\s*(\d+)')


def tematizar(texto, mapa):
    """Troca as cores da base pelas da paleta, em hex (#RRGGBB, também %23RRGGBB dentro de SVG em data URL) e em rgb()/rgba()."""
    def hx(m):
        novo = mapa.get(m.group(2).upper())
        return m.group(1) + novo if novo else m.group(0)

    def rgb(m):
        chave = '%02X%02X%02X' % tuple(int(m.group(i)) for i in (2, 3, 4))
        novo = mapa.get(chave)
        if not novo:
            return m.group(0)
        r, g, b = (int(novo[i:i + 2], 16) for i in (0, 2, 4))
        return f'{m.group(1)}{r}, {g}, {b}'

    return _RGB.sub(rgb, _HEX.sub(hx, texto))
