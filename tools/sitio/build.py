"""Genera el sitio público (Tailwind + Alpine) en la raíz del repositorio.

Uso:   python tools/sitio/build.py
Requiere: Jinja2 (pip install jinja2) y el CLI standalone de Tailwind v4
(https://github.com/tailwindlabs/tailwindcss/releases). Se busca, en orden:
la variable TAILWIND, «tailwindcss» en el PATH, un tailwindcss* en esta carpeta
o el del administrador en ../gci-wireframes/tools/admin/.

Salida: un HTML por página e idioma, css/app.css, js/app.js y js/alpine.min.js.
"""
import glob, os, shutil, subprocess, sys
from jinja2 import Environment, FileSystemLoader, StrictUndefined

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import data, textos, textos_sub

# Páginas convertidas: plantilla, textos y archivo de salida por idioma.
# Las que no están aquí siguen siendo el prototipo original de Cynthia.
PAGINAS = [
    dict(plantilla='pages/inicio.html', textos=textos.INICIO,
         salida={'es': 'index.html', 'en': 'index-en.html'}, inicio=''),
]
# Páginas internas (layout_sub.html). «contacto» es el destino del botón CONTACTO.
for nombre, archivo, contacto in [('nosotros', 'Nosotros', '#contacto'), ('servicios', 'Servicios', None),
                                  ('tecnologia', 'Tecnologia', None), ('reservar', 'Reservar', None),
                                  ('rotaria', 'Rotaria', None), ('legal', 'Legal', None)]:
    PAGINAS.append(dict(plantilla='pages/%s.html' % nombre, textos=getattr(textos_sub, nombre.upper()),
                        salida={'es': archivo + '.html', 'en': archivo + '-en.html'},
                        inicio=None, contacto=contacto))


def tailwind():
    candidatos = [os.environ.get('TAILWIND'), shutil.which('tailwindcss')]
    candidatos += sorted(glob.glob(os.path.join(HERE, 'tailwindcss*')))
    candidatos += sorted(glob.glob(os.path.join(ROOT, '..', 'gci-wireframes', 'tools', 'admin', 'tailwindcss*')))
    for c in candidatos:
        if c and os.path.isfile(c):
            return c
    sys.exit('No encontré el CLI de Tailwind. Indica su ruta en la variable TAILWIND.')


def main():
    env = Environment(loader=FileSystemLoader(os.path.join(HERE, 'templates')),
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    for p in PAGINAS:
        for lang, texto in p['textos'].items():
            t = dict(textos.COMUN[lang], **texto)
            html = env.get_template(p['plantilla']).render(
                t=t, inicio=t['url_inicio'] if p['inicio'] is None else p['inicio'], contacto=p.get('contacto') or t['url_inicio'] + '#contacto', url_es=p['salida']['es'], url_en=p['salida']['en'],
                ciudades=data.CIUDADES, cadenas=data.CADENAS, logos=data.LOGOS, grupo=data.GRUPO)
            destino = os.path.join(ROOT, p['salida'][lang])
            with open(destino, 'w', encoding='utf-8', newline='\n') as f:
                f.write(html)
            print('  ', p['salida'][lang])

    os.makedirs(os.path.join(ROOT, 'js'), exist_ok=True)
    shutil.copy(os.path.join(HERE, 'vendor', 'alpine.min.js'), os.path.join(ROOT, 'js', 'alpine.min.js'))
    shutil.copy(os.path.join(HERE, 'src', 'app.js'), os.path.join(ROOT, 'js', 'app.js'))

    subprocess.run([tailwind(), '-i', os.path.join(HERE, 'src', 'app.css'),
                    '-o', os.path.join(ROOT, 'css', 'app.css'), '--minify'], check=True, cwd=HERE)
    print('   css/app.css')


if __name__ == '__main__':
    main()
