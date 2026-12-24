# Règles du projet

Chaque spec, plan, liste de tâches et implémentation respecte ces règles. Une
exigence qui les viole est retirée de la spec, pas contournée.

## Principes

### I. Un résultat réel
Chaque spec dit quel résultat concret elle améliore et comment on le mesure.

### II. Rien d'inventé (NON NÉGOCIABLE)
Aucun fait, chiffre, diplôme ou date qui ne vienne d'une source vérifiée.

### III. Aucun contournement (NON NÉGOCIABLE)
Jamais de contournement de CAPTCHA, de double authentification, d'anti-bot ou
des conditions d'une plateforme. Un site qui bloque devient une tâche humaine.

### IV. Rien de payant, aucun secret exposé
Aucun service payant ajouté sans accord. Aucun secret affiché ou versionné.

### V. Production protégée
`main` = production. Une branche par sujet ; la fusion attend l'accord du
propriétaire. Aucun envoi réel pendant un test.

### VI. Prouvé par les tests
Aucun nouvel échec par rapport à `main`. Un bug corrigé reçoit un test qui
échouait avant. Ne jamais désactiver un test pour obtenir du vert.

### VII. Simple
Le plus petit changement qui règle le problème réel.

## Gouvernance

Ces règles priment sur les specs et les plans. Les modifier demande l'accord du
propriétaire et une nouvelle version ci-dessous.

**Version** : 1.0.0
