"""
Différents thèmes de dessins pour Color the Calm.
"""

import pygame
import math


class DrawingTheme:
    """Classe de base pour un thème de dessin."""
    
    def __init__(self, screen_width, screen_height):
        """Initialiser un thème."""
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.center_x = screen_width // 2
        self.center_y = screen_height // 2 - 50
        self.zones = []
        self.mini_challenges = []
        self.zone_names = []
        self.zone_instructions = []
        self.theme_name = "Thème"
        self.mascot_messages = {}
        
    def create_zones(self):
        """Créer les zones du dessin (à implémenter)."""
        pass
    
    def draw_outline(self, screen):
        """Dessiner les contours du dessin."""
        for zone in self.zones:
            self._draw_zone_outline(screen, zone)
    
    def _draw_zone_outline(self, screen, zone):
        """Dessiner le contour d'une zone."""
        color = zone['outline_color']
        
        if zone['type'] in ['circle', 'petal', 'center']:
            pygame.draw.circle(screen, color, zone['center'], zone['radius'], 3)
        
        elif zone['type'] == 'rectangle':
            pygame.draw.rect(screen, color, zone['rect'], 3, border_radius=5)
        
        elif zone['type'] == 'polygon':
            pygame.draw.polygon(screen, color, zone['points'], 3)
        
        elif zone['type'] == 'star':
            self._draw_star_outline(screen, zone['center'], zone['size'], color)
    
    def _draw_star_outline(self, screen, center, size, color):
        """Dessiner le contour d'une étoile."""
        points = []
        for i in range(5):
            angle = (i / 5) * math.pi * 2 - math.pi / 2
            outer_x = center[0] + math.cos(angle) * size
            outer_y = center[1] + math.sin(angle) * size
            points.append((int(outer_x), int(outer_y)))
            
            angle = ((i + 0.5) / 5) * math.pi * 2 - math.pi / 2
            inner_x = center[0] + math.cos(angle) * (size * 0.4)
            inner_y = center[1] + math.sin(angle) * (size * 0.4)
            points.append((int(inner_x), int(inner_y)))
        
        pygame.draw.polygon(screen, color, points, 3)


class ForestDrawing(DrawingTheme):
    """Thème : Forêt Magique."""
    
    def __init__(self, screen_width, screen_height):
        super().__init__(screen_width, screen_height)
        self.theme_name = "🌳 Forêt Magique"
        self.zone_names = ["🌤️ Ciel", "🌳 Arbres", "🌸 Fleurs"]
        self.zone_instructions = [
            "Colorie le ciel avec des couleurs douces",
            "Colorie les arbres pour réveiller la forêt",
            "Colorie les fleurs pour attirer les papillons"
        ]
        self.mascot_messages = {
            'intro': "🌳 Aide-moi à redonner vie à cette forêt !",
            'zone_0': "✨ Le ciel s'éclaircit !",
            'zone_1': "🌲 Les arbres revivent !",
            'zone_2': "🦋 Les papillons reviennent !"
        }
        self.create_zones()
    
    def create_zones(self):
        """Créer les zones de la forêt."""
        # Zone 0: Ciel (nuages)
        for i in range(3):
            x = 200 + i * 300
            y = 150
            for j in range(3):
                self.zones.append({
                    'type': 'circle',
                    'center': (x + j * 40 - 40, y + (1 if j == 1 else 0) * 10),
                    'radius': 35,
                    'outline_color': (180, 180, 180),
                    'filled': False,
                    'zone_index': 0
                })
        
        # Zone 1: Arbres
        tree_positions = [(250, 350), (450, 320), (650, 340)]
        for tx, ty in tree_positions:
            # Tronc
            self.zones.append({
                'type': 'rectangle',
                'rect': pygame.Rect(tx - 20, ty, 40, 120),
                'outline_color': (120, 80, 50),
                'filled': False,
                'zone_index': 1
            })
            # Feuillage
            for i in range(3):
                self.zones.append({
                    'type': 'circle',
                    'center': (tx + (i-1)*30, ty - 20 - i*15),
                    'radius': 40,
                    'outline_color': (80, 120, 80),
                    'filled': False,
                    'zone_index': 1
                })
        
        # Zone 2: Fleurs au sol
        for i in range(8):
            x = 150 + i * 100
            y = 480
            # Centre de la fleur
            self.zones.append({
                'type': 'circle',
                'center': (x, y),
                'radius': 15,
                'outline_color': (200, 150, 100),
                'filled': False,
                'zone_index': 2
            })
            # Pétales
            for j in range(5):
                angle = (j / 5) * math.pi * 2
                px = x + math.cos(angle) * 25
                py = y + math.sin(angle) * 25
                self.zones.append({
                    'type': 'circle',
                    'center': (int(px), int(py)),
                    'radius': 12,
                    'outline_color': (200, 150, 150),
                    'filled': False,
                    'zone_index': 2
                })


