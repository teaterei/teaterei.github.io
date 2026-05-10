# Polymarket Bot (progressif)

Bot modulaire en 4 phases : observation, analyse, paper trading, trading réel limité.

## Avertissement
Ce bot est un outil expérimental d’analyse et d’automatisation.
Il ne garantit aucun profit.
Le trading sur marchés prédictifs comporte un risque de perte.
Le mode réel doit être utilisé uniquement avec un petit capital et une gestion stricte du risque.
Aucune décision financière ne doit être prise uniquement sur la base des signaux du bot.

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Commandes
```bash
python main.py --mode observe
python main.py --mode analyze
python main.py --mode paper
python main.py --mode live
```

## Phases
1. **Observe**: collecte les marchés actifs, calcule spread/probabilité, enregistre en base.
2. **Analyze**: ajoute RSS + Reddit + sentiment + estimation de probabilité.
3. **Paper**: simule des positions virtuelles avec contrôles de risque.
4. **Live**: bloqué par défaut (`REAL_TRADING=false`, `DRY_RUN=true`).

## Configuration
Utiliser `.env` pour toutes les clés API et limites de risque.

## Structure
Voir l’arborescence demandée (`data/`, `polymarket/`, `analysis/`, `trading/`, `backtesting/`, `tests/`).

## Limites actuelles
- Modèle de sentiment simple par lexique.
- Exécution réelle: placeholder sécurisé, sans envoi d’ordre effectif tant que les protections ne sont pas validées.
