# Physiology atlas

An interactive human body for learning physiology, with the level of detail matched to the profession. A speech therapy student sees the surface, a medical student sees the mechanism, and anyone can go deeper on any topic.

Choose a profession, tap an organ, and the page shows that system at the right depth.

![Physiology atlas, immunity at the dentistry depth](docs/preview.png)

## Try it

- **Online:** open [ardaguerel.github.io/physiology-atlas](https://ardaguerel.github.io/physiology-atlas/) on a computer or a phone. Nothing to install.
- **One file:** download [`share/physiology-atlas.html`](share/physiology-atlas.html) (8.4 MB) and open it in a browser. It works offline. On a phone, open it in the browser too, because the preview in some apps shows only a still picture.
- **Your own copy:** the root of this repository is a static site, so GitHub Pages can serve a fork as it is (Settings → Pages → Deploy from a branch → `main`, `/ (root)`).

## What is in it

- **15 systems:** nerves, vision, hearing, voice and swallowing, breathing, heart, blood, immunity, digestion, kidneys, hormones, muscle, bone, skin and reproduction.
- **Four depths:** surface, core, detailed and mechanism, with a starting depth for medicine, dentistry, pharmacy, nursing, physiotherapy and speech therapy.
- **A 3D body** to turn and zoom, with organ, muscle and bone layers.
- **Close-ups** with labelled parts, and a **working figure** for each system, such as firing a nerve cell or following a swallow.
- **Key numbers** with sources, and examples from **diseases and biotech products** with their EU, US and Türkiye status.
- **120 questions**, five shown at a time to suit the depth, each explained.

Nothing is sent anywhere. The page has no server, no tracking and no outside requests. It keeps your chosen profession and depth in your own browser.

## Türkçe

Sağlık bilimleri öğrencileri için etkileşimli bir fizyoloji atlası. Meslek seçildiğinde (tıp, diş hekimliği, eczacılık, hemşirelik, fizyoterapi, dil ve konuşma terapisi) her sistemin ayrıntı düzeyi buna göre ayarlanır. Üç boyutlu beden modeli, işaretli yakın plan görseller, hareketli şekiller, kaynaklı değerler ve açıklamalı sorular içerir. Metinler İngilizcedir. Kurulum gerektirmez: [Bağlantıyı](https://ardaguerel.github.io/physiology-atlas/) açmak ya da `share/physiology-atlas.html` dosyasını indirip tarayıcıda açmak yeterlidir. Eğitim amaçlıdır, klinik karar için kullanılmaz.

## Limits

- **For learning, not for clinical decisions.** The text has not yet been reviewed by a physiologist or a lecturer. Corrections are welcome as issues.
- **Starting depths are a judgement**, informed by a small set of Turkish syllabuses and the national core curricula. They are not an official mapping.
- **Türkiye status will age.** Licences come from the TİTCK lists of [licensed medicines](https://www.titck.gov.tr/dinamikmodul/85) (25 December 2026) and [medicines brought from abroad](https://www.titck.gov.tr/dinamikmodul/126). SGK lines come from official lists read on 24 December 2026. Where SGK cover could not be confirmed, the page says so, and one line rests on a secondary source and is marked.
- **Computer-generated pictures.** The close-ups were rendered from 3D models. They are not photographs, and the cell scenes are illustrations.
- **One body.** The scan behind the 3D model is of one adult man. Some parts were modelled by hand; the list is in [LICENSE-3D-AND-IMAGES.md](LICENSE-3D-AND-IMAGES.md).

## Working on it

There is no build step for the website. Edit a file and reload the page. The 3D body needs a local server, because browsers block file loading from disk:

```
python -m http.server
```

| Folder or file | Content |
|---|---|
| `index.html` | layout and styles |
| `js/content.js`, `js/more.js` | topics, professions, references, curriculum notes |
| `js/quiz.js` | questions |
| `js/plates.js`, `js/pins.js` | labelled parts and pin positions |
| `js/sources.js` | key numbers with their source pages |
| `js/clinic.js` | diseases |
| `js/research.js` | products, with their EU, US and Türkiye status |
| `js/figures.js`, `js/figures2.js` | working figures |
| `js/body.js`, `js/app.js` | 3D body and page behaviour |
| `models/`, `img/` | 3D models and close-ups |
| `vendor/` | three.js and fonts |
| `share/` | the one-file version |
| `tools/` | scripts for the one-file version and the pictures |

After a change, with Node 18 or later (no packages to install):

```
node --test
node tools/build-single-file.mjs
```

To remove hidden metadata from the pictures, which is optional (Python 3.8 or later, no packages):

```
python tools/remove-picture-metadata.py
```

Each number, disease and product is defined in one place only, so a correction needs one edit. The first command checks that the content fits together. The second rebuilds the one-file version.

## Licence

- Code and text: MIT © 2026 Arda Gürel.
- 3D models and pictures: adapted from [BodyParts3D](https://doi.org/10.18908/lsdba.nbdc00837-000), © The Database Center for Life Science, [CC Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [LICENSE-3D-AND-IMAGES.md](LICENSE-3D-AND-IMAGES.md).
- [three.js](https://threejs.org/) r128: MIT. Red Hat Display and Red Hat Text: SIL Open Font License 1.1.

## Author

Arda Gürel, clinical research specialist. [Online CV](https://ardaguerel.github.io/CV/) · [LinkedIn](https://www.linkedin.com/in/ardagurel)
