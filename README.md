# GestionDuProjet

Application de gestion des entreprises, des équipes et des projets. Le frontend Angular 22 communique avec une API Spring Boot 4 et une base MySQL 8.

Ce projet reprend le [dépôt pédagogique d’Alaa-Rami](https://github.com/Alaa-Rami/DevOps-AppGestionDesProjets/tree/840c2ff0f914d17c301efc63e7b8add9f65cc3c8) à la révision `840c2ff`. Les adaptations et les configurations de livraison sont conservées ici, dans un dépôt indépendant.

## Contenu

| Dossier | Rôle |
| --- | --- |
| [source/backend](source/backend) | API Java, POM Maven, tests Spring Boot et H2, rapport JaCoCo |
| [source/frontend](source/frontend) | Interface Angular, tests Vitest, Dockerfile multi-stage et proxy Nginx |
| [config/ci](config/ci) | Pipeline Jenkins, intégration SonarQube et livraison des images Docker |
| [config/k8s](config/k8s) | Déploiements, services et stockage persistant dans le namespace gestion-projet |
| [config/monitoring](config/monitoring) | Sondes HTTP, Prometheus et tableau de bord Grafana |
| [preuves](preuves) | Résultats de la démonstration dans Vagrant |

## Tester depuis la racine du dépôt

Avec Java 21, Maven, Node 24 et npm installés, exécuter sous Linux ou dans Vagrant les commandes suivantes.

```bash
mvn -f source/backend/pom.xml verify
cd source/frontend
npm ci
npx ng test --watch=false
npm run build -- --configuration production
```

Les tests Java utilisent H2. Pour exécuter le backend avec MySQL, fournir les variables SPRING_DATASOURCE_URL, SPRING_DATASOURCE_USERNAME et SPRING_DATASOURCE_PASSWORD. Kubernetes fournit ces paramètres au démarrage.

## Déploiement de référence

Le [guide du laboratoire](config/README.md) et le [Jenkinsfile](config/ci/Jenkinsfile) documentent le build nº 2. Le pipeline de référence récupère en lecture seule le commit pédagogique puis applique les adaptations de config/ci. Il ne suit pas automatiquement les futurs commits de ce dépôt. Le script initialiser.sh sert à reconstruire le laboratoire dans un dossier neuf, pas à initialiser ce clone qui contient déjà source/.

Le service Jenkins gère Maven et SonarQube. Le script de livraison dans Vagrant récupère le JAR après validation du build, construit les images et déploie sur Minikube. Les chemins, les ports, le profil atelier78 et les identifiants de dépôts Docker correspondent au laboratoire. Adapter ces paramètres avant tout déploiement ailleurs.

Le dépôt ne contient ni jetons, ni base de données, ni caches ou binaires de compilation. Les images publiées sont disponibles sur Docker Hub pour le [frontend](https://hub.docker.com/r/aziz36/gestionprojet-frontend) et le [backend](https://hub.docker.com/r/aziz36/gestionprojet-backend).