class SkyDrawing(DrawingTheme):
    """Thème : Ciel Étoilé."""
    
    def __init__(self, screen_width, screen_height):
        super().__init__(screen_width, screen_height)
        self.theme_name = "✨ Ciel Étoilé"
        self.zone_names = ["🌙 Lune", "⭐ Étoiles", "☁️ Nuages"]
        self.zone_instructions = [
            "Colorie la lune pour éclairer la nuit",
            "Colorie les étoiles pour les faire briller",
            "Colorie les nuages avec des couleurs magiques"
        ]
        self.mascot_messages = {
            'intro': "✨ Illumine ce ciel magique !",
            'zone_0': "🌙 La lune brille !",
            'zone_1': "⭐ Les étoiles scintillent !",
            'zone_2': "☁️ Les nuages s'animent !"
        }
        self.create_zones()
    
    def create_zones(self):
        """Créer les zones du ciel étoilé."""
        # Zone 0: Lune
        moon_x, moon_y = 200, 180
        self.zones.append({
            'type': 'circle',
            'center': (moon_x, moon_y),
            'radius': 60,
            'outline_color': (200, 200, 150),
            'filled': False,
            'zone_index': 0
        })
        # Cratères
        for i in range(4):
            angle = (i / 4) * math.pi * 2
            cx = moon_x + math.cos(angle) * 30
            cy = moon_y + math.sin(angle) * 30
            self.zones.append({
                'type': 'circle',
                'center': (int(cx), int(cy)),
                'radius': 12,
                'outline_color': (180, 180, 130),
                'filled': False,
                'zone_index': 0
            })
        
        # Zone 1: Étoiles
        star_positions = [
            (400, 150), (550, 120), (700, 160),
            (350, 280), (500, 250), (650, 290),
            (420, 380), (580, 350)
        ]
        for sx, sy in star_positions:
            self.zones.append({
                'type': 'star',
                'center': (sx, sy),
                'size': 25,
                'outline_color': (255, 220, 100),
                'filled': False,
                'zone_index': 1
            })
        
        # Zone 2: Nuages
        cloud_positions = [(600, 180), (450, 420)]
        for cx, cy in cloud_positions:
            for i in range(4):
                self.zones.append({
                    'type': 'circle',
                    'center': (cx + i * 35 - 50, cy + (10 if i % 2 else 0)),
                    'radius': 30,
                    'outline_color': (200, 200, 220),
                    'filled': False,
                    'zone_index': 2
                })


class GardenDrawing(DrawingTheme):
    """Thème : Jardin Enchanté."""
    
    def __init__(self, screen_width, screen_height):
        super().__init__(screen_width, screen_height)
        self.theme_name = "🌺 Jardin Enchanté"
        self.zone_names = ["🌸 Fleurs", "🦋 Papillons", "🍄 Champignons"]
        self.zone_instructions = [
            "Colorie les fleurs géantes",
            "Colorie les papillons pour les voir voler",
            "Colorie les champignons magiques"
        ]
        self.mascot_messages = {
            'intro': "🌺 Éveille ce jardin enchanté !",
            'zone_0': "🌸 Les fleurs s'épanouissent !",
            'zone_1': "🦋 Les papillons dansent !",
            'zone_2': "🍄 La magie opère !"
        }
        self.create_zones()
    
    def create_zones(self):
        """Créer les zones du jardin."""
        # Zone 0: Grandes fleurs
        flower_positions = [(250, 280), (550, 250)]
        for fx, fy in flower_positions:
            # Centre
            self.zones.append({
                'type': 'circle',
                'center': (fx, fy),
                'radius': 35,
                'outline_color': (200, 150, 50),
                'filled': False,
                'zone_index': 0
            })
            # Pétales
            for i in range(8):
                angle = (i / 8) * math.pi * 2
                px = fx + math.cos(angle) * 70
                py = fy + math.sin(angle) * 70
                self.zones.append({
                    'type': 'circle',
                    'center': (int(px), int(py)),
                    'radius': 40,
                    'outline_color': (220, 100, 150),
                    'filled': False,
                    'zone_index': 0
                })
        
        # Zone 1: Papillons
        butterfly_positions = [(400, 150), (650, 380)]
        for bx, by in butterfly_positions:
            # Corps
            self.zones.append({
                'type': 'circle',
                'center': (bx, by),
                'radius': 12,
                'outline_color': (100, 80, 120),
                'filled': False,
                'zone_index': 1
            })
            # Ailes
            for side in [-1, 1]:
                self.zones.append({
                    'type': 'circle',
                    'center': (bx + side * 35, by - 15),
                    'radius': 30,
                    'outline_color': (180, 150, 200),
                    'filled': False,
                    'zone_index': 1
                })
                self.zones.append({
                    'type': 'circle',
                    'center': (bx + side * 35, by + 15),
                    'radius': 25,
                    'outline_color': (180, 150, 200),
                    'filled': False,
                    'zone_index': 1
                })
        
        # Zone 2: Champignons magiques
        mushroom_positions = [(200, 450), (400, 470), (600, 460)]
        for mx, my in mushroom_positions:
            # Chapeau
            self.zones.append({
                'type': 'circle',
                'center': (mx, my - 20),
                'radius': 40,
                'outline_color': (200, 80, 80),
                'filled': False,
                'zone_index': 2
            })
            # Pied
            self.zones.append({
                'type': 'rectangle',
                'rect': pygame.Rect(mx - 15, my, 30, 50),
                'outline_color': (220, 220, 200),
                'filled': False,
                'zone_index': 2
            })
            # Points sur le chapeau
            for i in range(3):
                self.zones.append({
                    'type': 'circle',
                    'center': (mx + (i-1)*20, my - 20),
                    'radius': 8,
                    'outline_color': (255, 255, 255),
                    'filled': False,
                    'zone_index': 2
                })


