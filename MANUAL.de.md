# FitFlat — Anleitung

**[English version](MANUAL.md)**

FitFlat ist ein Browser-Werkzeug für Rahmenschutzfolie am Fahrrad. Du zeichnest die Decals direkt auf einen 3D-Rahmen, meist einen 3D-Scan des echten Rahmens; das Werkzeug wickelt jedes davon verzerrungsfrei ab, ordnet die Teile auf einem Bogen an und exportiert eine SVG für deinen Plotter oder Schneideplotter.

Öffne `index.html` in einem aktuellen Browser (Chrome, Edge, Safari, Firefox). Keine Installation nötig. Deine Arbeit bleibt auf deinem Rechner.

---

Der **?**-Knopf oben startet eine kurze Tour, die auf die wichtigsten Bedienelemente zeigt: 3D-Ansicht, Zeichnen, Bearbeiten und die drei Reiter Decals, Ansicht und Bogen. Beim ersten Besuch erscheint sie von selbst.

## Inhalt

- [Schnellstart mit einem Scan](#schnellstart-mit-einem-scan)

1. [Die Oberfläche](#1-die-oberfläche)
2. [Einen Rahmen laden](#2-einen-rahmen-laden)
3. [In der 3D-Ansicht bewegen](#3-in-der-3d-ansicht-bewegen)
4. [Decals zeichnen](#4-decals-zeichnen)
5. [Punkte bearbeiten](#5-punkte-bearbeiten)
6. [Verschieben, Drehen, Skalieren](#6-verschieben-drehen-skalieren)
7. [Spiegelmodus](#7-spiegelmodus)
8. [Schneiden](#8-schneiden)
9. [Decals kombinieren](#9-decals-kombinieren)
10. [SVG-Grafik importieren](#10-svg-grafik-importieren)
11. [Die Decal-Liste](#11-die-decal-liste)
12. [Bogen und Export](#12-bogen-und-export)
13. [Projekte speichern](#13-projekte-speichern)
14. [Panels und Sprache](#14-panels-und-sprache)
15. [Tastenkürzel](#15-tastenkürzel)
16. [Tipps und Problemlösung](#16-tipps-und-problemlösung)

---

## Schnellstart mit einem Scan

1. **Exportiere** den Scan aus deiner Scanner-Software als **STL** in Millimetern (Einstellungen für EXStar Hub und andere: [Das Modell vorbereiten](#das-modell-vorbereiten-export-einstellungen)).
2. **Öffne** ihn in FitFlat, wähl **Millimeter**, drück **Automatisch ausrichten** und hak **Symmetrisch machen** an, wenn beide Seiten gleich sein sollen. Dann **Modell öffnen**.
3. **Zeichne** die Decals auf den Rahmen (Taste **D**). Mit **Spiegeln** folgt die andere Seite.
4. Prüf die **Dehnungsfarben**. Wo ein Teil rot ist, setz die vorgeschlagenen V-Kerben im Tab Bogen.
5. Wähl im Tab **Bogen** Folie und Bogengröße, dann **SVG herunterladen** (oder **DXF**) für deinen Plotter.

Noch kein Scan? **Rahmen aus Geometrie** baut einen Rahmen aus der Geometrietabelle eines Herstellers ([Abschnitt 2](#rahmen-aus-geometrie-bauen)).

---

## 1. Die Oberfläche

- **Obere Leiste** — der **Projektname**: anklicken für das Projektmenü (*Neues Projekt*, *Gespeichertes Projekt öffnen…*, *Speichern*, *Als neues Projekt speichern*, *Umbenennen…*, *Projektdatei öffnen (.json)…*, *Projektdatei herunterladen*, *Projekte und Vorlagen verwalten…*); darunter Modell und Größe. Rechts: **Importieren** (3D-Modell oder Scan, SVG-Grafik als Decals oder Referenzfoto), **Rahmen-Baukasten** (Rahmen aus Geometrie bauen; standardmäßig aus; unter **Einstellungen › Rahmen-Baukasten** einschalten, wenn kein Modell oder Scan des Rahmens vorliegt), **Neu** (ein neues Projekt: Rahmen bauen, 3D-Modell importieren oder mit einer gespeicherten Vorlage beginnen; hat das offene ungespeicherte Änderungen, fragt es vorher: *Speichern*, *Nicht speichern* oder *Abbrechen*), **Öffnen** (deine gespeicherten Projekte, Strg+O), **Speichern** (sein Pfeil: *Als neues Projekt speichern*, *Umbenennen…*, *Projektdatei herunterladen*), **Einstellungen**, in vier Gruppen (*Allgemein*: Sprache, Hinweise, wo Projekte liegen; *Aussehen*: Stil, Darstellung — wie das System, hell oder dunkel —, Akzentfarbe, Anordnung; *Maus und Tasten*: Navigation, Trackpad, Tastenkürzel; *Modellieren*: Modelleinheit, was nach dem Kombinieren passiert, Rahmen-Baukasten) und **?** (noch einmal den *Rundgang*, oder das *Handbuch*).
- **Werkzeuge** (links) — *Zeichnen*, *Bearbeiten*, *Schneiden*.
- **Werkzeugoptionen** (oben) — Rückgängig/Wiederholen und die Optionen des aktuellen Werkzeugs, dazu *Spiegeln*.
- **Hinweise** — der Tipp unten links zeigt, was der nächste Klick bewirkt, und die Felder erklären ihre Einstellungen. Mit **Hinweise** aus in den **Einstellungen** (Standard) ist der Tipp unten links ausgeblendet, und die Erklärung eines Felds erscheint, wenn du über seine Überschrift (oder die Export-Knöpfe) fährst. Das FitFlat-Logo öffnet fitflat.app. **Hilfe → Tastenkürzel** listet alle Tasten.
- **Seitenleiste** (rechts) mit drei Reitern, damit die 3D-Ansicht frei bleibt:
  - **Decals** — die Decal-Liste; beim Bearbeiten auch **Ausgewähltes Decal** (Verschieben per Zahl, Abstand zu den Rohrenden, Drehen, Größe, Versatz, Einrasten, In Bibliothek speichern) und **Punkte** (Punkttypen und Punktwerkzeuge, *Verschieben entlang*, *Drehen um*); dazu **Verlauf**.
  - **Ansicht** — *Ansicht von*, *Drehen*, *Ortho*, *Einpassen*, *Dehnung*, Rahmendeckkraft, *Raster*, *Referenzbild* und *Gespeicherte Ansichten*.
  - **Bogen** — Vorschau des Schneidebogens, *Größen*, *Folie*, Bogeneinstellungen und *SVG / DXF herunterladen*.

---

## 2. Einen Rahmen laden


### Eigenes Modell öffnen
**Öffnen** einer `.glb`-, `.gltf`-, `.obj`- oder `.stl`-Datei, oder die Datei auf die 3D-Ansicht ziehen. Das Fenster **Modellgröße prüfen** zeigt eine 3D-Vorschau des Modells, wie es geöffnet wird (Vorderseite des Rads nach rechts, aufrecht; ziehen zum Umsehen), und seine Größe in Millimetern, Zentimetern, Metern und Zoll, die erkannte Einheit ist markiert — wähle die, die die echte Größe ergibt. Liegt es falsch, dreh es mit **X**, **Y**, **Z** (je 90°, rot, grün, blau wie in Blender) oder drück **Aufrichten** (längste Seite entlang des Rads, dünnste quer); **Zurücksetzen** stellt die Ausrichtung der Datei wieder her. Die Größen ändern sich beim Drehen mit, und das Modell öffnet sich so, wie die Vorschau es zeigt. Alles (Decals, Dehnung, Schneidebogen) wird daraus gemessen, und eine falsche Einheit lässt auch das Zoomen falsch wirken. Später änderst du sie über *Modelleinheit* in der oberen Leiste. STL-Dateien werden mit Z nach oben gelesen, wie Blender und CAD-Programme sie exportieren.

**Scans: Automatisch ausrichten.** Ein Scan (EXStar Hub, Artec, Polycam …) liegt selten gerade, und seine Box ist nicht auf den Rahmen zentriert, deshalb landen gespiegelte Decals etwas daneben. Drück **Automatisch ausrichten**: FitFlat findet die echte Mittelebene des Rahmens, indem es beide Seiten vergleicht (kleine einseitige Teile wie Schaltauge, Bremsaufnahme oder Kabeleingänge werden ignoriert), stellt den Rahmen gerade, die Front nach rechts und das Tretlager nach unten, und richtet ihn an den Kettenstreben waagerecht aus. Das Spiegeln nutzt dann diese Ebene, nicht die Mitte der Box. Prüf die Vorschau: Zeigen Front oder Unterseite falsch herum, dreh mit **Z** (zweimal) oder **X** (zweimal). Die Dreiecke des Scans müssen links und rechts nicht zusammenpassen; gespiegelte Decals werden auf die Fläche der anderen Seite gelegt.

**Weitere Formate.** FitFlat öffnet auch `.fbx`, `.ply`, `.3mf` und `.dae` (Collada).
- **Punktwolken** (eine `.ply` ohne Flächen, `.pcd`, `.xyz`, `.pts` oder eine Textdatei mit x y z je Zeile): FitFlat baut zuerst eine Fläche aus den Punkten, was bei großen Scans ein paar Sekunden dauert. Prüfe sie vor dem Zeichnen: dünne oder fehlende Stellen des Scans bleiben offen.
- **.blend**-Dateien öffnen sich in der FitFlat-App, wenn Blender installiert ist: Blender macht im Hintergrund eine `.glb` daraus. Auf fitflat.app exportierst du stattdessen aus Blender: Datei → Exportieren → glTF 2.0 (.glb).

**Modell drehen.** Neben **90° drehen** (X, Y, Z), **Aufrecht** und **Automatisch ausrichten** drehen die Regler **Fein drehen** das Modell um jeden Winkel um X, Y und Z, zusätzlich zum letzten dieser Schritte. Mit **Einrasten** springen die Regler in Schritten (1°, 5°, 15° oder 45°); eine eingetippte Zahl gibt immer genau diesen Winkel.

**Symmetrisch machen** (erscheint nach dem Ausrichten): behält eine Hälfte des Scans, die Nicht-Antriebsseite oder die Antriebsseite, und spiegelt sie auf die andere Seite, sodass beide Seiten genau gleich sind. Gespiegelte Decals und ihre Schnittteile passen dann exakt, und Scan-Rauschen kann die beiden Teile nicht unterscheiden lassen. Teile, die es nur auf einer Seite gibt, werden von der behaltenen Hälfte kopiert oder verschwinden, also behalte die Seite, die dem, was die Folie abdecken soll, am nächsten kommt.

**Oberfläche glätten** (für Scans): gleicht das Rauschen des Scans aus, sodass Linien sauber dem Rohr folgen und die Abwicklung Rauschen nicht als Dehnung zählt. Jeder Punkt rückt nur entlang der Oberfläche auf eine kleine, um ihn angepasste gewölbte Fläche, so behalten Rohre ihre Größe (nichts schrumpft) und scharfe Kanten bleiben scharf. **Leicht glätten** reicht für die meisten Scans, **Mittel** für raue. Du kannst es später unter **Ansicht › Oberfläche** ändern (Decals wandern auf die neue Oberfläche), und **Wie geladen** holt die ursprüngliche Oberfläche zurück.

**Löcher** (im Öffnen-Dialog): FitFlat sucht Löcher in der Oberfläche und markiert sie in der Vorschau. Orange Löcher (mit einem Punkt, damit auch kleine auffallen) werden gefüllt; graue Ränder bleiben offen, etwa ein Fenster, das Ende eines Rohrs oder der Rand eines eigenen Blechteils. **Füllen bis … mm Durchmesser** legt fest, welche gefüllt werden (FitFlat schlägt eine Größe vor), und **Löcher füllen** schließt sie: Die Oberfläche ringsum läuft über das Loch weiter und folgt dabei ihrer Krümmung, so können Muster über die Stelle laufen. Ein Modell muss für FitFlat nicht geschlossen (wasserdicht) sein: Füll nur die Löcher, die im Weg sind. **Rückgängig** nimmt das letzte Füllen oder Neuvernetzen zurück.

**Gleichmäßiges Netz** (ebenfalls im Öffnen-Dialog) baut die Oberfläche aus gleichmäßigen Dreiecken einer Größe neu auf: **Kante** einstellen (FitFlat schlägt eine Länge für etwa 250 000 Dreiecke vor) und auf **Neu vernetzen** klicken. Lange, dünne Dreiecke (CAD-Exporte), dichte und dünne Stellen (Scans) werden zu gleichmäßigen Dreiecken, dadurch werden Schnitte, Konturen und Abwicklungen sauberer. Die neue Oberfläche liegt auf der alten, auf wenige Hundertstel Millimeter genau, und Kanten, die schärfer sind als **Kanten behalten ab** (anfangs 35°), sowie offene Ränder des Modells bleiben genau, wo sie sind. Ein großes Modell braucht bis zu einer halben Minute; **Rückgängig** geht zurück. **Speichern als OBJ** oder **STL** speichert das Modell so, wie es geöffnet wird: gedreht, in Millimetern, neu vernetzt und geglättet wie eingestellt, zum Weiterverwenden oder für schnelleres Öffnen.

Das echte Rahmenmodell ergibt die genauesten Produktionsschnitte.

### Das Modell vorbereiten (Export-Einstellungen)
**Lage:** Der Rahmen steht wie beim Fahren, vorne (Steuerrohr und Gabel) Richtung **+X**, Antriebsseite (Kettenblatt) Richtung **−Y**, Mittelebene des Rahmens bei Y = 0. In Blender und Plasticity ist das das Rad von der Seite in der *Front*-Ansicht. Andere Richtungen gehen auch; nur die erste Ansicht ändert sich.

**Hochachse:** FitFlat liest `.glb`/`.gltf` und `.obj` mit **Y nach oben** (der übliche Standard) und `.stl` mit **Z nach oben**. Wenn in der Größenangabe oben Höhe und Breite vertauscht sind, liegt das Modell auf der Seite: mit der richtigen Hochachse neu exportieren.

**Nur der Rahmen:** Rahmen (und Gabel) als ein Objekt exportieren, ohne Laufräder, Anbauteile oder Boden. Einseitige Teile möglichst weglassen (Schaltauge, Bremsaufnahme): Sie verschieben die Mitte, um die **Ebene: auto** spiegelt.

**Plasticity** — *File › Export*, *Wavefront OBJ (.obj)*:

| Option | Einstellung für FitFlat |
|---|---|
| Topology | **Tris** |
| Face Angle Tolerance | **0.15** (High Poly) |
| Edge Angle Tolerance | **0.15** |
| Face Plane Tolerance | **0.005** (cm, = 0,05 mm) |
| Max Width | etwa **0.4** cm (4 mm, die Größe, mit der FitFlat arbeitet) |
| Simplify Radial Surfaces | an (gleichmäßige Ringe um die Rohre) |
| Remove Small Features | aus |
| Up Axis | **Y** |
| Scale | 1, dann die Einheit in FitFlats Fenster *Modellgröße prüfen* wählen |

**EXStar Hub (Einstar-Scanner)** — Scans liegen so, wie der Scan endete; erst den Rahmen ausrichten, dann als STL exportieren:

1. **Aufräumen:** Ständer, Drehteller, Boden und lose Teile entfernen; kleine Löcher in den Rohren schließen (ein Loch, wo ein Decal hinkommt, macht dieses Decal kaputt).
2. **Vereinfachen** (*Mesh Editing › Simplification*, 0–99 % weniger Dreiecke): Ziel etwa 300.000–500.000 Dreiecke. Ein Scan mit ein paar Millionen Dreiecken braucht einen hohen Wert (um 85–90); prüfen, dass die Rohrkanten rund bleiben.
3. **Ausrichten** (*Align*: *Rotation*/*Offset* eingeben und *Move to*, oder *3-2-1-Ausrichtung* mit Ebene, Linie und Punkt): Rahmen steht wie beim Fahren, **Z nach oben**, vorne Richtung **+X**, Antriebsseite Richtung **−Y**, Mittelebene bei Y = 0. Das globale Koordinatensystem einschalten, um die Achsen zu sehen (rot X, grün Y, blau Z). Du kannst diesen Schritt auch überspringen und beim Öffnen in FitFlat **Automatisch ausrichten** drücken; das findet die Mittelebene genauer als Ausrichten nach Augenmaß.
4. **Exportieren** als **STL** (FitFlat liest STL mit Z nach oben) und in FitFlats *Modellgröße prüfen* **Millimeter** wählen. OBJ geht auch, aber FitFlat liest OBJ mit Y nach oben, dann käme der Rahmen liegend an.

**Blender** — *Datei › Exportieren › glTF 2.0*, Format *glTF Binary (.glb)*: *Include › Selected Objects*, *Transform › +Y Up* an (Standard), *Mesh › Apply Modifiers* an. Oder *Wavefront (.obj)* mit *Up: Y*, *Forward: −Z* (Standard). Vorher Drehung und Maßstab anwenden (Strg+A).

**CAD (SolidWorks, Fusion, Onshape, Rhino)** — STL oder OBJ mit feiner Flächenabweichung exportieren (Sehnentoleranz etwa **0,05 mm**, Winkel etwa **10°**) und, falls angeboten, maximaler Kantenlänge um 4 mm.

**Wie viele Dreiecke:** 50.000–300.000, gleichmäßig verteilt, sind ideal. Runde Rohre brauchen mindestens **32 Seiten** rundherum (64 sind besser); lange, dünne Dreiecke aus CAD schaden der Genauigkeit mehr als eine kleine Anzahl. FitFlat teilt große Dreiecke selbst auf etwa 4 mm (bis 400.000). Bis etwa 500.000 Dreiecke läuft es flüssig; über etwa 2 Millionen kann dem Browser der Speicher ausgehen. 3D-Scans vorher auf etwa 300.000–500.000 ausdünnen (Blender: *Decimate* oder *Remesh*).

### Rahmen aus Geometrie bauen
**Rahmen aus Geometrie** baut einen Rahmen aus Zahlen:

- Wähle eine **Vorlage** (Rennrad, Endurance, Gravel, MTB, Carbon und Aero) und eine **Größe**, oder gib eigene Werte ein: Stack, Reach, Lenk- und Sitzwinkel, Steuerrohr, Sitzrohr, Oberrohrneigung, Kettenstrebe, Tretlagerabsenkung, Front-Center oder Gabellänge und Vorlauf.
- **Rohrform und Durchmesser** — rund, Carbon-oval oder Aero, der Querschnitt von Kreis bis Quadrat und jeder Rohrdurchmesser.
- **Geometrietabelle einfügen** — kopiere die Geometrietabelle von der Website des Herstellers und füge sie ein; Größen und Maße werden erkannt und als eigene Vorlage gespeichert.
- Die Zeile *Ergebnis* zeigt Radstand, Front-Center, effektives Oberrohr und Nachlauf zur Kontrolle.
- **Meine Decals auf den neuen Rahmen übertragen** behält deine Arbeit, wenn du die Größe wechselst.
- Der Rahmen wird als **eine geschlossene Oberfläche** gebaut: Die Rohre gehen mit gerundeten Übergängen ineinander über, wie bei einem geschweißten oder geformten Rahmen, statt als einzelne Rohre ineinander zu stecken. Das Steuerrohr steht immer über dem Oberrohr heraus. Die Gabel ist ein Stück: eine Gabelkrone, die die Form des Steuerrohrs unter einem kleinen Steuersatzspalt fortsetzt, aus der die Gabelbeine herauslaufen und zur Achse hin dünner werden. Auf jeder Seite bilden Kettenstrebe und Sitzstrebe ein glattes V, das direkt hinter der Hinterachse umkehrt. **Verbindungsradius (mm)** bestimmt, wie rund diese Übergänge sind (Standard 8; 0 ergibt den engsten, den die Oberfläche erlaubt). **Fläche** bestimmt die Dreiecksgröße: *Fein (1,5 mm)*, *Normal (2,5 mm)* oder *Grob (3,5 mm)*; feiner folgt den Übergängen genauer, braucht aber länger zum Bauen. Rohrenden bekommen eine kleine gerundete Kante. *Einzelne Rohre* baut wie bisher, ein Rohr pro Teil, und ist am schnellsten.

Nutze einen erzeugten Rahmen für Layout und Größen; für Produktionsschnitte das echte Rahmenmodell.

**Neu** beginnt wieder mit dem Startrahmen.

---

## 3. In der 3D-Ansicht bewegen

**Stil** in den Einstellungen: **Glas** (Standard) lässt Milchglas-Bereiche über der ganzen 3D-Ansicht schweben und zeigt immer einen Bereich: wähle ihn mit **1 … 3** oder den Reitern oben im Bereich (Decal, Bogen, Ansicht). Die Werkzeuge sitzen links in der Ansicht, ihre Optionen in der zweiten Zeile der oberen Leiste. Der Bereichs-Knopf neben den Einstellungen oder **\\** blendet den Bereich für die volle Sicht aufs Modell aus. Halte **W** (oder **Tab**) über der Ansicht für ein Kreismenü der Bereiche und Werkzeuge, halte **Q** (oder **`**) für die Ansichten; zieh zu einem Eintrag und lass los. Kurz Tab tippen springt zum letzten Bereich. Ein Rechtsklick auf ein Decal, in der Liste oder auf dem Modell, oder **⋯** in seiner Zeile öffnet seine selteneren Aktionen (Spiegelung anwenden, Verbinden, Naht, Umkehren, Kombinieren mit…, Blütenblätter, Duplizieren, Löschen). Alles, was Klassisch kann, gibt es auch in Glas: Die Punktwerkzeuge erscheinen, sobald Punkte ausgewählt sind. Die Ansichten liegen jetzt auf **Alt + Ziffer** oder dem Ziffernblock, in beiden Stilen. **Klassisch**, die Alternative, behält die Seitenleiste rechts.

**Navigation** in den Einstellungen bestimmt, wie die Maus die Ansicht bewegt: **FitFlat** (unten) oder **Blender**: mittlere Maustaste dreht, Umschalt + Mitte verschiebt, Strg + Mitte (hoch und runter ziehen) oder Scrollen zoomt, und Alt + links ziehen ersetzt eine fehlende mittlere Taste. Ziffernblock 1 / 3 / 7 / 5, Pos1 und Ziffernblock , (auf die Auswahl zoomen) funktionieren wie in Blender. **Trackpad** (standardmäßig an): auf einem Trackpad drehen zwei Finger die Ansicht, Umschalt + zwei Finger verschieben sie, Spreizen zoomt. Ein Mausrad zoomt weiter: FitFlat unterscheidet Trackpad und Mausrad selbst, der Schalter ist also nur zum Ausschalten der Gesten da (dann zoomen auch zwei Finger). **Strg + `** versteckt die Griffe zum Verschieben, Drehen und Skalieren (den Gizmo) am gewählten Dekor vorübergehend; nochmal drücken oder neu laden bringt sie zurück.

- **Drehen:** Hintergrund ziehen, oder Alt bzw. Leertaste halten und ziehen (auch über dem Modell).
- **Verschieben:** mit rechts ziehen.
- **Zoomen:** scrollen — es zoomt um den Punkt unter dem Mauszeiger — oder mit der mittleren Taste ziehen. Auch ein Trackpad-Pinch zoomt.
- **Präzision:** Halte beim Scrollen, Drehen oder Verschieben der Ansicht **Alt** gedrückt, dann bewegt sie sich mit einem Fünftel der Geschwindigkeit. (In Bearbeiten mit ausgewähltem Decal skaliert Alt + Scrollen stattdessen das Decal.)
- **Ansicht-Panel:** *Ansicht von* Vorne, Hinten, Links, Rechts, Oben, Unten; *Drehen* in 45°-Schritten; und **Gespeicherte Ansichten** (dreh das Modell in einen passenden Winkel und klicke *Ansicht speichern*).
- **Ortho** schaltet auf orthografische Ansicht (ohne Perspektive) — ideal mit den Achsenansichten für genaue Layouts.
- **Raster** zeigt ein Raster und kann Punkte daran fangen (2,5D: das Raster bestimmt die Position in der Ebene, die Rahmenoberfläche die Tiefe). Abstand, Ebene und *Fangen* stellst du im Raster-Teil des Ansicht-Panels ein.
- **Rahmendeckkraft** macht den Rahmen durchsichtig, damit du Decals auf der Rückseite siehst (Alt+Z schaltet um).
- **Einpassen** zeigt den ganzen Rahmen.

Z ist die senkrechte Achse. X verläuft von vorne nach hinten entlang des Rads, Y seitlich.

**Achsen** (Einstellungen › Aussehen, anfangs an): Ein kleines Rad oben rechts in der Ansicht zeigt X (rot), Y (grün) und Z (blau), während sich die Ansicht dreht, wie in Blender. Klicke ein Ende an, um entlang dieser Achse zu schauen.

### Referenzbild
Im Ansicht-Panel stellt **Referenzbild → Laden…** ein Foto des echten Rahmens in die Szene, auf eine von drei Ebenen durch die Mitte des Modells: **Side (XZ)** (Standard), **Front (YZ)** oder **Ground (XY)**. Es wird auf dieser Ebene an das Modell angepasst und bleibt stehen, wenn du die Ansicht drehst, sodass du Lackkanten, Logos und Kabelöffnungen daran nachzeichnen kannst.

- **Anpassen** (nach dem Laden an): Foto ziehen verschiebt es auf seiner Ebene, Scrollen darüber skaliert es um den Mauszeiger (**Alt** für feine Schritte), **Umschalt** + Scrollen dreht es, die Pfeiltasten schieben es (Umschalt: 10 mm). Ausschalten, um die Ansicht über dem Foto wieder zu drehen und zu zoomen.
- Die Werte: **W** und **H** (Größe in mm; einen ändern streckt das Foto), **Skalierung** (beide zusammen), der Winkel **°** auf der Ebene (Pfeiltasten im Feld: 0,5°, Umschalt: 5°) und **Tiefe** (verschiebt die Ebene zu dir hin oder weg; 0 ist durch die Mitte des Modells).
- **Davor** zeigt das Foto über dem Modell, auch wo das Modell davor ist. Sonst verdeckt das Modell den Teil dahinter.
- **Aufs Modell** projiziert das Foto gerade entlang der Richtung der Ebene auf den Rahmen, auf der Seite, von der du schaust, statt als flache Tafel.
- **Alles** zentriert das Foto auf dem Modell und passt es wieder an; **Spiegeln** spiegelt es (ein Foto der anderen Seite); der Regler setzt die Deckkraft; **Entfernen** löscht es.

Ein Foto aus einem älteren Projekt (über die Ansicht gelegt oder aufs Modell geklebt) öffnet auf der Seitenebene, auf dem Modell zentriert.

---

## 4. Decals zeichnen

Wähle **Zeichnen**. Die Formen sind **Stift**, **Rechteck**, **Kreis**, **Polygon** und **Pille**.

### Stift
- **Klicke** auf das Modell, um Punkte zu setzen. Standardmäßig werden Punkte mit geraden Linien verbunden (*Gerade*); wähle *Kurvig* für weiche Kurven. Später kannst du einen Punkt doppelklicken, um zwischen Kurve und Ecke zu wechseln.
- **Drücken und ziehen**, um eine Kontur frei zu skizzieren.
- **Form schließen**: auf den gelben ersten Punkt klicken, Enter drücken oder *Form schließen*. Esc beendet das Zeichnen und lässt die Linie offen; klicke sie später an, um weiterzumachen.
- **Neben dem Modell beginnen:** klicke neben das Modell und setze weiter Punkte rund um das Rohr, auf oder neben dem Modell. Die Linie wird in der Ansicht gezeichnet und beim Schließen auf die sichtbare Fläche projiziert. Wo die Linie neben dem Modell verläuft, folgt das Decal dem Rand des Rohrs. Ziehen neben dem Modell zeichnet frei und dreht die Ansicht nicht; mit Leertaste + Ziehen drehst du sie beim Zeichnen. Rücktaste entfernt den letzten Punkt, Esc bricht ab.

### Rechteck, Kreis, Polygon
- **Ziehen** zum Zeichnen. Beim Ziehen wird die Größe in mm angezeigt.
- Rechteck: Umschalt macht ein Quadrat, Alt zeichnet von der Mitte aus. Kreis: Umschalt zieht von Rand zu Rand. Polygon: die Anzahl der **Ecken** (3–64) einstellen; die Zugrichtung bestimmt die Drehung.
- **r** rundet die Ecken von Rechtecken und Polygonen ab.
- **Pille** (Langloch mit runden Enden): Länge und Breite aufziehen (Alt von der Mitte aus), oder **L × B** in mm in der Werkzeugleiste eingeben und auf das Modell klicken, um eine in genau dieser Größe zu platzieren.
- Formen werden aus deiner Ansicht auf die Fläche projiziert — dreh die Ansicht, um sie an einem Rohr auszurichten. Sie dürfen über das Rohr hinausgehen; das Decal endet am Rand des Rohrs.
- **Legen** (für alle Formen): **Aus der Ansicht** projiziert die Form wie bisher aus deiner Ansicht. Die anderen Möglichkeiten legen sie wie einen Aufkleber in echter Größe auf die Oberfläche: Jeder Punkt wird von der Mitte aus geradeaus über die Oberfläche erreicht, auf einem Rohr also exakt (eine Pille 60 × 16 mm wird genau so groß, ohne Dehnung). Ausgerichtet wird sie **Am Rohr entlang** (wie das Rohr an der Stelle verläuft), **An der Kante entlang** (die nächste Decal-Kontur oder die Mittellinie) oder **Entlang X / Y / Z** (eine Achse, flach auf die Oberfläche gelegt); **Drehen** dreht sie von dort aus. Die Vorschau zeigt die Richtung als kurze Linie von der Mitte und sagt, wonach sie sich richtet.
- **An Kante fangen** setzt die Mitte der Form auf die nächste Decal-Kontur oder die Mittellinie in der Nähe, etwa einen Kreis genau auf die Kante einer Pille oder eine Naht.
- **Auf Spiegel zentrieren** (nur im Spiegelmodus) setzt die Mitte der Form auf die Mittelebene, damit sie genau mittig liegt.

Nach dem Zeichnen wird jedes Decal automatisch abgewickelt. Das Dehnungs-Etikett in der Liste zeigt, wie gut es anliegt.

---

## 5. Punkte bearbeiten

Wähle **Bearbeiten** und klicke ein Decal an.

### Auswählen
- Klicke einen Punkt, um ihn auszuwählen. Umschalt-Klick fügt Punkte hinzu oder entfernt sie; mit Umschalt einen Rahmen ziehen wählt mehrere. Strg+A wählt alle Punkte des Decals.
- **F** zoomt auf die Auswahl.

### Kontur ändern
- **Ziehen** verschiebt Punkte; Umschalt für feine Bewegungen; Pfeiltasten schieben.
- **Strg-Klick** auf die Linie oder das Modell fügt einen Punkt hinzu; **Alt-Klick** löscht einen Punkt.
- Einen Punkt auf seinen Nachbarn ziehen führt beide zusammen, oder mehrere auswählen und **M** drücken (*Zusammenführen*).
- **Begradigen** (**S**): zwei oder mehr Punkte auswählen; die Linie vom ersten bis zum letzten ausgewählten Punkt wird eine gerade Linie, und die Punkte dazwischen kommen darauf. Bei einer geschlossenen Kontur nimmt sie den Weg, der die ausgewählten Punkte enthält (bei zwei Punkten: den kürzeren). Die beiden Enden behalten ihre Kurve nach außen.
- **Löschen** entfernt die ausgewählten Punkte.
- **Teilen:** mit zwei ausgewählten Punkten einer geschlossenen Kontur — sie dazwischen in zwei Teile teilen.

### Punkttypen
- **Auto** — Anfasser folgen den Nachbarpunkten (weich, automatisch).
- **Glatt** — bearbeitbare Anfasser, die in einer Linie bleiben.
- **Geknickt** — Anfasser bewegen sich unabhängig, für einen Knick.
- **Ecke** — scharfe Ecke ohne Anfasser.

Zieh die pinken Anfasser, um die Kurve zu biegen; Alt-Ziehen trennt sie.

### Punktwerkzeuge
- **Kurve glätten / Alle glätten** — gleicht unruhige Punkte aus und gibt ihnen automatische Anfasser. Nochmal klicken glättet weiter.
- **Ecken abrunden / Alle abrunden** mit Radius **r** in mm.
- **Vereinfachen / Alle vereinfachen** mit Toleranz **±** in mm — entfernt Punkte, die die Form nicht braucht (dezimieren). Nützlich nach Freihandzeichnen oder SVG-Import.

### Live-Abwicklung
**Live-Abwicklung** ist standardmäßig aus: Änderungen zeichnen nur die Kontur neu, das Decal zeigt **nicht abgewickelt** und fehlt auf dem Bogen, bis du **Abwickeln** (Taste **U**) drückst, wenn die Form fertig ist. Schalte **Live-Abwicklung** ein (Taste **L**), um nach jeder Änderung abzuwickeln, praktisch für kleine Korrekturen, aber langsamer bei großen Rahmen. Beim ersten Wechsel in Bearbeiten erklärt ein Hinweis das (*Nicht mehr anzeigen* anhaken, um ihn auszublenden). Der Bogen-Tab, Export, Kombinieren und Entlastungsschnitte wickeln Wartendes von selbst ab. Mit ausgewähltem Decal wickelt **Abwickeln** nur dieses ab; die anderen geänderten warten, bis du Abwickeln ohne Auswahl drückst (der Export wickelt sie sowieso ab). Viele Decals werden nacheinander mit Fortschrittsanzeige abgewickelt, damit der Browser nicht meint, die Seite sei hängen geblieben.

**Esc** hält eine laufende Abwicklung an (zum Beispiel beim Öffnen eines Projekts). Fertige Decals behalten ihre Abwicklung; die übrigen zeigen *nicht abgewickelt*, bis du **Abwickeln** drückst.

---

## 6. Verschieben, Drehen, Skalieren

Beim Bearbeiten zeigt das ausgewählte Decal einen **Gizmo**:

- **Mittelgriff** — ziehen zum Verschieben.
- **Knopf** (oder der gestrichelte Ring) — ziehen zum Drehen. Umschalt: 15°-Schritte.
- **Eckquadrate** — ziehen zum Skalieren. Umschalt: 5-%-Schritte.

Du kannst auch innerhalb des ausgewählten Decals ziehen, um es zu verschieben, mit **Strg + Scrollen** drehen und mit **Alt + Scrollen** skalieren.

Mit **zwei oder mehr ausgewählten Punkten** wirken Gizmo und Scroll-Kürzel nur auf diese Punkte.

**Größe entlang** (im Decal-Bereich) legt fest, in welche Richtung die Eckquadrate und Alt + Scrollen skalieren: **Alle** (in jede Richtung), **Rohr** (nur entlang des Rohrs: ein Band rundherum bleibt einmal rundherum, statt sich um das Rohr zu wickeln), **Rundum** (nur um das Rohr herum), **Länge** und **Breite** (entlang oder quer zur eigenen langen Seite des Decals) oder **X**, **Y**, **Z** (vorn–hinten, seitlich, senkrecht).

**Maße.** Beim Ziehen zeigt ein Etikett neben dem Zeiger die Werte: für ein Decal, wie weit es entlang der Fläche verschoben wurde, den Winkel, die Größe in % und seine flache Größe in mm; für einen Punkt, wie weit er verschoben wurde (mit den X-/Y-/Z-Anteilen) und den Abstand zu den Nachbarpunkten; für einen Anfasser seine Länge. Beim Zeichnen mit dem Stift zeigt das Etikett die Länge des nächsten Segments und der ganzen Linie.

### Verschieben entlang
*Frei | X | Y | Z* in der Punktleiste. Frei verschiebt über die Fläche; X, Y oder Z sperrt die Bewegung auf diese Achse (eine gestrichelte Hilfslinie zeigt sie). Beim Ziehen eines Decals oder von Punkten kannst du **X**, **Y** oder **Z** drücken, um zu sperren, und dieselbe Taste nochmal, um freizugeben.

### Drehen um
*Ansicht | Fläche | X | Y | Z* in der Punktleiste.

- **Ansicht** — dreht das Decal so, wie du es siehst, um die Blickachse, und legt es wieder auf die Fläche.
- **Fläche** — dreht es auf der Fläche um die Flächennormale in seiner Mitte. Behält die echte Größe.
- **X / Y / Z** — dreht es um diese Weltachse durch die Mitte des Rohrs darunter. Drehen um die eigene Achse des Rohrs schiebt das Decal um das Rohr herum.

Verschieben und Drehen um die *Fläche* behalten die echte Größe des Decals auf einem Rohr. *Ansicht*, *X*, *Y* und *Z* projizieren das Decal zurück auf die Fläche, was seine echte Größe auf einem gewölbten Rohr verändern kann — prüfe das Dehnungs-Etikett.

### Das Decal-Panel
Im Bearbeiten-Modus, mit einem geschlossenen Decal ausgewählt, gibst du im Panel **Decal** genaue Werte ein:

- **Verschieben X / Y / Z** — verschiebt das Decal um diese Strecken in mm, entlang der Fläche.
- **Start / Ende** (Rahmen aus Geometrie) — der Abstand vom Decal zu jedem Ende des Rohrs, auf dem es sitzt (gemessen entlang der Rohrmittellinie). Gib einen neuen Wert ein, um das Decal entlang des Rohrs zu schieben.
- **Drehen ° / Größe %** — dreht (um die Achse aus *Drehen um*) und skaliert das Decal um die eingegebenen Werte.
- **Versatz → Vergrößern / Verkleinern** — schiebt die ganze Kontur um den Abstand nach außen oder innen, entlang der Fläche. Kurven bleiben glatt, Ecken bleiben spitz.
- **An Decals einrasten** mit **Abstand** (oder **N**) — beim **Bearbeiten** rastet ein gezogener Punkt zuerst an einem Punkt eines anderen Decals ein (gelber Ring), sonst an seiner Kontur (gelbe Raute), mit dem Abstand auf der Seite, von der du ziehst; Abstand 0 legt ihn genau darauf. Beim Ziehen eines ganzen Decals rastet die Kante eines Decals genau mit diesem Abstand an einem Nachbar-Decal ein und gleitet daran entlang. Weiter drücken löst es wieder.
- **In Bibliothek speichern** — behält das Decal als Vorlage, die du auf jedem Rahmen wieder platzieren kannst (siehe *Projekte speichern*).

---

## 7. Spiegelmodus

**Spiegeln** ist standardmäßig an. Decals bekommen eine gespiegelte Kopie auf der anderen Rahmenseite. Jedes Decal behält seine eigene Einstellung: **Spiegeln** (M) oder der Spiegeln-Knopf in seiner Zeile schaltet es nur für das ausgewählte Decal ein oder aus. Ohne Auswahl legt Spiegeln fest, ob neue Decals eine Kopie bekommen.

- **Ebene** wählt die Spiegelebene (auto, links | rechts, vorne | hinten, oben | unten). **Auto** findet die Ebene, zu der das Modell spiegelgleich ist: die Breite eines Fahrradrahmens und auch die Breite eines Autos, die nicht seine schmalste Seite ist.
- Punkte nahe der pinken Mittelebene rasten dort ein und verbinden sich mit ihrem Spiegelbild. **Fangen** stellt den Abstand in mm ein.
- **Naht-Fang** (Taste **J**) schaltet das ab: Punkte bleiben nahe der Naht genau dort, wo du sie setzt; an der Ebene halten sie nur an, statt sie zu überqueren. Ein Punkt auf der Ebene löst sich, wenn du ihn weiter als den Fangabstand (mindestens 3 mm) ziehst.
- **Verbinden** (in der Zeile des Decals) legt fest, ob beide Seiten über die Mittellinie ein Teil sind oder zwei getrennte gespiegelte Teile, die sich dort nur berühren.
- Eine Form, die ganz um ein Rohr läuft, wird nie zu einem Ring geschlossen: Sie verbindet sich an einer Strecke der Mittellinie und bleibt an der anderen offen, lässt sich also immer zu einem flachen Teil abwickeln.
- Sobald sich ein Teil um ein Rohr schließt, fragt FitFlat, wo die Naht hin soll (unten, oben, hinten oder vorne), und zeigt sie am Modell als gestrichelte Linie. **Naht** in der Zeile des Decals ändert sie später.
- Wo ein gespiegeltes Decal an der Mittellinie entlangläuft, ist jedes Stück davon eine **Kante** mit einem kleinen nummerierten Schild am Modell: ein Kettenglied heißt **verbunden** (beide Seiten sind dort ein Stück), eine Schere heißt **Naht** (die Folie ist dort offen, gestrichelte Linie). Klick aufs Schild schaltet um. Bei einem Decal, das ums Rohr geht, muss mindestens eine Kante offen bleiben (standardmäßig die unten); alle anderen können verbunden bleiben, Öffnungen dazwischen werden wie Löcher ausgeschnitten. Verbindest du die letzte offene Kante, fragt FitFlat, wo die Naht hin soll: Das Fenster steht unten rechts, damit das Modell sichtbar bleibt, jede Kante trägt ihre Nummer am Modell, und jede Zeile sagt, wo sie liegt (vorderes oder hinteres Ende, oben, unten) und wie lang sie ist. Ein Häkchen zeigt die Änderung sofort am Modell; fahr über eine Zeile, dann leuchtet ihre Kante auf. Alle Kanten offen ergibt zwei einzelne Stücke.
- Eine Form, die auf dem Rohr liegt und Öffnungen an der Mittellinie hat (sie geht nicht ums Rohr herum), ist frei: jede Kante startet verbunden, jede Öffnung wird wie ein Subtract-Loch ausgeschnitten. Mach beliebige Kanten zur Naht, eine, mehrere oder keine; eine Naht öffnet die Folie nur dort.
- Das Schneidewerkzeug schneidet auch Nähte: Ein Schnitt entlang der Mittellinie teilt ein verbundenes Decal in seine zwei Seiten, und sie bleiben getrennt, bis du **Verbinden** drückst.
- Ein Decal, das auf der Mittelebene beginnt und endet, wird **ein symmetrisches Decal** über die Mitte — du bearbeitest eine Hälfte, die andere folgt.
- Eine Form oder Stift-Kontur, die die Mittelebene kreuzt, wird dort geschnitten und zu einem symmetrischen Decal (keine überlappenden Kopien).
- **Anwenden** (in der Decal-Liste) macht aus dem gespiegelten Teil eine echte, eigenständig bearbeitbare Kontur.

---

## 8. Schneiden

Wähle **Schneiden** und klicke Punkte in der Ansicht — auf oder neben dem Modell.

- Eine Linie **über ein Decal** teilt es. Zieh sie über die Ränder hinaus.
- Klicke **erneut auf den ersten Punkt**, um eine Schleife zu schließen: *Schnitt anwenden* schneidet diese Fläche aus den überlappten Decals oder lässt ein Loch, wenn sie innen liegt.
- **Durchschneiden** (standardmäßig an, Taste **T**) schneidet jede Fläche unter der Linie, vorne und hinten. Aus: nur die sichtbare Seite. Es gibt das nur bei ausgeschaltetem **Spiegeln**: Mit Spiegeln schneidet es die Seite, die du siehst, und der Schnitt wird auf die andere Seite gespiegelt.
- Im Spiegelmodus werden Schnitte auf die andere Seite gespiegelt; ein Schnitt, der an der Mittellinie beginnt oder endet, läuft darüber hinweg weiter.
- **Schnitt anwenden** (Enter) wendet an, **Löschen** (Esc) entfernt die Linie, Rücktaste entfernt den letzten Punkt der Schnittlinie.
- Gesperrte Decals werden nicht geschnitten.

### Buckel (Zuganschläge und Ösen)

Folie kann über einen Zuganschlag oder eine kleine Öse am Rohr gehen, wenn sie dort eingeschnitten ist. Wähle **Buckel** und klicke oben auf einen:

- FitFlat ermittelt die Größe des Buckels und **füllt ihn für die Abwicklung auf**: Die Form der Folie wird so berechnet, als liefe das Rohr darunter glatt durch, sodass Teile darum herum (und Löcher oder Pillen, die du darum zeichnest) gleichmäßig abwickeln. Das angezeigte Modell ist dort ebenfalls aufgefüllt; die 3D-Datei selbst bleibt unverändert.
- **Wie aufgefüllt wird:** Die Fläche wirkt wie eine Maske. Was darunter liegt, wird ignoriert, und die Oberfläche ringsum läuft darüber weiter: FitFlat passt die Krümmung des Rings aus Oberfläche um die Fläche an (ein rundes oder ovales Rohr, ein Konus, ein gewölbtes Blech) und legt die Fläche darauf, sodass sie am Rand genau an die Oberfläche anschließt. Auf einem runden Rohr kommt eine aufgefüllte Fläche als das Rohr selbst heraus. Wo die Oberfläche ringsum keine gleichmäßige Krümmung hat (direkt an einer Verbindung), wird stattdessen glatt zwischen den Rändern aufgefüllt. Von Hand umfahren im Buckel-Modus macht dasselbe. **Original** zeigt zum Vergleich die ursprüngliche Oberfläche in Orange; das ist anfangs aus.
- **Schnitte** legt fest, ob FitFlat die Folie dafür auch schneidet: **Kein Schnitt** (Standard: eigene Schnitte mit dem Messer oder Abziehen), **Stern** (Schlitze von der Mitte aus, standardmäßig 6; **Schlitze** legt die Anzahl fest), **Kreuz**, **Schlitz** (eine Linie entlang des Rohrs) oder **Loch** (ein Loch um den Buckel). Die Schnitte erscheinen auf den flachen Teilen und in SVG und DXF, als Teil jedes Decals, das den Buckel bedeckt.
- **Ø** ist die Breite quer zum Rohr, **L** die Länge entlang des Rohrs (für einen langen Zuganschlag), **Drehen** dreht Umriss und Schlitze. Sie ändern die aufgefüllte Fläche und die Länge der Schlitze.
- Klicke einen markierten Buckel an, um ihn auszuwählen; **Entfernen** (Entf) stellt die ursprüngliche Oberfläche dort wieder her. Ohne ausgewählten Buckel legt **Schnitte** fest, was neue Buckel bekommen.
- Buckel werden mit dem Projekt gespeichert.
- **Glätten** (neben *Buckel* in der Leiste) ist ein Pinsel, der auf ein Decal statt auf das Modell wirkt: Male über einen Buckel, ein Schraubenloch oder eine Schweißnaht auf einem Decal, und seine Abwicklung ignoriert die Oberfläche unter der Farbe; die Folie folgt der Krümmung der Oberfläche drumherum, nicht einer flachen Fläche. **Größe** ist der Radius des Pinsels. **Weiche Kante** macht seinen Rand weich: In der Mitte wird die Oberfläche ganz übergangen, zum Rand hin geht die Abwicklung in die echte Oberfläche über (0 % ist eine harte Kante; der Pinsel zeigt einen zweiten, inneren Ring, wo das volle Glätten endet). **Radieren** (oder Alt gedrückt halten) nimmt Farbe weg, **Leeren** entfernt alles. Die Farbe gehört zu diesem Decal und wird mit ihm gespeichert; das Modell bleibt unverändert. Das Werkzeug merkt sich, ob du zuletzt Buckel oder Glätten benutzt hast.

**Darunter auffüllen** (im Feld *Ausgewähltes Decal*) macht dasselbe für jede Form: Zeichne mit einem beliebigen Werkzeug eine Kontur um einen Buckel, der nicht rund ist (ein langer Zuganschlag, zwei Ösen mit einem Steg dazwischen), und klicke **Darunter auffüllen**. Die Oberfläche innerhalb der Kontur wird für die Abwicklung aufgefüllt; geschnitten wird nichts. Behalte das Decal zum Schneiden (zum Beispiel mit Abziehen von einem größeren Decal) oder lösche es: Die Füllung bleibt. Zeichne die Kontur um den ganzen erhabenen Teil, mit etwas Abstand: Die Füllung schließt dort an die Oberfläche an, wo die Kontur verläuft. Zum Entfernen: **Buckel** wählen, in die Fläche klicken, **Entfernen**. Am besten auf Rohren und sanften Rundungen, nicht über eine Verbindung hinweg.

### Fläche (eine Fläche oder ein Rohr als Aufkleber)

**Fläche** (in der Werkzeugleiste oder **A**) macht aus der Fläche unter dem Zeiger einen Aufkleber, ohne zu zeichnen:

- Fahre über das Modell: Die Fläche unter dem Zeiger wird blau, mit ihrem Umriss. Ein Klick zeigt sie zuerst als Aufkleber: Er wird so angelegt und abgewickelt, wie er würde (Spiegeln, andere Seite, Naht, Dehnungsfarben), als **Vorschau**. **Anwenden** (Enter) behält ihn, **Abbrechen** (Esc) nimmt ihn wieder weg, ohne Eintrag im Verlauf. Wenn du **Kante**, **Abstand**, **Naht** oder **Nahtspalt** änderst, während die Vorschau zu sehen ist, entsteht sie neu an derselben Stelle. Eine Karte unten in der Ansicht sagt, was die Vorschau ist (Länge und Naht der Ummantelung oder Fläche; gespiegelt oder nicht) und wie stark sie höchstens gedehnt wird, mit **Abbrechen** und **Anwenden**; in der Dekorliste ist sie gestrichelt umrandet. Nur **Anwenden** behält sie: Ein Klick auf eine andere Stelle zeigt stattdessen diese, und wer das Werkzeug verlässt, nimmt die Vorschau weg. Ist beim Herunterladen noch eine Vorschau zu sehen, meldet das die Prüfung vor dem Schneiden.
- **Auf einer Fläche** (ein Karosserieteil, eine Verkleidung, eine flache Seite): Die Fläche läuft über die Oberfläche, bis sie an eine Kante kommt, die schärfer ist als **Kante** (anfangs 30°), an ein Loch oder an das Ende des Modells. Der Umriss liegt um **Abstand** innerhalb dieser Kanten (anfangs 1 mm). Löcher in der Fläche, etwa eine Fensteröffnung, werden Löcher im Aufkleber. Ein Karosserieteil, das als eigener Teil des Modells angelegt ist (eine Tür, eine Motorhaube), wird auch als Ganzes gefunden. Die Fläche hört außerdem dort auf, wo sich die Oberfläche wegbiegt, auch über eine weiche Kante, etwa wo die Türhaut in den Kanal um das Fenster übergeht oder die Haube an ihren Lüftungsöffnungen nach unten rollt: Nur das Blech selbst wird Folie, und seine Öffnungen bleiben Öffnungen im Teil, ohne Naht. Wo sich die Oberfläche um eine Öffnung noch stark biegt (eine tiefe Lufthutze), zeigen das die Dehnungsfarben; setz dort bei Bedarf einen Schnitt.
- **Auf einem runden oder ovalen Rohr**, wo die Verbindungen abgerundet sind und es keine scharfen Kanten gibt: Der Aufkleber legt sich ganz um das Rohr, zwischen seinen Verbindungen, und hört kurz vor der Stelle auf, an der jede Verbindung sich zu runden beginnt. Er hat eine gerade Naht. **Naht** legt fest, wo sie liegt: *Auto* legt sie bei einem Rohr auf der Mittelebene auf die Mittellinie (unten, bei einem stehenden Rohr zum Rahmen hin) und bei einem Rohr daneben (Kettenstrebe, Sitzstrebe, Gabelscheide) nach innen, zum Rad hin; *Mittellinie* und *Innen* wählen eins davon, die anderen eine Seite. Beim Darüberfahren zeigt eine orange Linie, wo die Naht liegen wird, auch durch das Rohr hindurch, und ein Hinweis unter den Optionen sagt, warum. **Nahtspalt** ist der Spalt zwischen den beiden Kanten an der Naht.
- **Mit Spiegeln** bekommt auch die andere Seite den Aufkleber. Eine Fläche, die über die Mittellinie läuft, etwa eine Motorhaube, wird als ein Stück angelegt, das in der Mitte verbunden ist. Ein Rohr auf der Mittellinie (Oberrohr, Unterrohr, Sitzrohr) wird ganz umwickelt, da gibt es nichts zu spiegeln. Eine Kettenstrebe oder Sitzstrebe bekommt ihren Zwilling auf der anderen Seite. Wo sich die beiden Seiten des Modells unterscheiden (eine Bremsaufnahme an einer Gabelscheide, ein gescannter Rahmen) oder sich die gespiegelte Kopie dort nicht gut abwickeln lässt, bekommt die andere Seite eine eigene Umwicklung, genannt „… andere Seite“. Sie ist so lang wie deine Seite, auf die Oberfläche der anderen Seite gelegt, mit eigener Naht; wo diese Seite etwas hat, das deine nicht hat (ein Leitungsanschluss, ein Sockel), hält die Naht Abstand davon, und die Karte **Löcher** bietet nach dem Übernehmen ein Loch darum an. Die angezeigte Dehnung zählt nie, was innerhalb eines Lochs liegt: Dort ist keine Folie.
- Danach ist es ein gewöhnlicher Aufkleber: Punkte bearbeiten, abwickeln, schneiden.
- **Nahtspalt**: auf einem runden Rohr der Abstand der beiden Ränder an der Naht. 0 (Standard) lässt sie aneinanderstoßen.
- **Naht wählen…** (im **⋯**-Menü des Decals) verschiebt die Naht einer Rohrumwicklung nachträglich, an dieselben Stellen wie **Naht**; Löcher bleiben, wo sie sind.
- Eine Rohrumwicklung geht über Details am Rohr hinweg (eine Gewindebuchse, eine Flaschenhalter-Aufnahme, ein Schraubenloch, eine Kabeldurchführung), statt dort zu enden; an einer Verbindung endet sie weiterhin. Die Vorschau sagt, über wie viele sie hinweggegangen ist.

**Löcher um Details.** Nach **Übernehmen** sucht das Flächen-Werkzeug Details auf dem neuen Decal: Buckel, Buchsen, Vertiefungen und Schraubenlöcher. Jedes bekommt ein vorgeschlagenes Loch, orange auf dem Modell umrissen und nummeriert. In der Karte, die erscheint:
- **Form**: **Auto** (ein Block bekommt ein Rechteck, ein rundes Detail einen Kreis, ein langes eine Pille) oder für alle **Rechteck** (Ecken leicht gerundet), **Pille** oder **Kreis**.
- **Schneiden** oder **Überglätten**: ein Loch um das Detail schneiden, oder die Folie darüber laufen lassen, als wäre es nicht da. Überglätten malt Glättfarbe auf das Decal über die Form (mit ihrem Abstand), wie das Buckel-Werkzeug auf dem Modell: Die Abwicklung führt die Oberfläche drumherum darüber hinweg, und das Modell bleibt, wie es ist. Öffnungen lassen sich nur schneiden. Überglättete Details sind grün.
- **Abstand**: wie weit der Rand des Lochs vom Detail entfernt bleibt (zu Beginn 2 mm).
- **Ausrichten**: **Auto** dreht jedes Loch nach der eigenen Längsseite seines Details; **X**, **Y** oder **Z** richtet die Seiten des Rechtecks oder die Länge der Pille nach dieser Achse des Modells aus (vorn–hinten, seitlich, senkrecht), auf die Oberfläche dort gelegt. Wo die Achse gerade aus der Oberfläche zeigt, bleibt dieses Loch auf Auto.
- **Steiler als**: Ein Detail ist, wo die Oberfläche schärfer abknickt als dieser Winkel (zu Beginn 20°). Niedriger findet sanftere Buckel. Stufen unter 0,5 mm Höhe bleiben unberührt; die Folie liegt darüber.
- **Wähle, welche Löcher dazukommen:** Hake sie in der Liste der Karte an (**Alle**, **Keins**), oder klicke eine Nummer am Modell, um das Loch hinzuzufügen oder wegzulassen. Weggelassene Löcher erscheinen dünn und grau.
- Klicke den Namen eines Lochs in der Liste, um es einzeln einzustellen: Es wird blau, und Form, Ausrichten und Abstand in der Karte gelten nur dafür. **Alle Löcher** (oder Esc) stellt wieder alle zusammen ein; eine Einstellung für alle ersetzt, was einzelne Löcher dafür hatten.
- Die Form eines geformten Rohrs selbst (die schmale Vorderkante einer Aero-Gabelscheide) ist kein Detail: Auf einem Rohr wird nur aufgeführt, was ein paar Millimeter davor und dahinter nicht da ist.
- Auf einem gespiegelten Decal bekommt ein Detail, das nur auf einer Seite ist, sein Loch nur dort. Details auf beiden Seiten bekommen ein gespiegeltes Loch.
- Ein rotes **!** markiert ein Detail auf der Naht oder zu nah am Rand des Decals für ein Loch: Schneide von Hand darum herum. Bei einer Rohrumwicklung weicht die Naht von selbst ein wenig aus, um ein Detail zu umgehen, durch das sie laufen würde.
- **Löcher hinzufügen** (Enter) schneidet sie; **Überspringen** (Esc) lässt das Decal, wie es ist. Löcher, die die Fläche schon hatte (um Buckel, an denen sie endete), sind auch aufgeführt, ausgegraut: Sie behalten ihren genauen Umriss, außer du klickst eines an und wählst eine Form.

### Blütenblätter (gewölbte Flächen)

Ein Stück, das einen Teil einer Kuppel bedeckt (die Oberseite eines Helms, eine runde Muffe), lässt sich nicht in einem Stück flach legen: Die Folie müsste sich zu stark dehnen. **Blätter** (in der Werkzeugleiste oder **Blätter…** in der Zeile eines Stücks) schneidet es in Blätter, die in der Mitte verbunden bleiben:

- Klicke ein Stück an: Gelbe Linien zeigen die Schnitte. Klicke erneut hinein, um die Mitte zu verschieben. **Blätter** legt die Anzahl fest (3–16), **Drehen** dreht sie, **Mitte** wie viel in der Mitte ungeschnitten bleibt. **Anwenden** (Enter) schneidet.
- Die Schnitte öffnen sich so weit, wie die Fläche es braucht, mit gebogenen Seiten wie die Segmente eines Globus: an der Spitze geschlossen und zum Rand hin breiter, bei einer runderen Kuppel mehr. Die Schnittlinie auf dem Bogen folgt diesen gebogenen Seiten, mit einem kleinen runden Loch an jeder Spitze, damit die Folie nicht weiterreißt.
- Auf einem fast flachen Stück bleiben die Schnitte geschlossene Schlitze: Dort gibt es nichts zu öffnen.
- Mehr Blätter bedeuten weniger Dehnung. Eine 45°-Kuppel kommt zum Beispiel von etwa 9,5 % Dehnung in einem Stück auf etwa 3,5 % mit 6 Blättern und etwa 1,5 % mit 12.

---

## 9. Decals kombinieren

Wähl ein Decal und klick dann mit **Shift** weitere an (am Modell oder in der Liste). Die zusätzlichen werden blau, und das **Optionen**-Feld zeigt den ersten Namen und wie viele andere, darunter die Knöpfe.

- **Vereinigen** verbindet alle zu einer Form.
- **Abziehen** schneidet alle blauen Formen aus der ersten aus (**Tauschen** wechselt, welche ausgeschnitten wird).
- **Schnittmenge** behält nur die Fläche, die alle gemeinsam haben.

Die drei Schaltflächen sind Symbole; beim Darüberfahren erscheint ihr Name. Formen auf einem Rohr werden in den eigenen Koordinaten des Rohrs kombiniert, entlang und um es herum, was ein paar Sekunden dauert: Bänder und Umwicklungen, die ganz herum laufen, mit Flicken darauf oder untereinander (ein von einem anderen abgezogenes Band lässt den Rest übrig; ein Flicken über der Naht einer Umwicklung bleibt ein Stück).

Nach jeder Kombination fragt FitFlat:

- **Bearbeitbar lassen**: Die Originale bleiben im Ergebnis. Wähl das kombinierte Teil, dann erscheinen seine Teile darunter in der Liste (und als dünne Linien am Modell); ändere eins, und das Ergebnis zieht mit. **Anwenden** in der Zeile legt es fest, **Trennen** holt die Originale zurück. Wer die Punkte des kombinierten Teils selbst bearbeitet, legt es damit ebenfalls fest.
- **Anwenden**: Das Ergebnis wird sofort eine normale Kontur.

Mit **Nicht mehr fragen** bleibt deine Wahl. Um wieder gefragt zu werden oder die gespeicherte Wahl zu ändern: **Einstellungen › Nach einer Boolean-Operation** (Jedes Mal fragen, Bearbeitbar lassen oder Anwenden). Neue Punkte entstehen nur dort, wo sich Konturen kreuzen. Formen mit Löchern (wie ein Donut) bleiben ein Decal mit Loch. Im Spiegelmodus werden die gezeichneten Hälften kombiniert, und das Ergebnis bleibt gespiegelt, damit beide Seiten passen. Eine einseitige Form wirkt auf einem gespiegelten Decal auf beiden Seiten; läuft sie über die Mittellinie, wird ihr Teil auf der anderen Seite auf deine Seite gespiegelt. Mehrere Formen auf einmal gehen auch: Vereinigen verbindet alle, Abziehen schneidet alle heraus, Schnittmenge behält nur, was alle gemeinsam haben.

---

## 10. SVG-Grafik importieren

**SVG importieren** (oder eine `.svg` hineinziehen). Jede geschlossene Form wird ein bearbeitbares Decal; Löcher bleiben erhalten.

1. Echte **Breite/Höhe** (Proportionen beibehalten) und **Drehung** einstellen.
2. **Auf die Fläche wickeln** (behält echte Maße wie auf das Rohr gelegte Folie — am besten für Decals) oder **Aus der Ansicht projizieren** (sieht aus diesem Winkel richtig aus, wird auf Rundungen aber gedehnt).
3. Optional auf die andere Seite **spiegeln**.
4. Über das Modell fahren, um die orange Vorschau zu sehen, klicken zum Platzieren. Alt + Scrollen ändert die Größe, Strg + Scrollen dreht (Umschalt für größere Schritte, eingerastet auf die gewählten Schritte). **Anwenden** (Enter) fügt hinzu; woanders klicken verschiebt.

Wandle Live-Text vorher in deinem Grafikprogramm in Pfade um.

---

## 11. Die Decal-Liste

Jede Zeile zeigt die Farbe des Decals (auf den Punkt klicken, um eine aus der Palette, eine beliebige Farbe oder einen Hex-Code zu wählen; *Für neue Decals verwenden* gibt sie auch neuen Decals; Löcher behalten die Farbe ihres Decals), seinen Namen (anklicken zum Umbenennen), seine flache Größe in mm und seine **Dehnungsspitze**, die am stärksten gedehnte Stelle des Teils (anklicken, um sie zu zeigen):

- grün — liegt flach ohne Dehnung;
- gelb — leichte Dehnung, für Folie meist kein Problem;
- rot — zu viel Dehnung: Die Folie kann sich dort lösen oder reißen; setze einen Schnitt oder teile das Decal.

Das Etikett Dehnungsspitze zählt nur, wo die Folie gedehnt werden muss (das Rot in der Dehnungskarte). Zu viel Folie, die Falten wirft, zeigt das Etikett Faltenspitze (das Blau).

- ein lila Etikett **Faltenspitze** — die Stelle, an der das flache Teil am meisten größer ist als der Rahmen: dort hat die Folie zu viel Material und kann Falten werfen (anklicken, um sie zu zeigen).

Beide Zahlen sind die **schlimmste Stelle** des Teils, kein Durchschnitt (beim Darüberfahren zeigt das Etikett den Durchschnitt). **Klick ein Etikett** an, um die Ansicht zu dieser Stelle zu bringen; mit **Hinweise** an markiert ein Ring sie kurz.

**Dehnung** in der Ansichtsleiste färbt jedes Decal auf dem Modell und jedes Teil auf dem Bogen in zwei Skalen: grün → gelb → rot, wo sich die Folie **dehnen** muss, grün → hellblau → dunkelblau, wo sie zu viel Material hat und **Falten** werfen kann. Falten zählen ab der halben Dehnungsgrenze, weil Folie sie schlechter verträgt. Falten gehören zu Wölbungen: eine V-Kerbe oder **Folie auf Spannung** nimmt sie heraus.

Im Stil **Glass** zeigt die Zeile **Spiegeln**, **Umkehren** und **Blätter…**; die übrigen Aktionen (Spiegelung übernehmen, Verbinden, Naht, Entlastungsschnitte entfernen, Duplizieren, Löschen) stehen in ihrem **⋯**-Menü. Bei einem gespiegelten Decal, dessen zwei Seiten getrennt liegen (zwei Gabelscheiden), heißt Spiegelung übernehmen **In zwei Dekore teilen**: Jede Seite wird ein eigenes Decal, mit ihren eigenen Löchern und ihrer Glättfarbe. Zum Kombinieren wähle zwei oder mehr Decals aus: Die Kombinieren-Schaltflächen erscheinen von selbst.

Schaltflächen in der Zeile: **Spiegeln**, **Anwenden** (Spiegelung), **Umkehren** (die Folie deckt die Fläche außerhalb der Kontur statt innerhalb, z. B. um ein Rohrende), **Lösen** (ein Loch zu einem eigenen Teil machen), **Duplizieren**, **👁 Ein-/Ausblenden**, **🔒 Sperren**, **Löschen**.

**Duplizieren** (oder **Strg+D**) kopiert das Decal mit seinen Löchern und der Spiegel-Einstellung und legt die Kopie direkt daneben auf die Fläche, auf derselben Seite der Spiegelebene. Die Kopie ist ausgewählt, du kannst sie also gleich mit dem Gizmo an ihren Platz ziehen. Weiteres Duplizieren reiht weitere Kopien auf.

**Vorgeschlagene Schnitte** erscheinen, wenn ein Decal irgendwo zu viel Folie hat. FitFlat sucht die gespannten Stellen am abgewickelten (flachen) Decal und plant dort jeden Schnitt als geraden Schnitt vom Rand, im rechten Winkel, wie auf einem vorgeschnittenen Kit-Bogen. Sie erscheinen als rot gestrichelte Linien auf dem Bogen (und am Modell, solange Schneiden aktiv ist):
- **V-Kerbe** (rotes Schild, z. B. *V 9°*), wo die Folie zu groß ist und Falten werfen würde, typisch an Wölbungen und Rohrenden. Die Folie bekommt einen Schnitt vom Rand, der sich auf dem Schneidbogen zu einem sauberen V öffnet und sich am Rahmen wieder schließt; es bleibt nichts frei.
- **Sättel bekommen keinen Vorschlag.** Wo der Rahmen sattelförmig ist, etwa an der Hohlkehle zwischen zwei Rohren, braucht er mehr Folie, als ein flacher Bogen hat: ein V nimmt nur Folie weg und ein Schlitz ließe eine Lücke. Dort kommt der Rand etwas kürzer heraus und wird beim Aufbringen gedehnt (rot). Wenn das mehr ist, als deine Folie aushält, teil das Decal dort selbst mit dem Schneidewerkzeug.

Jedes V-Kerben-Schild zeigt die Öffnung des V in Grad und seine Breite am Rand in mm, und das V ist am Modell eingezeichnet. Klick auf einen Vorschlag auf dem Bogen setzt diesen Schnitt. **Jeder Schnitt schließt sich am Rahmen:** beide Seiten des V treffen beim Aufbringen wieder zusammen, es bleibt nichts frei. Auf dem Bogen öffnet er sich als V, und die Breite dieses V ist die Folie, die herauskommt. FitFlat wählt die Breite für jeden neuen Schnitt, indem es mehrere probiert und die nimmt, die rundherum am wenigsten Dehnung und Überschuss lässt, gemessen an den Grenzen der Folie. Selbst ändern auf dem Bogen: den gelben Punkt an der Ecke des V ziehen, um es zu öffnen oder zu schließen (die Beschriftung zeigt die Basis des V, die Folie, die am Rand herauskommt, in mm; ganz zu ist ein einfacher Schlitz). Die Farben zeigen das Ergebnis sofort: zu schmal lässt Rot (Dehnung), zu breit nimmt zu viel weg und wird blau (Überschuss). Eine V-Kerbe selbst setzen: mit **Schneiden** eine Linie zeichnen, die knapp außerhalb des Decals beginnt und innen aufhört, dann Schnitt anwenden (Enter), oder auf dem Bogen schneiden (siehe Bogen). Bei gespiegelten Decals kommen die Schnitte paarweise gespiegelt und gleich breit: geplant auf deiner Seite, auf die andere übertragen. Jeder Schnitt endet in einem kleinen runden Loch (Teil derselben Schnittlinie), damit die Folie nicht weiterreißt, und ein vorgeschlagener Schnitt bleibt nur, wenn er die Dehnung an seiner Stelle wirklich senkt; die Meldung sagt, um wie viel, und welche Vorschläge weggelassen wurden. **Schnitte bearbeiten:** wähle das Decal im Bearbeiten-Modus, dann bekommt jeder Schnitt Griffe: das **Quadrat** ziehen verschiebt den Anfang am Rand, das **runde** Ende ziehen ändert Länge und Richtung (auf dem Bogen bleibt der Schnitt gerade; seine Breite wird neu gewählt), **×** löscht ihn. Bei gespiegelten Decals folgt das Spiegelbild. Jede Änderung lässt sich rückgängig machen (Strg+Z); **Schnitte entfernen** in der Liste nimmt alle heraus.

**Sperren** macht ein Decal auf dem Modell nicht mehr auswählbar und bearbeitbar, damit du darüber zeichnen kannst. Das Schneidewerkzeug lässt gesperrte Decals in Ruhe.

**Ausblenden** (das Auge) nimmt ein Decal aus der Arbeit, ohne es zu löschen: Es wird nicht auf dem Modell gezeichnet, nicht mit den anderen abgewickelt und ist nicht auf dem Bogen oder im SVG/DXF-Export. Seine Löcher werden mit ausgeblendet; ein ausgeblendetes Loch wird nicht geschnitten. Ein Klick auf das Auge blendet es wieder ein (Strg+Z geht auch). Ausgeblendete Decals werden mit dem Projekt gespeichert.

### Verlauf
**Verlauf** in der Seitenleiste listet jeden Schritt mit Namen und Uhrzeit. Klick auf einen Schritt, um dorthin zurück- oder wieder vorzugehen; Strg+Z / Strg+Umschalt+Z funktionieren wie gewohnt.

---

## 12. Bogen und Export

- **Breite, Höhe, Abstand** des Bogens in mm. Die Vorschau zeigt, wie die Teile angeordnet sind und wie viele es sind.
- **Weiche Farben:** Die Farben für Dehnung und Überschuss gehen auf Modell, Bogen und im Export weich ineinander über, statt jedes Dreieck zu zeigen.
- **Abwicklungen bleiben erhalten:** Jede Abwicklung wird auch in diesem Browser aufbewahrt. Öffnest du ein Projekt erneut oder lädst die Seite neu, kommen die Abwicklungen von dort, und nur geänderte Decals werden neu abgewickelt. Der Browser behält die letzten 300.
- **Dehnungskarte im Export:** **Dehnungskarte** in den Bogen-Einstellungen anhaken, dann bekommt die SVG eine zusätzliche Ebene unter den Schnittlinien: jedes Teil in seinen Farben für Dehnung und Überschuss, die vorgeschlagenen V-Kerben rot gestrichelt und eine Legende unter dem Bogen mit Folie und Grenzen. In Illustrator, Inkscape oder Affinity öffnen, um Schnitte von Hand zu planen. Die Ebene vor dem Schneiden ausblenden oder löschen.
- **Vorgeschlagene Schnitte erscheinen auf dem flachen Bogen** (für das ausgewählte Decal oder alle Decals bei eingeschalteter Dehnung) und als gestrichelte Linien am Modell, solange **Schneiden** aktiv ist, damit du an ihnen entlang schneiden kannst. Klick auf einen auf dem Bogen setzt ihn.
- **Vorgeschlagene V-Kerben:** Wo ein Teil zu viel Folie hat, zeigen rote gestrichelte Linien auf dem Bogen vorgeschlagene V-Kerben. Klick eine an, um sie zu schneiden: FitFlat schneidet am Rahmen, wickelt neu ab und zeigt das Ergebnis auf dem Bogen und am Modell, wo du sie im Bearbeiten-Modus mit ihren Griffen anpassen kannst. Strg+Z macht sie rückgängig.
- **Auf Auswahl zentrieren (F):** füllt die Ansicht mit den Teilen des ausgewählten Decals. **Namen** (die T-Schaltfläche) blendet die Decal-Namen auf dem Bogen ein oder aus; der Export behält seine eigene Einstellung für Beschriftungen.
- **Lineal (R):** Die Lineal-Schaltfläche über dem Bogen (oder **R** in der großen Bogenansicht) misst auf den flachen Teilen: von einem Punkt zu einem anderen ziehen. Die Enden rasten an den Ecken der Teile ein (Alt gedrückt halten, um sie frei zu setzen), Umschalt hält die Linie in 15°-Schritten. Angezeigt werden die Länge in mm, Breite und Höhe der Strecke und ihr Winkel. Esc löscht die Messung. Ohne Lizenz ist die Web-Vorschau nicht maßstäblich, deshalb ist das Lineal dort aus.
- **Kerben-Werkzeug (V):** Der Knopf **V** über der Bogenvorschau schaltet das Kerben-Werkzeug ein. Es hat oben in seinem Feld zwei Modi. **Kerbe hinzufügen** (Fadenkreuz, Taste **A** wechselt): Klick ein Teil nah am Rand an, am Außenrand oder am Rand eines Lochs darin, um dort eine V-Kerbe mit runder Spitze zu schneiden; eine gelbe Vorschau zeigt, wo sie hinkommt. Nach einer Kerbe geht das Werkzeug zurück auf **Auswählen**, damit ein verirrter Klick keine weitere schneidet; Umschalt-Klick fügt weitere hinzu. Ein Klick direkt neben einer Kerbe wählt diese aus, statt eine zweite zu schneiden. In **Auswählen** wirkt nur ein Klick auf eine Kerbe auf Kerben; ein Klick auf ein Teil wählt sein Decal aus (zum Drehen), und Ziehen woanders verschiebt den Bogen. Stell **Breite** (am Rand), **Länge** (ins Teil) und **Spitze r** (Radius der runden Spitze, damit die Folie nicht einreißt) unter der Vorschau ein oder wähl eine Vorlage (Kleines V, Mittleres V, Langes V, Breites V, Schlitz). **Als Vorlage speichern** behält deine eigenen Werte in diesem Browser. **Esc**, ein Klick auf den leeren Bogen oder **Kerbe hinzufügen** lässt die ausgewählte Kerbe los; ohne ausgewählte Kerbe gelten die Werte im Feld für neue Kerben. In Auswählen klick eine Kerbe an, um sie auszuwählen, zieh sie dann am Rand entlang oder schieb sie mit den Pfeiltasten (1 mm, Umschalt: 5 mm), ändere ihre Werte oder drück Entf. **Verlängerung** ist, wie weit das V über den Rand des Teils hinaus weiterläuft: seine Seiten laufen breiter werdend weiter, damit der Schnitt den Rand sauber trennt, auch wo er schräg auf den Rand trifft (0: ein wenig, je nach Breite). **Drehung** kippt die Kerbe aus der Senkrechten zum Rand, in Grad (gegen den Uhrzeigersinn auf dem Bogen): eintippen, den gelben Knopf knapp hinter der Spitze der gewählten Kerbe ziehen (Umschalt: 5°-Schritte) oder **[** und **]** drücken (1°, Umschalt: 5°). Die Kerbe dreht sich um ihre Öffnung am Rand, auch am Rahmen, und behält ihre Drehung, wenn du sie am Rand entlangschiebst. Ohne gewählte Kerbe bekommen neue Kerben Verlängerung und Drehung aus dem Feld. **Vergrößern** zeigt die Teile groß zum Arbeiten. **In Dehnung einrechnen** (standardmäßig an) lässt die Abwicklung die Kerbe als Schlitz entlang ihrer Mittellinie behandeln: Die Folie darf sich dort öffnen oder schließen, wie der Rahmen es braucht, Dehnungsfarben und -werte zählen die Kerbe also mit, und ein Hinweis zeigt die Dehnung vorher und nachher. Eine Kerbe am Rand eines Lochs wird nur aus dem flachen Teil geschnitten, sie zählt also nicht in der Dehnung mit. Das V wird dann um diesen Schlitz herum ausgeschnitten, und sein rundes Ende reicht bis ans Ende des Schlitzes, damit hinter der Spitze kein Haarschnitt bleibt. Würden die Schlitze die Dehnung verschlechtern, hält die Abwicklung die Folie an den Kerben geschlossen und sagt das. Am Modell wird jede Kerbe als ihr V auf der Oberfläche gezeichnet. Solange das Kerben-Werkzeug an ist, sind die vorgeschlagenen V-Kerben auf dem Bogen nur eine Orientierung: Ein Klick daneben setzt eine Kerbe, er macht nicht diesen Schnitt. Schalt es für eine ausgewählte Kerbe aus (oder ohne Auswahl für neue), dann wird die Kerbe nur aus dem fertigen flachen Teil geschnitten. So oder so wird die Kerbe auf dem Bogen und im SVG/DXF-Export geschnitten; sie ist am Rahmen verankert, bleibt also beim erneuten Abwickeln an ihrem Platz, und das andere Teil eines gespiegelten Decals bekommt dieselbe Kerbe. Reicht eine Kerbe durch das Teil hindurch, warnt FitFlat: Nur das größere Stück bliebe übrig.
- **Kerbengriffe:** Eine ausgewählte Kerbe hat auf dem Bogen neben dem gelben Drehknopf weitere Griffe: das weiße **Quadrat** oben an der Spitze stellt ihre Länge ein, der weiße **Punkt** neben der Öffnung ihre Breite (beide Seiten öffnen oder schließen sich zusammen), die blaue **Raute** unter der Öffnung, außerhalb des Teils, die Verlängerung. Mit Umschalt in ganzen Millimetern; Strg+Z macht eine Änderung rückgängig.
- **Erst bearbeiten, dann Anwenden:** Änderungen an einer Kerbe (Griffe, Zahlen, Drehung, Verschieben, Dehnung berücksichtigen) zeichnen sie nur neu; abgewickelt wird einmal, wenn du fertig bist: **Anwenden** im Feld Kerben oder **Enter**. Das geschieht auch von selbst, wenn du die Kerbe loslässt, eine andere wählst, das Kerben-Werkzeug schließt, Abwickeln drückst oder exportierst.
- **Vorgeschlagene Stellen (H):** Bei eingeschaltetem Kerben-Werkzeug erscheinen die Stellen, an denen ein Schnitt die Dehnung lindern würde, als blaue gestrichelte Linien. Klick eine an, um dort eine Kerbe zu setzen, entlang der Linie, so lang wie die Linie und so breit, wie das V es braucht (deine Einstellungen für Spitze r, Verlängerung und Dehnung berücksichtigen gelten). Eine Stelle mit Kerbe wird nicht mehr gezeigt. **Vorgeschlagene Stellen** im Feld Kerben oder die Taste **H** schaltet die Hilfen ein oder aus; die Wahl bleibt gespeichert.
- **Bogen bearbeiten (E):** zeigt den Schnittbogen über das ganze Fenster, um Kerben bequem zu setzen (**Bogen bearbeiten** im Feld Kerben, der Knopf ⤢ oder die Taste **E**; **Esc** geht zurück). Die Felder für Teil und Kerben schweben in einem kleinen Dock: an der oberen Leiste ziehen; lässt du es nahe einer Ecke oder Seite los, rastet es dort ein. Es bleibt, wo du es hinstellst.
- **V-Breite:** jeder Schnitt öffnet sich auf dem Bogen als V und schließt sich am Rahmen; bei ausgewähltem Decal hat seine Ecke einen gelben Punkt: ziehen macht das V breiter oder schmaler, bis zum einfachen Schlitz.
- **Hintergrund:** Unter den Bogeneinstellungen legt **Hintergrund** fest, wie der Bogen hier aussieht: ein Raster, Punkte oder nichts, auf Schneidematten-Grün, Weiß (wie die Folie), Dunkelgrau oder einer eigenen Farbe. Das ist eine Einstellung dieses Computers, nicht des Projekts, und ändert den Export nicht.
- **Zoom:** über der Vorschau scrollen zoomt dort, wo der Zeiger ist, Ziehen verschiebt, Doppelklick (oder **Alles**) zeigt wieder den ganzen Bogen. **⤢** öffnet eine große Ansicht über den Bildschirm; Esc schließt sie.
- **Namen beschriften**, **Bogenumriss**, **Teile spiegeln** (zum Schneiden von der Rückseite).
- **Saubere Kurven** exportiert glatte Bézierkurven mit wenigen Knoten. **±** legt fest, wie weit exportierte Kurven von der abgewickelten Kontur abweichen dürfen (Standard 0,1 mm); höher ergibt weniger, glattere Knoten.
- **Rolle** — von der Rolle schneiden: der Bogen wird so lang, wie die Teile es brauchen; die Höhe wird ignoriert.
- **Passermarken** — drei Print-and-Cut-Marken in den Ecken; die Teile halten Abstand davon.
- **Entgitterrahmen** — ein Schnittrahmen um jedes Teil und den Bogen, damit sich die Restfolie in Streifen abziehen lässt. Wo zwei Rahmen aneinanderstoßen, steht die gemeinsame Linie nur einmal in der Datei, damit das Messer sie nicht zweimal schneidet.
- **Testquadrat** (standardmäßig an) — ein 50-mm-Quadrat, das mit den Teilen geschnitten wird, an einer freien Stelle (zuerst oben rechts; auf einer Rolle wird sie bei Bedarf länger). Miss es nach dem Schneiden: Es muss genau 50 mm sein. Wenn nicht, hat die Plottersoftware die Datei im falschen Maßstab gelesen; die Prüfung unten sagt, was jede falsche Größe bedeutet.
- **SVG** oder **DXF herunterladen**. Schnittlinien liegen in Millimetern auf der Ebene `cut`; Beschriftungen, Bogenumriss, Passermarken und Entgitterrahmen liegen auf eigenen Ebenen, damit du sie in der Plotter-Software ausblenden oder nutzen kannst.
- **Prüfung vor dem Schneiden:** Jeder Download (SVG, DXF, Druck-PNG und -PDF) prüft zuerst genau das, was in die Datei kommt; **Prüfen** neben DXF zeigt denselben Bericht ohne Download. Findet sie ein Problem, öffnet sie sich, bevor etwas gespeichert wird, mit **Zeigen** neben jedem Fund, das den Bogen dorthin zoomt:
  - *Problem* (der Schnitt ginge schief): ein Stück Linie, das zweimal geschnitten würde (durch den Träger), Teile übereinander, ein Loch, das die Kontur kreuzt, eine Kontur, die sich selbst kreuzt, ein kaputter Pfad, ein Teil über den Bogenrand oder auf einer Passermarke, eine Entgitterlinie durch ein Teil.
  - *Prüfen* (wohl nicht gewollt): ein Decal fehlt, weil es ausgeblendet, nicht geschlossen oder nicht abwickelbar ist; zwei Teile verschiedener Decals mit genau gleicher Größe und Form (eine Kopie, die weg sollte?); Teile näher als 1 mm; kein Platz für das Testquadrat.
  - *Folie*-Hinweise, die den Download nicht aufhalten: Streifen schmaler als **Schmalster Streifen** der Folie, Innenecken enger als ihr **Innenecke r**, Löcher zu klein zum Entgittern und Dehnung entlang einer Schnittkante über der halben Grenze der Folie (gedehnte Kanten schrumpfen zurück und heben sich).
  - Sie nennt auch die Größe, die der Bogen in deiner Plottersoftware haben muss, und eine Tabelle für das Testquadrat: 37,5 mm heißt, die Datei wurde mit 72 dpi gelesen (Import auf 96 dpi stellen oder die DXF nehmen), 66,7 mm umgekehrt, 46,9 oder 53,3 mm mit 90 dpi, 13,2 mm ohne die Millimeter, 500 oder 1270 mm eine DXF als Zentimeter oder Zoll gelesen, und etwa ein halber Millimeter die Vorschub-Kalibrierung des Plotters.
  - Mit Anordnung *Von Hand* packt **Bogen neu anordnen** die Teile neu. Nach dem Download sagt die Notiz unter den Knöpfen, was die Prüfung gefunden hat.

Die Vorschau zeigt Bogengröße, Anzahl der Teile, wie viel Folie genutzt wird und die Fläche. Mit **Dehnung** an sind auch die flachen Teile nach Dehnung eingefärbt.

Ist ein Teil größer als der Bogen, vergrößere den Bogen oder teile das Decal.

### Teile auf dem Bogen
FitFlat legt die Teile selbst an: Jedes wird so gedreht, dass die Box darum so klein wie möglich ist (lange Seite quer), dann werden sie in Reihen gepackt. Mehrere Reihenfolgen und liegende/stehende Drehungen werden probiert, und die Anordnung mit dem wenigsten Folienverbrauch gewinnt. Um ein Teil selbst zu drehen, wähl sein Decal aus (auf dem Bogen oder in der Liste anklicken): Unter der Vorschau legt **↔** es hin (lange Seite quer) und **↕** stellt es auf, und so bleibt es beim Packen des Bogens; **⟲ 90°** / **⟳ 90°** drehen es, das **°**-Feld nimmt jeden Winkel (Pfeiltasten: 1°, Umschalt: 15°), und **Auto** gibt die Drehung an FitFlat zurück (das es dann aufstellen darf, wenn es so besser passt). Das andere Teil eines gespiegelten Decals dreht sich andersherum, damit beide Spiegelbilder bleiben. Die Drehung wird mit dem Projekt gespeichert und lässt sich rückgängig machen.

### Anordnung: automatisch oder von Hand
**Anordnung** in den Bogen-Einstellungen: **Auto** (Standard) packt die Teile wie oben beschrieben. **Von Hand** lässt jedes Teil dort, wo du es hinlegst: Zieh die Teile auf dem Bogen (Umschalt: 5-mm-Schritte); neue Teile beginnen dort, wo das Packen sie hinlegen würde. **Anordnen** packt sie neu (bei Von Hand bleiben sie danach dort liegen und lassen sich verschieben). Schnittdatei und Druckdatei nutzen dieselbe Anordnung.

### Bilder auf Decals (Druck)
Ein Decal kann ein Bild (PNG, JPEG oder WebP) oder eine Vektorgrafik (SVG: Text, Logos, Formen mit Füllung und Kontur) tragen, die auf die Folie gedruckt wird. Wähl das Decal aus, öffne den Reiter Bogen und klick im Teilebereich auf **Bild hinzufügen …**.

- **Vektorgrafik (SVG)** bleibt Vektor: Sie wird genauso verzerrt wie ein Bild, damit sie auf dem Rahmen richtig aussieht, und im Druck-PDF steht sie als scharfe Vektorformen. Ein Logo, Schrift oder ein Bild mit durchsichtigen Teilen kommt so groß, wie es in das Teil passt, längs dazu; ein Foto bedeckt anfangs das Teil. **Einpassen** stellt jederzeit wieder diese Größe her.

- **Auf dem Modell** (Standard): Das Bild liegt maß- und formgetreu auf dem Modell, wie ein Aufkleber. FitFlat legt die Fläche des Decals noch einmal ohne Folienspannung und ohne Schnitte aus, legt das Bild dort hinein und überträgt es auf das flache Folienteil. Der Druck wird vorverzerrt, damit das Bild auf dem Rahmen unverzerrt aussieht, auch über Schnitte und Blätter hinweg.
- **Wie gedruckt:** Das Bild kommt genau so auf das flache Teil, wie es gedruckt wird. Das Modell zeigt dann, wie die Dehnung der Folie es verbiegt, und Schnitte und Blätter unterbrechen es.
- **Aus der Ansicht:** Das Bild wird aus der aktuellen Ansicht wie mit einem Projektor auf das Modell geworfen. Aus diesem Winkel sieht es richtig aus; der Druck wird passend vorverzerrt. Teile des Stücks, die von der Ansicht weg zeigen, bekommen nichts.
- **Anpassen:** Bild ziehen (über dem Modell oder, bei Wie gedruckt, auf dem Bogen), **Alt + Scrollen** ändert die Größe, **Strg + Scrollen** dreht es (Umschalt: größere Schritte). Bei Aus der Ansicht dreht sich der Projektor mit der Ansicht, bis du wieder auf Anpassen klickst. **Füllen** macht das Bild so groß, dass es das ganze Teil samt Beschnitt bedeckt, aufrecht so, wie du das Modell siehst. Breite und Drehung lassen sich auch eintippen.
- **Gespiegelte Decals:** Auch die andere Seite bekommt das Bild. Standardmäßig ist es dort richtig herum lesbar (Text und Logos); mit **Genaues Spiegelbild auf der anderen Seite** wird es ein echtes Spiegelbild.
- **Ersetzen …** tauscht das Bild und behält die Platzierung; **Entfernen** nimmt es ab.

### Druckdateien
- **Beschnitt:** wie weit das Bild jedes Teils über seine Schnittlinie hinausläuft (anfangs 2 mm), damit ein leicht versetzter Schnitt nie einen weißen Rand zeigt.
- **DPI:** die Druckauflösung (anfangs 300). Einen sehr großen Bogen speichert FitFlat mit weniger DPI, wenn der Computer ihn nicht in voller Größe halten kann, und sagt das dann.
- **Druck-PNG:** der Bogen mit dem Bild jedes Teils und Beschnitt, in Druckgröße, mit der Auflösung in der Datei. **Schnittlinien im PNG** zeichnet die Schnittlinien zur Kontrolle dünn in Magenta ein.
- **Druck-PDF:** jeder Bogen eine Seite in echter Größe, der Druck als Bild und die Schnittlinien als Vektorpfad in der Sonderfarbe **CutContour**, die Print-and-Cut-Software (RIPs) als Schnitt liest.
- **Passermarken** (Bogen-Einstellungen) werden mitgedruckt, an denselben Stellen wie in der Schnittdatei, damit eine Print-and-Cut-Maschine den Bogen findet. Druck und SVG-Schnittdatei teilen sich eine Anordnung und liegen deckungsgleich.
- Mit **Teile spiegeln** wird der Druck mit den Teilen gespiegelt (für den Druck auf die Rückseite klarer Folie).

### Folie
Wähle unter **Folie** deine Folie: PPF glänzend, PPF matt, dicke Fahrrad-PPF (9–10 mil), extradickes Schutzband (12–15 mil), gegossene Folie, kalandrierte Folie oder Eigene. Unter der Liste zeigt eine Karte, was die Hersteller für diese Art Folie veröffentlichen (Dicke, Bruchdehnung, Schrumpf, Wärme, Hinweise), mit Links zu den Datenblättern und Merkblättern, aus denen es stammt (XPEL, 3M, Avery Dennison, ORAFOL, RideWrap, invisiFRAME).

Jede Voreinstellung setzt:
- **Max. Dehnung** — ab wann die Dehnungsfarben rot werden, die Etiketten warnen und Entlastungsschnitte vorgeschlagen werden. Hersteller erlauben bei der Montage an komplexen Stellen deutlich mehr (3M: nicht mehr als 15 % für seine Protection Wrap Film; Avery: unter 10 % für seine PVC-Schutzfolie), aber ein vorgeschnittenes Teil muss auf seiner Linie landen, darum bleiben die Voreinstellungen weit darunter: 4 % für glänzende PPF, 3 % für matte und dicke PPF und gegossene Folie, 2 % für extradickes Band, 1,5 % für kalandrierte Folie.
- **Entlang der Schnittkante** zählt die Hälfte der Max. Dehnung: 3M sagt, Folie solle an den Kanten nicht gedehnt werden, weil gedehnte Kanten zurückschrumpfen und sich heben. Die Prüfung vor dem Download zeigt Kanten darüber.
- **Schmalster Streifen** und **Innenecke r** — der schmalste Streifen und die engste Innenecke, die die Folie verträgt. Für Vinyl sind es die von 3M empfohlenen Mindestschnittgrößen (Wrapfolie mit Luftkanal-Kleber: 6,35 mm und 3,18 mm; dünnes Vinyl auf Papierträger: 1,02 mm und 0,61 mm). Für PPF veröffentlichen die Hersteller keine, daher sind es dort FitFlats Startwerte (3 mm und 1,5 mm, mehr für dickere Folie). Die Prüfung vor dem Download nutzt sie.
- **Folie auf Spannung** — an für PPF und gegossene Folie, aus für kalandrierte Folie, die ein Formgedächtnis hat und sich gedehnt am meisten abhebt (3M).

Eine geänderte Zahl macht die Voreinstellung zu *Eigene*. Alles sind Startwerte; prüfe das Datenblatt deiner Folie.

Die **Kontur ist nie länger als am Rahmen.** Zu lange Folie am Rand würde Falten werfen, daher behält der Rand bei Wölbungen seine echte Länge und die überschüssige Folie erscheint als Überschuss (blau), die Stelle für eine V-Kerbe: ihre Basis ist die Folie, die herauskommt. Bei sattelförmigen Stellen darf der Rand etwas kürzer als am Rahmen herauskommen, innerhalb der Dehngrenze der Folie, und der Monteur dehnt ihn bis zur Linie (Rot am Rand statt falschem Blau innen). Mit ausgeschaltetem **Folie straff ziehen** behält die Kontur überall genau ihre echte Länge.

**Folie auf Spannung** (standardmäßig an) wickelt so ab, wie ein Folierer die Folie aufbringt: wo der Rahmen gewölbt ist, darf das Schnittteil etwas kleiner als die Fläche werden (bis 60 % der max. Dehnung), nie größer. Die Wölbung geht dann in Spannung, die die Folie verträgt, statt in überschüssige Folie, die Falten wirft. Gerade Rohre bleiben maßhaltig. Ausschalten für exakte Maße überall.

### Größen (Gradierung)
Bei Rahmen aus einer Geometrie-Voreinstellung oder Tabelle mit mehreren Größen listet **Größen** sie auf. Zeichne die Decals einmal auf einer Größe; sie werden entlang jedes Rohrs auf die anderen Größen übertragen — **mit gleichem Abstand zum näheren Rohrende** (an den Verbindungen bleiben sie, wo sie sind) oder **mit der Rohrlänge skaliert**. **Größe zeigen** lädt eine andere Größe mit den übertragenen Decals. **Alle Größen herunterladen** wickelt die Decals für jede angehakte Größe ab und speichert ein SVG mit einem beschrifteten Block je Größe, oder **eine Datei je Größe**.

---

## 13. Projekte speichern

Deine Arbeit wird **in diesem Browser** (auf diesem Computer) gespeichert. Der Projektname in der oberen Leiste zeigt einen Punkt, solange es ungespeicherte Änderungen gibt; ein Klick darauf öffnet **Projekte**.

- **Speichern** (Strg+S): beim ersten Mal fragt es nach einem Namen und dann nach dem **Ordner** für das Projekt (das Ordnerfenster deines Computers). Es schreibt dort *Name*.fitflat.json, und jedes weitere Speichern aktualisiert diese Datei, ohne erneut zu fragen. **In anderem Ordner speichern…** (im Speichern-Menü) wählt einen neuen Ordner; **Als neues Projekt speichern** fragt erneut nach Name und Ordner. **Umbenennen…** benennt auch die Datei im Ordner um. Eine Kopie bleibt außerdem unter Projekte. (Firefox und Safari haben kein Ordnerfenster: Dort speichert Speichern das Projekt unter Projekte, und **Herunterladen** gibt dir die Datei.)
- **Projekte** listet deine gespeicherten Projekte mit Bild, Rahmen und Anzahl der Decals. Suchen und sortieren; **Öffnen**, **Umbenennen**, **Duplizieren**, **Herunterladen** (eine `.json`-Datei) oder **Löschen**.
- **Automatisch speichern**: eine Kopie wird als *Letzte Sitzung* etwa zwei Sekunden nach jeder Änderung gespeichert, beim Wechsel weg vom Tab oder beim Schließen und alle halbe Minute. Nach einem Neuladen oder Absturz bietet FitFlat sie sofort an: **Wiederherstellen** holt sie zurück (sie bleibt auch in Projekte). Neuladen oder Schließen mit ungespeicherten Änderungen lässt den Browser erst nachfragen (*Seite verlassen?*), und ein Rechtsklick in FitFlat öffnet nicht mehr das Browsermenü mit seinem *Neu laden*.
- **Vorlagen** sind ein Rahmen mit den Decals, die du darauf immer verwendest (zum Beispiel für ein Radmodell). **Aktuelles als Vorlage speichern**, dann öffnet **Neu daraus** eine Kopie als neues Projekt; die Vorlage selbst bleibt unverändert.
- **Decal-Vorlagen** sind einzelne Decals, gespeichert mit *In Bibliothek speichern* im Decal-Panel. **Platziere** eine auf jedem Rahmen wie SVG-Grafik: über das Modell fahren, klicken, anpassen, Anwenden. Lade alle Decal-Vorlagen als eine Datei herunter oder füge Vorlagen aus so einer Datei hinzu.
- **Herunterladen** speichert eine Vorlage als SVG-Datei in mm, **Alle herunterladen** alle in einer Datei, **Aus Dateien hinzufügen…** lädt SVG-Dateien (je mit geschlossenen Umrissen, in mm) oder eine solche Datei.
- **Vorlagenordner…** (im Tab Decal-Vorlagen) lädt und speichert Vorlagen in einem eigenen Ordner, z. B. einem gemeinsamen Ordner im Firmennetz, getrennt vom Ort deiner Projekte. Jede Vorlage dort ist eine SVG-Datei, und jede SVG, die du in den Ordner kopierst, erscheint als Vorlage. **Diesen Ordner nicht mehr nutzen** speichert Vorlagen wieder bei den Projekten.
- **Abwicklungen bleiben im Projekt.** Ein geöffnetes Projekt (oder eine heruntergeladene `.json`) zeigt alle Decals sofort abgewickelt, ohne sie neu zu berechnen. Nur wenn sich der Rahmen oder die Abwicklung der App seitdem geändert hat, wird neu abgewickelt.
- **Öffnen** in der oberen Leiste öffnet weiterhin Dateien: Modelle (.glb, .obj, .stl, .fbx, .ply, .3mf, .dae, Punktwolken, .blend), Projekte (.json) und SVG-Grafik.

Der Browserspeicher gehört zu diesem Browser auf diesem Computer. Um Arbeit auf einen anderen Computer zu bringen oder als Sicherung, nutze **Herunterladen** und öffne die Datei dort.

### Projekte in einem Ordner speichern

Beim ersten Start fragt FitFlat, wo deine Projekte liegen sollen: **Ordner wählen …** oder **Im Browser behalten**. Ändern kannst du das jederzeit unter **Einstellungen → Projekte** oder in **Projekte** mit **Ordner verwenden …** / **Ordner wechseln …**.

Standardmäßig bleibt alles im Browser. In **Projekte** speichert **Ordner verwenden …** Projekte, Startpunkte und Decal-Vorlagen stattdessen als Dateien in einem Ordner deiner Wahl: auf der Festplatte, auf einem USB-Stick oder auf einem Netzlaufwerk der Firma.

- Jedes Projekt ist eine `.fitflat.json`-Datei mit dem Projektnamen; sie lässt sich auch mit **Öffnen** laden. Startpunkte landen im Unterordner *Starting points*, die letzte Sitzung in *Autosave*, Decal-Vorlagen in *FitFlat templates.json*.
- Umbenennen, Duplizieren und Löschen in Projekte ändern die Dateien im Ordner.
- **Browser-Projekte hierher kopieren** kopiert, was du im Browser gespeichert hast, in den Ordner. **Diesen Browser verwenden** schaltet zurück; der Ordner bleibt, wie er ist.
- Der Browser fragt einmal um Erlaubnis, den Ordner zu nutzen. Nach einem Neustart fragt er eventuell erneut: Projekte öffnen und **Wieder verbinden** klicken.
- Ordner funktionieren in Chrome und Edge. Firefox und Safari speichern Projekte im Browser; dort Herunterladen und Öffnen nutzen.

---

## 14. Panels und Sprache

- Jedes Panel hat einen **Griff** (⋮⋮) und eine **Nadel**. Zieh ein Panel an eine beliebige Stelle; leg es nahe einem Rand oder in einer Ecke ab, um es dort anzuheften. Die Nadel löst ein angeheftetes Panel oder heftet ein freies am nächsten Rand an.
- Panels überlappen sich nie: ein Panel im Weg weicht aus. Leg ein Panel neben ein anderes, und es rastet daran ein, so kannst du Panels stapeln.
- Jedes Panel hat eine **Dreh**-Taste, um zwischen Zeile und Spalte zu wechseln, und eine **Einklapp**-Taste (⌄), die es auf seinen Namen zusammenklappt; ein weiterer Klick öffnet es wieder.
- Am linken oder rechten Rand angeheftet steht ein Panel als Spalte, oben oder unten liegt es als Zeile (außer du hast es selbst gedreht).
- **Layout** in der oberen Leiste wechselt zwischen Panel-Anordnungen: *Zeichnen*, *Bearbeiten* und *Aufgeräumt*. Ordne die Panels nach Wunsch an und wähle *Aktuelle behalten…*, um diese Anordnung in der gezeigten zu speichern.
- **Panels zurücksetzen** (im Ansicht-Panel) stellt alles wieder her. Dein Layout wird gespeichert.
- **EN | DE** wechselt die Sprache. Deutschsprachige Browser starten auf Deutsch.

---

## 15. Tastenkürzel

| Taste | Aktion |
|---|---|
| D / V / K / A | Zeichnen / Bearbeiten / Schneiden / Fläche |
| Strg+Z / Strg+Umschalt+Z (Strg+Y) | Rückgängig / Wiederholen |
| Enter | Form schließen · Schnitt anwenden · Platzierung anwenden |
| Esc | Zeichnen beenden · Schnittlinie löschen · Abwickeln anhalten · Abbrechen |
| Rücktaste / Entf | Ausgewählte Punkte löschen · ohne ausgewählte Punkte das ausgewählte Decal · letzten Punkt der Schnittlinie oder Kontur entfernen |
| Strg+A | Alle Punkte des Decals auswählen |
| Strg+D | Ausgewähltes Decal duplizieren |
| M | Ausgewählte Punkte zusammenführen |
| S | Linie vom ersten bis zum letzten ausgewählten Punkt begradigen |
| F | Auf Auswahl zoomen |
| L | Live-Abwicklung an / aus |
| U oder Umschalt+Leertaste | Geänderte Decals abwickeln (bei ausgeschalteter Live-Abwicklung) |
| Pfeiltasten (Umschalt) | Ausgewählte Punkte schieben |
| X / Y / Z (beim Ziehen) | Bewegung auf eine Achse sperren |
| Strg + Scrollen / Alt + Scrollen | Decal oder Auswahl drehen / skalieren (Umschalt: größere Schritte) |
| Alt + Scrollen / Ziehen (in Bearbeiten nichts ausgewählt) | Präzision: Ansicht mit einem Fünftel der Geschwindigkeit zoomen, drehen und verschieben |
| T | Schneiden: Durchschneiden an/aus |
| J | Spiegel: Naht-Fang an/aus |
| 1 … 3 | Bereiche: Decal, Bogen, Ansicht |
| Alt+1 / 3 / 7 oder Ziffernblock 1 / 3 / 7 | Ansicht rechts / vorne / oben (Strg: links / hinten / unten) |
| Alt+4 / 6, 8 / 2 oder Ziffernblock | Ansicht um 45° drehen / kippen |
| Alt+5 oder Ziffernblock 5 | Perspektive / Ortho |
| Tab (halten) | Stil Glas: Kreismenü der Bereiche und Werkzeuge; kurz tippen springt zum letzten Bereich |
| ` (halten) | Stil Glas: Kreismenü der Ansichten |
| 0 (Pos1) | Rahmen einpassen |
| G | Raster an/aus |
| Alt+Z | Rahmen durchsichtig an/aus |
| R, [ , ] | SVG-Platzierung: drehen, kleiner, größer |
| Leertaste + Ziehen | Ansicht drehen (auch über dem Modell) |

Auf dem Mac ⌘ statt Strg verwenden.

**Eigene Tastenkürzel:** **Hilfe › Tastenkürzel** (oder **Einstellungen › Tastenkürzel › Ändern…**) zeigt alle Tasten. Klick eine Taste an und drück die gewünschte (Esc behält die alte). Eine Taste, die schon für etwas anderes vergeben ist, wird abgelehnt, mit einem Hinweis wofür; gib dieser Aktion zuerst eine andere Taste. Die neue Taste ersetzt die eingebaute, und Umschalt funktioniert weiter, wo die Aktion es nutzt (etwa R / Umschalt R). Tasten für das Platzieren von Grafiken, das Schneidewerkzeug und das Kerben-Werkzeug gelten nur dort und dürfen sich deshalb untereinander überschneiden. ↺ neben einer Taste holt die eingebaute zurück, **Alle zurücksetzen** alle. Mausgesten, Pfeiltasten, Enter, Esc und Entf behalten ihre Aufgaben. Deine Tasten bleiben in diesem Browser gespeichert.

---

## 16. Tipps und Problemlösung

- **„Die Kontur springt auf ein getrenntes Teil des Modells“** — halte jedes Decal auf einer zusammenhängenden Fläche (einem Rohr).
- **„Diese Form umschließt ein Rohr ganz“** — lass eine kleine Lücke, damit die Folie flach liegen kann.
- **Hohe Dehnung (rot)** — schalte *Dehnung* ein, um zu sehen, wo Entlastungsschnitte hingehören, drück *Entlastungsschnitte* in der Liste, mach das Decal um das Rohr herum schmaler oder teile es mit dem Schneidewerkzeug.
- **Modell wirkt winzig oder riesig, oder Zoomen fühlt sich falsch an** — die Einheit stimmt nicht. Wähle die richtige unter *Modelleinheit* (obere Leiste) oder öffne das Modell neu.
- **Zu viele Punkte** — nutze *Vereinfachen*. Für den Export erhöhe die Toleranz **±** unter *Saubere Kurven*.
- **Ein Decal lässt sich nicht anklicken, weil ein anderes darüber liegt** — sperre das störende.
- **Auf der Rückseite zeichnen** — mach den Rahmen durchsichtig (Alt+Z) oder dreh die Ansicht.
- Das Werkzeug läuft vollständig in deinem Browser; nichts wird hochgeladen.

---

© 2026 Maksym Soldatkin. Alle Rechte vorbehalten. FitFlat darf nur mit einer gültigen Lizenz oder schriftlicher Erlaubnis genutzt werden; siehe die [Nutzungsbedingungen](https://fitflat.app/terms/de.html).
