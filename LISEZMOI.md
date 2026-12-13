# deliswipe-astuces — mode d'emploi pour Muse

Ce dépôt contient **seulement** les astuces du jour de Daily : `astuces.json` et le dossier `images/`.
Le site deliswipe.com lit `astuces.json` chaque jour et Daily dit l'astuce du jour sur l'accueil, dans une bulle.
La même astuce sert à Facebook et Instagram (publication à midi).

## Chaque semaine
1. Crée une branche, par exemple `semaine-2026-12-21`.
2. Ajoute les astuces de la semaine à la fin de la liste dans `astuces.json`, et leurs images dans `images/`.
3. Ouvre une « pull request » vers `main`. La vérification automatique se lance : elle doit être verte ✅.
4. Jérémy relit et valide (« Merge »). **Rien n'arrive sur le site sans son accord.**

Ne pousse jamais directement sur `main`, ne supprime pas les anciennes astuces (le site s'en sert si une astuce manque).

## Format d'une astuce
```json
{
  "date": "2026-12-14",
  "bonjour": "Bonjour ! C'est Daily, prêt à cuisiner comme un chef aujourd'hui ?",
  "titre": "Ta poêle est-elle assez chaude ?",
  "texte": "Mets quelques gouttes d'eau dans ta poêle en inox chaude : ...",
  "etapes": ["Poêle inox à sec", "Quelques gouttes d'eau", "Elles dansent, c'est prêt"],
  "image": "images/2026-12-14-poele-gouttes-eau.webp",
  "categorie": "pro"
}
```
- `date` : AAAA-MM-JJ, jour belge, une seule astuce par jour.
- `bonjour` (facultatif) : la phrase de Daily avant l'astuce. Court, tutoiement.
- `titre`, `texte` : obligatoires. Texte de 1 à 3 phrases, tutoiement.
- `etapes` : liste de 2 à 5 phrases courtes.
- `image` : un fichier de `images/` (nom = date + sujet, `.webp` ou `.jpg`, moins de 500 Ko). Sur le site, Daily parle sans image ; l'image sert aux réseaux.
- `categorie` : un mot (pro, anti-gaspi, conservation, organisation, courses…).

## Vérification automatique
- À chaque proposition : fichier lisible, champs remplis, dates uniques, images présentes.
- Chaque soir vers 21 h : l'astuce de **demain** doit exister, sinon Jérémy reçoit un mail.
  Le site ne casse jamais : sans astuce, Daily remet la dernière.
