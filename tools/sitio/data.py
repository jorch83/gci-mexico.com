"""Datos del sitio público: hoteles por ciudad, eventos y contacto.
Se usan igual en español e inglés; lo que se traduce está en textos.py."""

# Ciudades del carrusel «Hoteles con convenio»: clave, recinto de referencia y página de tarifas
CIUDADES = [
    dict(clave='mty', recinto='Cintermex', evento='rotaria', hoteles=[
        dict(nombre='Holiday Inn Parque Fundidora', img='img/17c8c621ca3cba551b3cbc93f8490add.jpg', alt='Holiday Inn Parque Fundidora', km='0.3 km', zona='Parque Fundidora'),
        dict(nombre='Crowne Plaza Monterrey', img='img/5bd249ee78cb6580b4494d45557f6d19.jpg', alt='Crowne Plaza Monterrey', km='3.9 km', zona='Centro de Monterrey'),
        dict(nombre='Antarisuite Cintermex', img='img/e97d8c06eb718c8b8160dfce5357d50f.jpg', alt='Antarisuite Cintermex', km='0.3 km', zona='Cintermex · Parque Fundidora'),
        dict(nombre='Holiday Inn Express Fundidora', img='img/575373fc22306a36a1b5e3d35e711363.jpg', alt='Holiday Inn Express Fundidora', km='0.3 km', zona='Parque Fundidora'),
        dict(nombre='TRU by Hilton Fundidora', img='img/951e2741e119f7f7995dc3ab256d3334.jpg', alt='TRU by Hilton Fundidora', km='0.6 km', zona='Parque Fundidora'),
        dict(nombre='Fiesta Inn Fundidora', img='img/d4017b056060395643aa73cba2d0df6e.jpg', alt='Fiesta Inn Fundidora', km='2.6 km', zona='Parque Fundidora'),
        dict(nombre='One y Fiesta Inn Tecnológico', img='img/de1a80bfeac7e13d99b6deafe6115e19.jpg', alt='One y Fiesta Inn Tecnológico', km='3.6 km', zona='Zona Tecnológico'),
        dict(nombre='SAFI Centro, Valle y Metropolitan', img='img/da2ae10041d05307ca50f817b44a3faa.png', alt='SAFI Metropolitan', km='4–7 km', zona='Centro y San Pedro'),
    ]),
    dict(clave='cdmx', recinto='Centro Banamex', evento='ahr2027', hoteles=[
        dict(nombre='Fiesta Americana México Toreo', img='img/6b7564c633ad3e54c2bb5ffd2984e401.jpg', alt='Fiesta Americana México Toreo', km='2.2 km', zona='Zona Toreo'),
        dict(nombre='Courtyard México Toreo', img='img/5c47d390cda0145e88bfb301cfaf70de.jpg', alt='Courtyard México Toreo', km='2.8 km', zona='Zona Toreo'),
        dict(nombre='Novotel México Toreo', img='img/b0b0b4da7fd4c2059b537c8ccf8fc135.png', alt='Novotel México Toreo', km='3.7 km', zona='Zona Toreo'),
        dict(nombre='Holiday Inn Express Toreo', img='img/ec76df4489a148f32b249447f2b03d54.png', alt='Holiday Inn Express Toreo', km='3.7 km', zona='Zona Toreo'),
        dict(nombre='Fiesta Inn Naucalpan', img='img/a4ee610d80264e2149fee3503c0a0eee.png', alt='Fiesta Inn Naucalpan', km='5.8 km', zona='Naucalpan'),
        dict(nombre='Presidente InterContinental Polanco', img='img/79df6e43dd91cea6aa412c090e9d14f2.jpg', alt='Presidente InterContinental Polanco', km='4.6 km', zona='Polanco'),
        dict(nombre='Hyatt Regency México', img='img/75c56867d96fe07901a984767bef4aa1.jpg', alt='Hyatt Regency México', km='4.6 km', zona='Polanco'),
        dict(nombre='Alteza Polanco', img='img/186a27966071efcfcec0dc070e6597d8.jpg', alt='Alteza Polanco', km='1.7 km', zona='Polanco'),
        dict(nombre='Grand Fiesta Americana Chapultepec', img='img/4a83a285f550529d03fc84e0c607c118.jpg', alt='Grand Fiesta Americana Chapultepec', km='6.6 km', zona='Chapultepec'),
        dict(nombre='Fiesta Americana Reforma', img='img/ff133fe90d222ac5fb561ccf1ede2d51.jpg', alt='Fiesta Americana Reforma', km='9.5 km', zona='Reforma'),
        dict(nombre='Fiesta Inn Insurgentes Viaducto', img='img/1679296928612a48ce3361a02fc9d4c1.jpg', alt='Fiesta Inn Insurgentes Viaducto', km='9.3 km', zona='Insurgentes – Viaducto'),
    ]),
    dict(clave='gdl', recinto='Expo Guadalajara', evento=None, hoteles=[
        dict(nombre='Barceló Guadalajara', img='img/5a39f8af7c03a3d851a6267a906e8405.jpg', alt='Barceló Guadalajara', km='0.3 km', zona='Zona Expo'),
        dict(nombre='The Westin Guadalajara', img='img/25f6931487f8b516c42971aa92bdea2d.jpg', alt='The Westin Guadalajara', km='0.3 km', zona='Zona Expo'),
        dict(nombre='Guadalajara Plaza Expo', img='img/dabecae0a56178a3b1f078ff0d5bf583.jpg', alt='Guadalajara Plaza Expo', km='0.3 km', zona='Zona Expo'),
        dict(nombre='Ibis Guadalajara Expo', img='img/d60c66a171b91a52e90eefe1ad9a862a.jpg', alt='Ibis Guadalajara Expo', km='0.3 km', zona='Zona Expo'),
        dict(nombre='City Express Plus Guadalajara Expo', img='img/832c8182f841ddb45a21c263d0e8cf7b.jpg', alt='City Express Plus Guadalajara Expo', km='0.8 km', zona='Zona Expo'),
        dict(nombre='Fiesta Inn y One Guadalajara Expo', img='img/584510774cb70657d69d9176589735a6.jpg', alt='Fiesta Inn y One Guadalajara Expo', km='0.7–1.1 km', zona='Zona Expo'),
        dict(nombre='Fiesta Americana Guadalajara', img='img/085df0406d54a9f48604dc08fc60b13e.jpg', alt='Fiesta Americana Guadalajara', km='3 km', zona='Minerva'),
        dict(nombre='Voco Guadalajara Expo', img='img/3e416666ff905aed234e7b452a41fa09.jpg', alt='Voco Guadalajara Expo', km='0.4 km', zona='Zona Expo'),
        dict(nombre='Hampton by Hilton Guadalajara Expo', img='img/00cab5145bcdd3a621b746280507fc29.jpg', alt='Hampton by Hilton Guadalajara Expo', km='1.2 km', zona='Zona Expo'),
        dict(nombre='RIU Guadalajara Plaza', img='img/261cdb76f02aaa97cedd3252dd47b902.jpg', alt='RIU Guadalajara Plaza', km='1.9 km', zona='Minerva'),
        dict(nombre='Indigo Guadalajara Expo', img='img/dab2997e28ba9da48ca5eff4e00b534c.jpg', alt='Indigo Guadalajara Expo', km='1.4 km', zona='Zona Expo'),
    ]),
]

