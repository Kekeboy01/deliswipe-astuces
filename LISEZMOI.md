# deliswipe-astuces — mode d'emploi pour Muse

Ce dépôt contient **seulement** les astuces du jour de Daily : `astuces.json` et le dossier `images/`.
Le site deliswipe.com lit `astuces.json` chaque jour et Daily dit l'astuce du jour sur l'accueil, dans une bulle.
La même astuce sert à Facebook et Instagram (publication à midi).

## Chaque semaine
1. Crée une branche, par exemple `semaine-2026-12-21`.
2. Ajoute les astuces de la semaine à la fin de la liste dans `astuces.json`, et leurs images dans `images/`.
3. Ouvre une « pull request » vers `main`. La vérification automatique se lance : elle doit être verte ✅.
4. **Claude relit et met en ligne tout seul**, chaque soir vers 18 h 45 (accord de Jérémy du 23/12/2026). Jérémy n'a plus rien à envoyer ni à valider.
   Claude corrige les petites erreurs (format, sécurité alimentaire). S'il a un vrai doute, il laisse la proposition ouverte et prévient Jérémy.

**Tu ne peux pas envoyer d'images ?** Ouvre quand même la proposition avec les textes, et mets les images en texte (base64) dans `depot/semaine-AAAA-MM-JJ.html`. Claude les transforme en fichiers `images/`.
Dépose la semaine suivante **au plus tard le vendredi**. Il faut toujours au moins 3 jours d'avance.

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
