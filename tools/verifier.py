"""Vérifie astuces.json (lancé par GitHub à chaque proposition et chaque nuit).
Erreur (croix rouge + mail) : fichier illisible, champ manquant, date en double, image absente,
pas d'astuce pour demain (heure belge) quand --demain est donné.
Avertissement seulement : jours manquants dans les 7 prochains jours."""
import json, re, sys, os, datetime
from zoneinfo import ZoneInfo

def main():
    racine = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    err, avert = [], []
    try:
        data = json.load(open(os.path.join(racine, 'astuces.json'), encoding='utf-8'))
    except Exception as e:
        print(f'ERREUR astuces.json illisible : {e}'); return 1
    liste = data.get('astuces') if isinstance(data, dict) else data
    if not isinstance(liste, list):
        print('ERREUR il faut une liste "astuces"'); return 1
    vues = set()
    for i, a in enumerate(liste):
        nom = f"astuce n°{i+1} ({a.get('date','sans date') if isinstance(a, dict) else '?'})"
        if not isinstance(a, dict):
            err.append(f'{nom} : ce n’est pas un objet'); continue
        d = str(a.get('date', ''))
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d):
            err.append(f'{nom} : date au format AAAA-MM-JJ attendue')
        else:
            try: datetime.date.fromisoformat(d)
            except ValueError: err.append(f'{nom} : date impossible')
            if d in vues: err.append(f'{nom} : deux astuces le même jour')
            vues.add(d)
        for champ in ('titre', 'texte'):
            if not str(a.get(champ, '')).strip(): err.append(f'{nom} : « {champ} » vide')
        et = a.get('etapes', [])
        if not isinstance(et, list) or not all(isinstance(x, str) and x.strip() for x in et):
            err.append(f'{nom} : « etapes » doit être une liste de phrases')
        img = str(a.get('image', '')).strip()
        if img and not img.startswith('https://'):
            if not re.fullmatch(r'images/[\w\-.]+\.(jpe?g|png|webp|gif)', img, re.I):
                err.append(f'{nom} : image « {img} » : mettre images/nom.webp')
            elif not os.path.isfile(os.path.join(racine, img)):
                err.append(f'{nom} : image « {img} » introuvable dans le dossier images/')
    auj = datetime.datetime.now(ZoneInfo('Europe/Brussels')).date()
    demain = (auj + datetime.timedelta(days=1)).isoformat()
    manquants = [(auj + datetime.timedelta(days=k)).isoformat() for k in range(1, 8) if (auj + datetime.timedelta(days=k)).isoformat() not in vues]
    if '--demain' in sys.argv and demain in manquants:
        err.append(f'pas d’astuce pour demain ({demain}) : Daily remettra la dernière')
    if manquants:
        avert.append('jours sans astuce dans les 7 prochains jours : ' + ', '.join(manquants))
    for a in avert: print('AVERTISSEMENT', a)
    for e in err: print('ERREUR', e)
    print(f'{len(liste)} astuce(s), {len(err)} erreur(s), {len(avert)} avertissement(s)')
    return 1 if err else 0

if __name__ == '__main__':
    sys.exit(main())
