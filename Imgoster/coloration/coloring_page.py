"""
Page de coloriage avec zones définies et détection de précision.
"""

import pygame
import math


class ColoringPage:
    """
    Une page de coloriage avec des zones à remplir.
    """
    
    def __init__(self, screen_width, screen_height):
        """Initialiser la page de coloriage."""
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Position centrale pour le dessin
        self.center_x = screen_width // 2
        self.center_y = screen_height // 2 - 50
        
        # Créer les zones de coloriage (fleur simple)
        self.zones = self._create_flower_zones()
        
        # Surface pour le coloriage
        self.coloring_surface = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        self.coloring_surface.fill((0, 0, 0, 0))
        
    def _create_flower_zones(self):
        """Créer les zones de la fleur à colorier."""
        zones = []
        
        # Zone 0: Ciel (8 pétales - représentent les nuages/ciel)
        for i in range(8):
            angle = (i / 8) * math.pi * 2
            petal_x = self.center_x + math.cos(angle) * 100
            petal_y = self.center_y + math.sin(angle) * 100
            
            zones.append({
                'type': 'petal',
                'center': (petal_x, petal_y),
                'radius': 50,
                'outline_color': (100, 100, 100),
                'filled': False,
                'zone_index': 0  # Ciel
            })
        
        # Zone 1: Arbres (centre de la fleur et tige - représentent la végétation)
        zones.append({
            'type': 'center',
            'center': (self.center_x, self.center_y),
            'radius': 40,
            'outline_color': (100, 100, 100),
            'filled': False,
            'zone_index': 1  # Arbres
        })
        
        zones.append({
            'type': 'stem',
            'points': [
                (self.center_x, self.center_y + 40),
                (self.center_x, self.center_y + 200),
            ],
            'width': 15,
            'outline_color': (100, 100, 100),
            'filled': False,
            'zone_index': 1  # Arbres
        })
        
        # Zone 2: Animaux (deux feuilles - représentent la vie animale)
        for i, side in enumerate([-1, 1]):
            leaf_y = self.center_y + 120
            zones.append({
                'type': 'leaf',
                'points': [
                    (self.center_x, leaf_y),
                    (self.center_x + side * 40, leaf_y + 20),
                    (self.center_x + side * 30, leaf_y + 50),
                ],
                'outline_color': (100, 100, 100),
                'filled': False,
                'zone_index': 2  # Animaux
            })
        
        return zones
    
    def color_at(self, position, color, current_zone=0):
        """
        Colorier à la position donnée.
        
        Args:
            position: (x, y) position du coloriage
            color: couleur à appliquer
            current_zone: indice de la zone actuellement débloauée (0=ciel, 1=arbres, 2=animaux)
        
        Returns:
            dict: {'success': bool, 'in_bounds': bool, 'correct_zone': bool}
        """
        x, y = position
        
        # Vérifier si on est dans une zone
        in_zone = False
        correct_zone = False
        for zone in self.zones:
            if self._is_in_zone(zone, position):
                in_zone = True
                zone['filled'] = True
                
                # Vérifier si c'est la bonne zone
                if zone['zone_index'] == current_zone:
                    correct_zone = True
                break
        
        # Dessiner un petit cercle de couleur
        if y < self.screen_height - 150:  # Ne pas colorier sur la palette
            pygame.draw.circle(self.coloring_surface, color, position, 8)
            return {'success': True, 'in_bounds': in_zone, 'correct_zone': correct_zone}
        
        return {'success': False, 'in_bounds': False, 'correct_zone': False}
    
    def get_zone_colored_percentage(self, zone_index):
        """
        Obtenir le pourcentage de coloration d'une zone.
        
        Args:
            zone_index: indice de la zone (0=ciel, 1=arbres, 2=animaux)
        
        Returns:
            float: pourcentage de coloration (0.0 à 1.0)
        """
        zone_zones = [z for z in self.zones if z['zone_index'] == zone_index]
        if not zone_zones:
            return 0.0
        
        filled_count = sum(1 for z in zone_zones if z.get('filled', False))
        return filled_count / len(zone_zones)
    
    def _is_in_zone(self, zone, position):
        """Vérifier si la position est dans la zone."""
        x, y = position
        
        if zone['type'] in ['petal', 'center']:
            # Zone circulaire
            cx, cy = zone['center']
            dx = x - cx
            dy = y - cy
            distance = math.sqrt(dx*dx + dy*dy)
            return distance <= zone['radius']
        
        elif zone['type'] == 'stem':
            # Zone rectangulaire verticale
            points = zone['points']
            x1, y1 = points[0]
            x2, y2 = points[1]
            width = zone['width']
            
            return (x1 - width/2 <= x <= x1 + width/2 and
                    min(y1, y2) <= y <= max(y1, y2))
        
        elif zone['type'] == 'leaf':
            # Zone triangulaire approximative
            points = zone['points']
            # Utiliser un cercle approximatif autour du centre des points
            center_x = sum(p[0] for p in points) / len(points)
            center_y = sum(p[1] for p in points) / len(points)
            dx = x - center_x
            dy = y - center_y
            distance = math.sqrt(dx*dx + dy*dy)
            return distance <= 35
        
        return False
    
    def draw(self, screen):
        """Dessiner la page de coloriage."""
        # Dessiner un fond blanc pour la zone de dessin
        padding = 20
        drawing_area = pygame.Rect(
            padding, 60,
            self.screen_width - padding * 2,
            self.screen_height - 180
        )
        pygame.draw.rect(screen, (255, 255, 255), drawing_area, border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200), drawing_area, 3, border_radius=15)
        
        # Dessiner le coloriage fait par l'enfant
        screen.blit(self.coloring_surface, (0, 0))
        
        # Dessiner les contours des zones
        for zone in self.zones:
            self._draw_zone_outline(screen, zone)
    
    def _draw_zone_outline(self, screen, zone):
        """Dessiner le contour d'une zone."""
        color = zone['outline_color']
        
        if zone['type'] in ['petal', 'center']:
            # Cercle
            pygame.draw.circle(screen, color, zone['center'], zone['radius'], 3)
        
        elif zone['type'] == 'stem':
            # Rectangle vertical
            points = zone['points']
            width = zone['width']
            x, y1 = points[0]
            _, y2 = points[1]
            
            rect = pygame.Rect(x - width/2, y1, width, y2 - y1)
            pygame.draw.rect(screen, color, rect, 3, border_radius=5)
        
        elif zone['type'] == 'leaf':
            # Polygone (feuille)
            pygame.draw.polygon(screen, color, zone['points'], 3)
    
    def reset(self):
        """Réinitialiser la page de coloriage."""
        self.coloring_surface.fill((0, 0, 0, 0))
        for zone in self.zones:
            zone['filled'] = False


