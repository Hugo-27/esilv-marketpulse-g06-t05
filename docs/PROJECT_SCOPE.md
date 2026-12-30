Cahier des charges MarketPulse
Équipe G06 - T05
| Membre | Rôle |
|---|---|
| Hugo Pinheiro | Git, Linux et CI |
| Sarah Percio | Données |
| Benjamin Pecoraro | Calculs |
| Martin Pasquier | Dashboard |

Question financière
Microsoft et NVIDIA ont-elles fait mieux que le NASDAQ sur un an, et avec quel risque ?

Périmètre

    Indice : NASDAQ Composite (^IXIC)
    Instruments : Microsoft (MSFT) et NVIDIA (NVDA)
    Extension : marché français, avec le CAC 40
    Exclusion : Apple (AAPL)
    Période : un an, avec des vues 1M, 3M et 6M
    Fréquence : quotidienne, cours de clôture
    Source : Yahoo Finance, avec des données enregistrées en secours
    Dates manquantes : seuls les jours communs aux trois séries sont gardés
    Validation du professeur : [À COMPLÉTER : date et réponse]


Indicateurs

    Obligatoires : rendements, performance cumulée, base 100, écart avec l'indice
    Complémentaires : volatilité, Sharpe, drawdown, bêta, corrélation, RSI, VaR et ES


Architecture
| Dossier du cadrage | Dans ce dépôt |
|---|---|
| src/data | src/marketpulse/providers, data et loader.py |
| src/analytics | src/marketpulse/analytics.py et comparison.py |
| src/app | src/marketpulse/dashboard |

Tout est regroupé dans un seul paquet Python installable.

Backlog
Issues 1 à 13 du dépôt.

Lancement
make setup, puis make run. Rapport terminal : make report.

Risques
| Risque | Réponse |
|---|---|
| Yahoo Finance ne répond pas | Données enregistrées, signalées à l'écran |
| Jours fériés différents | Alignement sur les jours communs |
| Conflits Git | Petites branches et main mis à jour souvent |