# Sternsucher

Web-App, die Sterne, Planeten, Mond und Sternbilder passend über das Kamerabild des Handys legt.

- `index.html`: die fertige App in einer Datei (identisch mit `sternsucher.html`)
- `app.template.html`: Quelltext
- `build.py`: baut den Sternkatalog ein (`python3 build.py <d3-celestial/data>`, danach `cp sternsucher.html index.html`)

Kamera und Lagesensor funktionieren nur über https, zum Beispiel mit GitHub Pages.

Sternkatalog und Sternbildlinien: [d3-celestial](https://github.com/ofrohn/d3-celestial), Copyright (c) 2015 Olaf Frohn, BSD-3-Clause.
Planetenbahnen nach Paul Schlyter.
