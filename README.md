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

## Intégration continue

Le [Jenkinsfile](config/ci/Jenkinsfile) est chargé depuis la branche main de ce dépôt à chaque lancement du job GestionDeProjet. Jenkins teste directement source/backend et source/frontend puis attend le contrôle qualité SonarQube. Les [instructions de livraison](config/README.md) permettent de vérifier les images localement avant publication. Les preuves historiques correspondent au build nº 2.
