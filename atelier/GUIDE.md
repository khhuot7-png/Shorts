# Cashé : guide de fabrication

Chaîne TikTok @cashe.co, en français. Chaque épisode montre où une marque connue gagne vraiment son argent.

## Un bon épisode
- Vertical 1080x1920, 30 images/s. Tant que le compte a moins de 10 000 abonnés : 20 à 30 secondes, pour que les gens regardent jusqu'au bout. Au-delà : plus de 60 secondes, durée exigée pour être rémunéré.
- Premiers résultats (24 décembre 2026) : 3 secondes regardées en moyenne sur McDonald's (66 s, sans voix). L'accroche doit donc montrer un choc visuel avant la première seconde.
- Écris et génère la voix d'abord, puis cale chaque mot à l'écran sur elle (modèle : exemples/ferrari_court.html). Un changement de plan toutes les 2 à 4 secondes, et une dernière image qui enchaîne avec la première.
- Une voix off française raconte l'épisode, en plus du texte à l'écran, de la musique et des bruitages. L'épisode doit rester compréhensible sans le son.
- Les 2 premières secondes donnent un fait surprenant, déjà lisible sur la première image.
- En version courte, 5 à 6 plans : accroche, preuve chiffrée, secret, conséquence, question aux abonnés.
- Un univers visuel ET une musique nouveaux à chaque fois. Déjà faits : affiche de diner en aplats (Costco), maquette isométrique pastel (McDonald's), affiche ancienne en deux encres avec route continue (Michelin), jeu d'arcade en pixels (Ferrari). YouTube refuse de rémunérer les vidéos en série sur le même modèle.
- Le texte reste entre y=200 et y=640, et rien d'important sous y=1600 (boutons de TikTok) ni à droite de x=950.
- Dernière scène : une question, « @cashe.co » et la source.

## Les faits
- Chaque chiffre vient d'une source officielle ou reconnue, ouverte et lue le jour même. Note l'année.
- Un chiffre incertain est retiré. Une citation est attribuée. Rien n'est inventé.
- Pas de conseil d'investissement, pas de politique, pas d'attaque contre une personne.
- Ne dessine jamais le logo, la mascotte ou le personnage d'une marque : des objets génériques suffisent. Le nom de la marque en texte est permis.

## Fabriquer
1. Copie lib.js, render.py, synth.py et make.sh dans un dossier de travail.
2. Écris NOM.html, qui définit window.frame(t) et window.ready (voir exemples/).
3. Test : `python3 render.py NOM test 1 5 9 ...` produit NOM_sheet.jpg. Regarde-la et corrige les textes coupés ou superposés.
4. Écris le son avec synth.py (voir exemples/sons.py) et crée NOM.wav.
5. `./make.sh NOM NB_IMAGES short-XX-marque.mp4`
6. Vérifie la durée, le volume (environ -14 LUFS) et une planche d'images du fichier final.

## La voix
- Écris voix/NOM.json : pour chaque scène, début, fin et phrase dite. Compte environ 2,5 mots par seconde.
- Les prises (01.mp3, 02.mp3...) viennent d'un outil de synthèse vocale relié par le propriétaire, ou de sa propre voix. Garde la même voix d'un épisode à l'autre. N'imite jamais la voix d'une personne connue.
- `python3 voix.py voix/NOM.json DOSSIER_VOIX video.mp4 sortie.mp4` cale les prises et baisse la musique dessous.
- Voix de la chaîne : Tristan (ElevenLabs, voice_id hv6gVog5LgtIUX88Nmq8, modèle eleven_v4), une seule prise. Un épisode coûte environ 1 000 crédits.
- Si les fichiers ElevenLabs ne se téléchargent pas ici, tout se fait chez ElevenLabs : creative_create_flow, creative_attach_reference_file avec le lien public de la vidéo, creative_generate_speech avec le texte complet et [long pause] entre les huit scènes, puis creative_execute_sandbox pour couper aux sept plus longs silences, caler chaque phrase sur sa scène et baisser la musique dessous. Un dernier nœud sandbox qui recopie la vidéo donne le lien direct à publier (valable environ une journée).
- Sans outil vocal disponible, l'épisode sort sans voix.

## Programme
`programme.json` liste les épisodes. `pret` : à publier, dans l'ordre. `publie` : déjà en ligne.
Lien public : https://raw.githubusercontent.com/khhuot7-png/Shorts/videos/FICHIER
