# Modèle 3D

`pedalier.blend` (Blender 5.x, unités en mm) : boîtier bois, façade alu percée, footswitches, LEDs, écran OLED, plaque électronique, nappes et panneau arrière.
Collections séparées (Boîtier bois, Façade, Footswitches et LEDs, Écran OLED, Électronique, Panneau arrière) : masquer « Façade » pour voir l'intérieur.

Généré par [`../sources/modele3d.py`](../sources/modele3d.py) à partir des cotes de [`boitier.md`](../boitier.md) :
`python3 modele3d.py <dossier>` (module `bpy`). Modifier les cotes en tête du script puis relancer.

![Assemblé](rendu-assemble.png)
![Intérieur](rendu-interieur.png)
![Arrière](rendu-arriere.png)
