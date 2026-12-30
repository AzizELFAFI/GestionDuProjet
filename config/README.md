# Pipeline GestionDeProjet

Le job Jenkins GestionDeProjet utilise Pipeline script from SCM, Git, https://github.com/AzizELFAFI/GestionDuProjet.git, branche */main et chemin config/ci/Jenkinsfile. À chaque lancement, Jenkins teste le commit récupéré et archive revision.txt, le JAR et le rapport JaCoCo. La clé SonarQube historique conserve les analyses précédentes.

Prérequis sur l’agent Linux x64 : Git, Java 21, Maven, Python 3, curl et xz. Le script angular.sh télécharge Node 24 dans le cache utilisateur, contrôle son empreinte, lance Vitest puis compile Angular. Jenkins doit disposer des extensions Git, Pipeline, JUnit et de la connexion SonarQube nommée sonarqube.

## Commandes depuis la racine de la copie Vagrant

- bash config/initialiser.sh vérifie les sources.
- python3 config/ci/job.py create crée le job uniquement sur une instance neuve. Pour une migration, update sauvegarde l’ancien XML dans prive/ avant de reconfigurer ce job. Ces commandes déclenchent un build.
- python3 config/ci/job.py run lance uniquement la CI. Le bouton Jenkins « Lancer un build » est équivalent.
- source config/k8s/env.sh puis python3 config/ci/livrer.py N vérifie le build N, construit les images locales et valide les manifestes à blanc.
- bash config/relancer.sh enchaîne CI et vérification locale. Ajouter --publish uniquement pour publier les nouvelles images Docker Hub et déployer dans gestion-projet. Les tags combinent le commit et le numéro de build.

L’API locale utilise le fichier privé prive/jenkins (identifiant:jeton). Utiliser bash config/ci/saisir jenkins pour une saisie masquée. Ne pas versionner ce fichier. Les scripts de livraison nécessitent Docker, kubectl et le profil Minikube atelier78 du laboratoire. Les anciennes preuves concernent le build 2.
