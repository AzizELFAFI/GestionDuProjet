# GestionDeProjet — 840c2ff

Le rapport 01-Rapport-GestionDeProjet.pdf explique chaque étape. Les commandes partent du dossier contenant config et preuves.

## Instance installée

Dans Vagrant, ouvrir ~/GestionDeProjet. Charger la configuration par source config/k8s/env.sh, puis lancer kubectl get pods,svc,pvc -n gestion-projet. Pour rétablir le tunnel, voir acces-windows.ps1. Vérifier l’IP du profil atelier78 avant utilisation.

## Réinstallation sur une VM équivalente

Préparer Docker, Maven, Git, Java 21, Python 3, OpenSSL, kubectl, Minikube et les services Jenkins et SonarQube. Le serveur Jenkins doit disposer de Pipeline, JUnit et de la connexion SonarQube nommée sonarqube. Préparer le profil atelier78 avec le pilote Docker et le runtime containerd. Les exemples supposent le chemin ~/k8s/atelier7/env.sh. Sur une VM neuve, installer la copie config/k8s/env.sh à ce chemin sans remplacer un fichier existant.

1. bash config/initialiser.sh dans un dossier neuf. Utiliser un compte Docker Hub autorisé. Adapter le propriétaire des images pour une autre installation.
2. bash config/ci/saisir jenkins écrit un jeton dans prive/ en mode restreint.
3. python3 config/ci/job.py create crée le job et lance son premier build. La commande log affiche sa progression.
4. python3 config/ci/livrer.py N récupère le JAR du build N uniquement après SUCCESS, construit les images, contrôle les tags, les publie puis déploie.
5. bash config/monitoring/suivre.sh démarre la collecte. La commande bash config/relancer.sh pilote un nouveau cycle pour un job existant.
6. python3 config/ci/preuves.py N extrait les étapes significatives du build.

Le script de création du job insère les fichiers locaux dans le Jenkinsfile avant envoi à Jenkins. Un collage du modèle seul dans Jenkins ne suffit pas. Après un changement de révision, adapter les références Git et les versions dans les manifestes, puis mettre à jour uniquement le job du projet. Le script refuse une collision de tag.