# Cadenas hoteleras (texto, sin logo)
CADENAS = ['Fiesta Americana', 'Holiday Inn', 'Hilton', 'Marriott', 'Hyatt', 'InterContinental', 'Novotel', 'Barceló']

# Logos de eventos atendidos
LOGOS = [
    ('img/f22f8ef2def944ad0ace49bd7f2b6334.png', 'Expo Manufactura'),
    ('img/351cecc92945fb79da57786be081bfb1.png', 'Expo Carnes y Lácteos'),
    ('img/8a4335909d5110408dc22cf2d6943ba4.png', 'Plastimagen'),
    ('img/979bd17d9fac53e3032671965bdb540d.png', 'INA PAACE Automechanika'),
    ('img/94783767f34bbb87eb0b438e16b3c434.png', 'The Green Expo'),
    ('img/b77e4c3838f5537feed4fc8e94d9c707.png', 'Expo Mueble Internacional'),
    ('img/51a59fc6ac28f83c08c91f1fc61ba6ca.png', 'Convención Internacional de Minería'),
    ('img/059fb83451a8d3e9d19b2496d02345ec.png', 'Congreso Nacional de Anestesiología'),
]

# Empresas del grupo
GRUPO = ['MDY BPO & Contact Center', 'Exposiciones Industriales de México', 'Destinos de México']