class ColorPalette:
    """
    Palette de couleurs pour le coloriage.
    """
    
    def __init__(self, x, y):
        """Initialiser la palette."""
        self.x = x
        self.y = y
        self.width = 924
        self.height = 100
        
        # Couleurs disponibles
        self.colors = [
            (255, 100, 150),  # Rose
            (255, 150, 100),  # Orange
            (255, 220, 100),  # Jaune
            (150, 255, 150),  # Vert clair
            (100, 200, 100),  # Vert
            (100, 200, 255),  # Bleu clair
            (100, 150, 255),  # Bleu
            (200, 100, 255),  # Violet
            (255, 100, 255),  # Magenta
            (150, 100, 80),   # Marron
            (100, 100, 100),  # Gris
            (255, 255, 255),  # Blanc
        ]
        
        self.color_size = 60
        self.spacing = 15
    
    def draw(self, screen, selected_color):
        """Dessiner la palette."""
        # Fond de la palette
        palette_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, (255, 255, 255), palette_rect, border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200), palette_rect, 3, border_radius=15)
        
        # Dessiner chaque couleur
        for i, color in enumerate(self.colors):
            color_x = self.x + self.spacing + i * (self.color_size + self.spacing)
            color_y = self.y + self.height // 2 - self.color_size // 2
            
            # Cercle de couleur
            center = (color_x + self.color_size // 2, color_y + self.color_size // 2)
            pygame.draw.circle(screen, color, center, self.color_size // 2)
            
            # Contour
            border_color = (255, 215, 0) if color == selected_color else (150, 150, 150)
            border_width = 4 if color == selected_color else 2
            pygame.draw.circle(screen, border_color, center, self.color_size // 2, border_width)
            
            # Effet de brillance
            if color == selected_color:
                sparkle_radius = self.color_size // 2 + 8
                for j in range(4):
                    angle = (j / 4) * math.pi * 2 + pygame.time.get_ticks() / 500
                    sparkle_x = center[0] + math.cos(angle) * sparkle_radius
                    sparkle_y = center[1] + math.sin(angle) * sparkle_radius
                    pygame.draw.circle(screen, (255, 255, 200), (int(sparkle_x), int(sparkle_y)), 3)
    
    def get_color_at(self, position):
        """Obtenir la couleur à la position de la souris."""
        mouse_x, mouse_y = position
        
        for i, color in enumerate(self.colors):
            color_x = self.x + self.spacing + i * (self.color_size + self.spacing)
            color_y = self.y + self.height // 2 - self.color_size // 2
            
            center = (color_x + self.color_size // 2, color_y + self.color_size // 2)
            dx = mouse_x - center[0]
            dy = mouse_y - center[1]
            distance = math.sqrt(dx*dx + dy*dy)
            
            if distance <= self.color_size // 2:
                return color
        
        return None
    
    def is_over_palette(self, position):
        """Vérifier si la souris est sur la palette."""
        x, y = position
        return (self.x <= x <= self.x + self.width and
                self.y <= y <= self.y + self.height)
