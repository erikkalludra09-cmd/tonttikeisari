# Tonttikeisari

Selaimessa pelattava kiinteistöpeli suomalaisilla kaupungeilla. Heitä noppaa, osta kaupunkeja, satamia ja laitoksia, kerää vuokria, rakenna taloja ja hotelleja, käy kauppaa ja osallistu huutokauppoihin.

**Pelaa:** https://erikkalludra09-cmd.github.io/tonttikeisari/

Koko peli on yksi tiedosto: `index.html`. Sen voi myös avata suoraan selaimessa. Asennuksia tai palvelinta ei tarvita.

## Ominaisuudet

- 2–6 pelaajaa samalla laitteella, ja mukaan voi ottaa botteja kolmella vaikeustasolla (helppo, normaali, vaikea)
- 40 ruudun lauta: 22 kaupunkia kahdeksassa ryhmässä, 4 satamaa, 2 laitosta sekä Sattuma- ja Yllätys-kortit
- Huutokauppa, kun kohde jää ostamatta
- Kaupankäynti kohteilla ja rahalla; botit arvioivat tarjoukset ja tekevät myös omia tarjouksiaan
- Talot ja hotellit tasaisen rakentamisen säännöllä, panttaus ja lunastus, vankila ja konkurssi
- Valinnaiset säännöt: aloitusraha, kierrosraja, Mökkiloma-potti ja tuplapalkka Lähtöön osuessa
- Varallisuuskaavio kierroksittain ja tulostaulukko pelin lopussa
- Peli tallentuu automaattisesti selaimen localStorageen jokaisen vuoron alussa
- Toimii puhelimella, ja siinä on vaalea ja tumma teema

## Testit

Testit ajavat pelin Playwrightilla Chromiumissa.

```bash
pip install playwright && playwright install chromium
python3 tests/bots.py    # 12 bottipeliä loppuun asti, tarkistaa pelitilan johdonmukaisuuden
python3 tests/human.py   # kaksi skriptattua ihmispelaajaa ja botit, klikkaa sivun painikkeita
python3 tests/shots.py   # kuvakaappaukset (työpöytä vaalea/tumma, mobiili)
```