class AnimalDrawing(DrawingTheme):
    """Thème : Animaux Fantastiques."""
    
    def __init__(self, screen_width, screen_height):
        super().__init__(screen_width, screen_height)
        self.theme_name = "🦄 Animaux Fantastiques"
        self.zone_names = ["🦄 Licorne", "🦋 Créatures", "🌟 Magie"]
        self.zone_instructions = [
            "Colorie la licorne pour la réveiller",
            "Colorie les créatures magiques",
            "Colorie les étoiles magiques"
        ]
        self.mascot_messages = {
            'intro': "🦄 Réveille ces créatures magiques !",
            'zone_0': "✨ La licorne s'éveille !",
            'zone_1': "🦋 Les créatures apparaissent !",
            'zone_2': "🌟 La magie rayonne !"
        }
        self.create_zones()
    
    def create_zones(self):
        """Créer les zones des animaux."""
        # Zone 0: Licorne (simplifié)
        unicorn_x, unicorn_y = 400, 300
        
        # Corps
        self.zones.append({
            'type': 'circle',
            'center': (unicorn_x, unicorn_y),
            'radius': 60,
            'outline_color': (200, 200, 220),
            'filled': False,
            'zone_index': 0
        })
        
        # Tête
        self.zones.append({
            'type': 'circle',
            'center': (unicorn_x + 70, unicorn_y - 30),
            'radius': 40,
            'outline_color': (200, 200, 220),
            'filled': False,
            'zone_index': 0
        })
        
        # Corne
        horn_points = [
            (unicorn_x + 70, unicorn_y - 70),
            (unicorn_x + 60, unicorn_y - 100),
            (unicorn_x + 80, unicorn_y - 70)
        ]
        self.zones.append({
            'type': 'polygon',
            'points': horn_points,
            'outline_color': (255, 220, 100),
            'filled': False,
            'zone_index': 0
        })
        
        # Pattes
        for i in range(4):
            leg_x = unicorn_x - 30 + i * 20
            self.zones.append({
                'type': 'rectangle',
                'rect': pygame.Rect(leg_x, unicorn_y + 50, 15, 60),
                'outline_color': (200, 200, 220),
                'filled': False,
                'zone_index': 0
            })
        
        # Zone 1: Oiseaux magiques
        bird_positions = [(200, 150), (600, 180)]
        for bx, by in bird_positions:
            # Corps
            self.zones.append({
                'type': 'circle',
                'center': (bx, by),
                'radius': 25,
                'outline_color': (150, 200, 250),
                'filled': False,
                'zone_index': 1
            })
            # Ailes
            for side in [-1, 1]:
                wing_points = [
                    (bx, by),
                    (bx + side * 40, by - 20),
                    (bx + side * 35, by + 10)
                ]
                self.zones.append({
                    'type': 'polygon',
                    'points': wing_points,
                    'outline_color': (150, 200, 250),
                    'filled': False,
                    'zone_index': 1
                })
        
        # Zone 2: Étoiles magiques autour
        for i in range(8):
            angle = (i / 8) * math.pi * 2
            sx = unicorn_x + math.cos(angle) * 150
            sy = unicorn_y + math.sin(angle) * 120
            self.zones.append({
                'type': 'star',
                'center': (int(sx), int(sy)),
                'size': 20,
                'outline_color': (255, 200, 150),
                'filled': False,
                'zone_index': 2
            })
