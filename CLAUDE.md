# Tonttikeisari – ohjeet Claudelle

Tämä projekti aloitettiin claude.ai-keskustelussa. Tähän on koottu sen keskustelun taustatiedot, jotta työtä voi jatkaa Claude Codessa.

## Tausta

- Käyttäjä pyysi kiinteistöpeliä, joka on "parempi kuin richup.com". Peli tehtiin **omana, alkuperäisenä pelinä**: Richupia ei kopioitu, eikä Monopolyn nimeä, lautaa, ulkoasua tai korttitekstejä käytetä. Pidä se niin: älä lisää Monopolyn tai Richupin nimiä, logoja, grafiikkaa tai korttitekstejä. Pelimekaniikat (noppa, vuokrat, talot, huutokauppa) ovat yleisiä ja sallittuja.
- Käyttöliittymän kieli on **suomi**. Käyttäjä kirjoittaa suomeksi.
- Peli on julkaistu claude.ai-artefaktina (Tonttikeisari). Tämä repo on sen lähdekoodi.

## Rakenne

Kaikki on tiedostossa `index.html` (HTML + CSS + yksi `<script>`-lohko, ei kirjastoja). Fontit Rubik (otsikot, ruutujen nimet) ja Inter (leipäteksti) tulevat Google Fontsista, ja niille on varafontit.

Ulkoasu on aina tumma revontuliteema (`color-scheme: dark`): päävärinä revontulenvihreä `--go`, varoitusvärinä puolukanpunainen `--acc` ja korostuksena kulta `--gold`. Kaupunkiruuduissa ryhmän väri hehkuu ruudun sisäreunasta, ja omistetuissa ruuduissa näkyvät omistajan hahmo ja nykyinen vuokra. Laudan keskellä on SVG-revontulimaisema (`drawScene`). Käyttäjä piti ensimmäistä, vaaleaa järvimaisemaversiota huonona.

Skriptin osat järjestyksessä:

- **Data:** `GR` (ryhmät: väri `c`, talon hinta `h`), `T` (40 ruutua: `t` = tyyppi `start|prop|port|util|tax|chance|chest|jail|free|gojail`), `CH` / `CC` (Sattuma- ja Yllätys-kortit), `TOK` + `FACE` (kuusi eläinhahmoa SVG:nä). Vuokrataulukko `t.r` lasketaan hinnasta: perusvuokra = 8 % hinnasta, ja talotasot ovat 5×, 15×, 40×, 50× ja 60×.
- **Tila:** yksi JSON-olio `S` (pelaajat, `S.pr[i] = {o: omistaja, h: talot 0–5, m: pantattu}`, pakat, loki, `hist` varallisuuskaaviota varten). `UI` sisältää vain käyttöliittymän tilan.
- **Moottori:** asynkroninen. `run()` → `turn()` → `roll` / `moveBy` / `land` / `offer` / `auction` / `card` / `pay`. Ihmisen päätökset odotetaan `wait(kind, data)`:lla, ja painikkeet ratkaisevat ne `act(v)`:llä. Odotustyypit: `roll`, `jail`, `buy`, `end`, `debt`, `card`, `auction`, `tradeAsk`.
- **Keskeytys:** `GEN`-laskuri. `sleep()` ja `wait()` hylkäävät `ABORT`-arvolla, kun uusi peli alkaa. Jokaisen moottorin odotuksen täytyy kulkea `sleep`- tai `wait`-funktion kautta, muuten vanha peli voi muokata uutta tilaa.
- **Piirto:** `render()` niputtaa piirron `requestAnimationFrame`-kutsuun → `draw()`. Pelinappulat ovat erillisessä `#tokens`-kerroksessa, ja ne sijoitetaan ruudun sisäreunalle (`placeTokens`).
- **Botit:** `botBuy`, `botMax` / `botBid` / `settle` (huutokauppa; pelkkien bottien huutokauppa ratkaistaan heti toiseksi korkeimman tarjouksen mukaan), `botJail`, `botRaise` (rahan hankinta velkaan), `botManage` (lunastus + rakentaminen), `botTrade` + `botAccept` (arvio `score()`-funktiolla, joka painottaa täysiä ryhmiä). `botTrade` tarjoaa sitä enemmän rahaa ryhmän täydentävästä kohteesta, mitä pidempään peli on kestänyt (kierroksesta 30 alkaen), ja kierroksesta 25 alkaen se ostaa myös kohteita, jotka vievät lähemmäs täyttä ryhmää. Ilman tätä noin neljännes bottipeleistä jumittui loputtomiin ilman taloja.
- **Tallennus:** `save()` vain vuoron alussa (`S.rolled === false`), avaimella `tonttikeisari.peli.v1`. Asetukset tallentuvat avaimella `tonttikeisari.asetukset.v1`. Jos tallennusmuoto muuttuu, vanhat tallennukset pitää muuntaa tai avain vaihtaa.
- **Testikoukku:** `window.TK = {newGame, S, act, UI}`. Nopeus `'testi'` poistaa viiveet. Silloin `run()` antaa selaimelle vuoron jokaisen pelivuoron alussa (`sleep(1)`), jotta testit voivat seurata peliä.

## Testaus

Aja muutosten jälkeen `python3 tests/bots.py` (ei virheitä, ei negatiivisia saldoja, ei konkurssiin menneitä omistajia) ja `python3 tests/human.py` (käy läpi kaikki ihmisen odotustyypit). Ulkoasun voi tarkistaa ajamalla `python3 tests/shots.py`.

## Ideoita jatkoon

- Verkkomoninpeli (pelaajat omilla laitteillaan) – vaatii palvelimen tai jaetun tilan
- Talojen ja hotellien määrärajoitus pankissa
- Äänet ja animaatioasetukset
- Kumoa-toiminto omalle vuorolle
