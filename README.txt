TP : OBSERVABILITE AVEC DOCKER, PROMETHEUS, GRAFANA ET LOKI

1. Prerequis
- Docker Desktop demarre
- PowerShell

2. Demarrer les conteneurs
Dans PowerShell, ouvrir ce dossier puis executer :
  docker compose up -d
  docker compose ps

3. Tester l'application Python
  curl.exe http://localhost:8085/
  curl.exe http://localhost:8085/health

4. Ouvrir Grafana
  URL : http://localhost:3000
  Identifiant : admin
  Mot de passe : admin123!

Ouvrir : Dashboards > Docker TP > Docker - Observabilite
Choisir Last 15 minutes et activer le rafraichissement 5s.

5. Generer du trafic
Dans PowerShell, executer :
  .\traffic.ps1
Le script fait 30 repetitions. Chaque repetition envoie 2 requetes curl :
- / : page d'accueil Python
- /health : verification de sante
Cela produit 60 requetes HTTP et des logs visibles dans Grafana > Logs Docker en direct
et dans Logs de l'application Python.

6. Comprendre les donnees
- Prometheus + cAdvisor : metriques des conteneurs Docker (CPU, memoire, reseau, disque, processus).
- Loki + Alloy : collecte et affichage des logs des conteneurs, y compris les logs Python.
- L'application Python est volontairement tres simple : elle n'expose pas de metriques HTTP personnalisees.

7. Voir les logs depuis PowerShell
  docker logs -f demo-app

8. Arreter
  docker compose down

Note : Grafana est configure avec les sources Prometheus et Loki et le dashboard provisionne automatiquement.
