# Miniproject 2: Fleet Monitor (ROS2)

Ce projet implémente un système de surveillance de flotte de robots utilisant des concepts avancés de ROS2 comme les **Lifecycle Nodes**, **TF2** pour la gestion des transformations spatiales, et la configuration par fichiers **YAML**.

## 🛠 Fonctionnalités clés
- **Lifecycle Management** : Les nœuds de simulation utilisent `LifecycleNode` pour une gestion précise des états (Unconfigured, Inactive, Active).
- **TF2 Broadcasting** : Simulation de la position des robots projetée dans le référentiel `world`.
- **Paramétrage Centralisé** : Utilisation de fichiers YAML pour définir le rayon de surveillance et la fréquence de monitoring.
- **Launch System** : Déploiement automatisé avec gestion d'arguments.

## 🚀 Installation
```bash
# Compilation du package
cd ~/ros2_ws
colcon build --packages-select miniproject_2_fleet_monitor
source install/setup.bash
```

## 🕹 Utilisation

### Lancer la flotte de robots
```bash
ros2 launch miniproject_2_fleet_monitor fleet.launch.py num_robots:=3
```

### Gérer l'état du robot (Lifecycle)
Le nœud démarre en état "unconfigured". Pour l'activer :
```bash
ros2 lifecycle set /robot_simulator_1 configure
ros2 lifecycle set /robot_simulator_1 activate
```

### Visualiser les transformations (TF)
Pour vérifier que les robots bougent bien dans l'espace :
```bash
ros2 run tf2_ros tf2_echo world robot_simulator_1
```

## 📁 Structure des fichiers
- `robot_simulator.py` : Logique du robot avec cycle de vie et broadcast TF2.
- `params.yaml` : Configuration des seuils de sécurité (allowed_radius).
- `fleet.launch.py` : Orchestration du lancement.

---
**Développeur :** Maria Lagab  
**Spécialité :** Robotique et Système Intelligent
