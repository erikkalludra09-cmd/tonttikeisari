# Tonttikeisari – ohjeet Claudelle

Tämä projekti aloitettiin claude.ai-keskustelussa. Tähän on koottu sen keskustelun taustatiedot, jotta työtä voi jatkaa Claude Codessa.

## Tausta

- Käyttäjä pyysi kiinteistöpeliä, joka on "parempi kuin richup.com". Peli tehtiin **omana, alkuperäisenä pelinä**: Richupia ei kopioitu, eikä Monopolyn nimeä, lautaa, ulkoasua, ruutujärjestystä, hintoja tai korttitekstejä käytetä. Pidä se niin: älä lisää Monopolyn tai Richupin nimiä, logoja, grafiikkaa, korttitekstejä tai niiden tunnettuja fraaseja. Pelimekaniikat (noppa, vuokrat, talot, huutokauppa) ovat yleisiä ja sallittuja. Ruutujärjestys, hinnat, talojen hinnat, satamien ja laitosten vuokrat sekä molemmat korttipakat on tehty tarkoituksella omiksi.
- Käyttöliittymän kieli on **englanti** (käyttäjän pyyntö). Käyttäjä itse kirjoittaa suomeksi, joten vastaa hänelle suomeksi.
- Meemianimaatiot ovat omia: piirretyt SVG-esineet (pizza, rinkeli, sushi jne.), maan lippu ja yleinen huudahdus. Älä käytä tunnettuja meemikuvia tai -hahmoja, koska ne ovat tekijänoikeuden alaisia.
- Peli on julkaistu claude.ai-artefaktina (Tonttikeisari) ja GitHub Pagesissa. Tämä repo on sen lähdekoodi.

## Rakenne

Kaikki on tiedostossa `index.html` (HTML + CSS + yksi `<script>`-lohko, ei kirjastoja). Fontit Rubik (otsikot), Inter (leipäteksti) ja Anton (meemitekstit) tulevat Google Fontsista, ja niille on varafontit.

Ulkoasu on aina tumma revontuliteema (`color-scheme: dark`): päävärinä revontulenvihreä `--go`, varoitusvärinä `--acc` ja korostuksena kulta `--gold`. Kaupunkiruuduissa maan väri hehkuu ruudun sisäreunasta ja lippu näkyy nimen yläpuolella. Omistetuissa ruuduissa näkyvät omistajan hahmo ja nykyinen vuokra. Laudan keskellä on SVG-revontulimaisema (`drawScene`).

Skriptin osat järjestyksessä:

- **Data:** `GR` (kahdeksan maata: väri `c`, talon hinta `h`, maakoodi `k`, nimi `n`), `T` (40 ruutua: `t` = tyyppi `start|prop|port|util|tax|chance|chest|jail|free|gojail`), `PORTR` (satamavuokrat), `CH` / `CC` (Fortune- ja Surprise-kortit), `TOK` + `FACE` (kuusi eläinhahmoa), `FLAG` (liput SVG:nä), `ITEM` + `MEME` (meemianimaatiot maittain). Vuokrataulukko `t.r` lasketaan hinnasta: perusvuokra = 8 % hinnasta, ja talotasot ovat 5×, 15×, 40×, 50× ja 60×. Palkka `SAL` = $220 ja vankilamaksu `JF` = $60.
- **Tila:** yksi JSON-olio `S` (pelaajat, `S.pr[i] = {o: omistaja, h: talot 0–5, m: pantattu}`, pakat, loki, `hist` varallisuuskaaviota varten). `UI` sisältää vain käyttöliittymän tilan.
- **Moottori:** asynkroninen. `run()` → `turn()` → `roll` / `moveBy` / `land` / `offer` / `auction` / `card` / `pay`. Ihmisen päätökset odotetaan `wait(kind, data)`:lla, ja painikkeet ratkaisevat ne `act(v)`:llä. Odotustyypit: `roll`, `jail`, `buy`, `end`, `debt`, `card`, `auction`, `tradeAsk`.
- **Keskeytys:** `GEN`-laskuri. `sleep()` ja `wait()` hylkäävät `ABORT`-arvolla, kun uusi peli alkaa. Jokaisen moottorin odotuksen täytyy kulkea `sleep`- tai `wait`-funktion kautta, muuten vanha peli voi muokata uutta tilaa.
- **Nopat:** CSS 3D -kuutiot (`buildDie`, `setDie`). `FROT` kertoo, mihin asentoon kuutio käännetään, jotta haluttu silmäluku on edessä; heitossa lisätään täysiä kierroksia.
- **Meemit:** `meme(i)` kutsutaan `bought(i)`:n kautta, kun kaupunki ostetaan tai voitetaan huutokaupassa. Se ei pysäytä peliä, ja testinopeudella se ohitetaan.
- **Piirto:** `render()` niputtaa piirron `requestAnimationFrame`-kutsuun → `draw()`. Pelinappulat ovat erillisessä `#tokens`-kerroksessa, ja ne sijoitetaan ruudun sisäreunalle (`placeTokens`).
- **Botit:** `botBuy`, `botMax` / `botBid` / `settle` (huutokauppa; pelkkien bottien huutokauppa ratkaistaan heti toiseksi korkeimman tarjouksen mukaan), `botJail`, `botRaise` (rahan hankinta velkaan), `botManage` (lunastus + rakentaminen), `botTrade` + `botAccept` (arvio `score()`-funktiolla, joka painottaa täysiä ryhmiä). `botTrade` tarjoaa sitä enemmän rahaa ryhmän täydentävästä kohteesta, mitä pidempään peli on kestänyt (kierroksesta 30 alkaen), ja kierroksesta 25 alkaen se ostaa myös kohteita, jotka vievät lähemmäs täyttä ryhmää. Ilman tätä noin neljännes bottipeleistä jumittui loputtomiin ilman taloja.
- **Tallennus:** `save()` vain vuoron alussa (`S.rolled === false`), avaimella `tonttikeisari.game.v2`. Asetukset tallentuvat avaimella `tonttikeisari.settings.v2`. Avaimet vaihdettiin, kun lauta muuttui kansainväliseksi. Jos tallennusmuoto muuttuu taas, vanhat tallennukset pitää muuntaa tai avain vaihtaa.
- **Testikoukku:** `window.TK = {newGame, S, act, UI, meme}`. Nopeudet ovat `slow`, `normal`, `fast` ja `test`. Testinopeus poistaa viiveet, ja silloin `run()` antaa selaimelle vuoron jokaisen pelivuoron alussa (`sleep(1)`), jotta testit voivat seurata peliä.

## Testaus

Aja muutosten jälkeen `python3 tests/bots.py` (ei virheitä, ei negatiivisia saldoja, ei konkurssiin menneitä omistajia) ja `python3 tests/human.py` (käy läpi kaikki ihmisen odotustyypit). Ulkoasun voi tarkistaa ajamalla `python3 tests/shots.py`. Aja testit yksi kerrallaan, koska kaksi Chromiumia yhtä aikaa voi kuluttaa muistin loppuun.

## Ideoita jatkoon

- Verkkomoninpeli (pelaajat omilla laitteillaan) – vaatii palvelimen tai jaetun tilan
- Talojen ja hotellien määrärajoitus pankissa
- Äänet ja animaatioasetukset
- Kumoa-toiminto omalle vuorolle
