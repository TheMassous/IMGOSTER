"""
Color the Calm - Monde Magique
Un jeu de coloriage relaxant qui transforme des mondes magiques.
"""

import pygame
import math
import random
from drawing_themes import ForestDrawing, SkyDrawing, GardenDrawing, AnimalDrawing
from feedback_system import FeedbackSystem


def get_emoji_font(size):
    """Obtenir une police qui supporte les emojis."""
    try:
        # Essayer Segoe UI Emoji sur Windows
        return pygame.font.SysFont('segoeuiemoji', size)
    except:
        try:
            # Fallback sur Arial qui a un support partiel
            return pygame.font.SysFont('arial', size)
        except:
            # Dernière option : police par défaut
            return pygame.font.Font(None, size)


class ColorTheCalmGame:
    """Jeu principal de coloriage avec sélection de thèmes."""
    
    def __init__(self):
        """Initialiser le jeu."""
        pygame.init()
        
        # Configuration de l'écran
        self.screen_width = 1024
        self.screen_height = 768
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("🌈 Color the Calm - Monde Magique")
        
        # Horloge
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # États du jeu
        self.game_state = 'selection'  # 'selection', 'coloring', 'celebration'
        self.running = True
        
        # Thème sélectionné
        self.selected_theme = None
        self.current_drawing = None
        
        # Palette de couleurs
        self.colors = [
            (255, 180, 200), (255, 200, 150), (255, 240, 150),
            (200, 255, 200), (150, 200, 150), (180, 220, 255),
            (180, 180, 255), (220, 180, 255), (255, 180, 255),
            (200, 150, 120), (150, 150, 150), (255, 255, 255)
        ]
        self.current_color = self.colors[0]
        
        # État de coloriage
        self.is_coloring = False
        self.last_mouse_pos = None
        self.mouse_speed = 0
        self.coloring_surface = None
        
        # Système de feedback
        self.feedback_system = FeedbackSystem()
        
        # Mascotte
        self.mascot = Mascot(150, 150)
        
        # Progression
        self.current_zone = 0
        self.zone_completed = [False, False, False]
        self.magic_creatures = []
        self.particles = []
        
        # Effet de tremblement pour vitesse rapide
        self.shake_intensity = 0
        
    def run(self):
        """Boucle principale du jeu."""
        print("\n" + "="*70)
        print("🌈 COLOR THE CALM - MONDE MAGIQUE 🌈")
        print("="*70)
        print("Bienvenue dans un monde de créativité relaxante !")
        print("\n✨ Sélectionne un monde magique à colorier")
        print("🎨 Prends ton temps et colorie avec attention")
        print("🦋 Découvre la magie qui apparaît !\n")
        print("="*70 + "\n")
        
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            
            # Gérer les événements
            self.handle_events()
            
            # Mettre à jour
            self.update(dt)
            
            # Dessiner
            self.draw()
            
            pygame.display.flip()
        
        self.cleanup()
    
    def handle_events(self):
        """Gérer les événements."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == 'coloring':
                        self.game_state = 'selection'
                        self.current_drawing = None
                    else:
                        self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.handle_click(event.pos)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.is_coloring = False
                    self.last_mouse_pos = None
            
            elif event.type == pygame.MOUSEMOTION:
                if self.is_coloring and self.game_state == 'coloring':
                    self.handle_coloring(event.pos)
    
    def handle_click(self, pos):
        """Gérer les clics."""
        if self.game_state == 'selection':
            self.handle_theme_selection(pos)
        elif self.game_state == 'coloring':
            # Vérifier le bouton de retour
            if self.is_back_button_clicked(pos):
                self.game_state = 'selection'
                self.reset_game()
                return
            
            # Vérifier si on clique sur une couleur
            color = self.get_color_at_pos(pos)
            if color:
                self.current_color = color
            else:
                self.is_coloring = True
                self.last_mouse_pos = pos
        elif self.game_state == 'celebration':
            # Retour à la sélection
            self.game_state = 'selection'
            self.reset_game()
    
    def handle_theme_selection(self, pos):
        """Gérer la sélection d'un thème."""
        themes = [ForestDrawing, SkyDrawing, GardenDrawing, AnimalDrawing]
        
        # Disposition des cartes de thèmes
        card_width = 200
        card_height = 250
        spacing = 40
        start_x = (self.screen_width - (card_width * 4 + spacing * 3)) // 2
        start_y = 250
        
        for i, theme_class in enumerate(themes):
            card_x = start_x + i * (card_width + spacing)
            card_rect = pygame.Rect(card_x, start_y, card_width, card_height)
            
            if card_rect.collidepoint(pos):
                self.selected_theme = theme_class
                self.current_drawing = theme_class(self.screen_width, self.screen_height)
                self.coloring_surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
                self.coloring_surface.fill((0, 0, 0, 0))
                self.game_state = 'coloring'
                self.current_zone = 0
                self.zone_completed = [False, False, False]
                self.mascot.show_message('intro', self.current_drawing.mascot_messages.get('intro', ''))
                break
    
    def handle_coloring(self, pos):
        """Gérer le coloriage."""
        if self.last_mouse_pos:
            # Calculer la vitesse
            dx = pos[0] - self.last_mouse_pos[0]
            dy = pos[1] - self.last_mouse_pos[1]
            self.mouse_speed = math.sqrt(dx*dx + dy*dy)
            
            # Effet de tremblement si trop rapide
            if self.mouse_speed > 15:
                self.shake_intensity = min(8, self.mouse_speed / 5)
                self.feedback_system.add_warning_feedback("Ralentis un peu 🌸")
            else:
                self.shake_intensity *= 0.9
            
            # Colorier
            x, y = pos
            # Vérifier qu'on est dans la zone de dessin (pas sur la palette ni la barre de progression)
            if 20 <= x <= self.screen_width - 20 and 60 <= y < self.screen_height - 290:
                # Vérifier dans quelle zone on colorie
                in_correct_zone = self.check_zone_coloring(pos)
                
                # Dessiner
                pygame.draw.circle(self.coloring_surface, self.current_color, pos, 8)
                
                # Feedback selon vitesse et précision
                if self.mouse_speed < 8:
                    if in_correct_zone:
                        self.feedback_system.add_excellent_feedback()
                        # Chance de faire apparaître une créature
                        if random.random() < 0.03:
                            self._spawn_magic_creature(pos)
                        # Particules lumineuses
                        for _ in range(2):
                            self.particles.append(FeedbackParticle(x, y, (255, 230, 150)))
                    else:
                        self.feedback_system.add_good_feedback()
                elif self.mouse_speed < 15:
                    if in_correct_zone:
                        self.feedback_system.add_good_feedback()
        
        self.last_mouse_pos = pos
    
    def check_zone_coloring(self, pos):
        """Vérifier si on colorie dans la bonne zone."""
        if not self.current_drawing:
            return False
        
        in_correct_zone = False
        for zone in self.current_drawing.zones:
            if zone['zone_index'] == self.current_zone:
                if self._is_in_zone(zone, pos):
                    zone['filled'] = True
                    in_correct_zone = True
                    break
        
        return in_correct_zone
    
    def _is_in_zone(self, zone, pos):
        """Vérifier si une position est dans une zone."""
        x, y = pos
        
        if zone['type'] in ['circle', 'petal', 'center']:
            cx, cy = zone['center']
            distance = math.sqrt((x - cx)**2 + (y - cy)**2)
            return distance <= zone['radius']
        
        elif zone['type'] == 'rectangle':
            return zone['rect'].collidepoint(pos)
        
        elif zone['type'] == 'polygon':
            # Test simple de point dans polygone
            points = zone['points']
            cx = sum(p[0] for p in points) / len(points)
            cy = sum(p[1] for p in points) / len(points)
            distance = math.sqrt((x - cx)**2 + (y - cy)**2)
            return distance <= 40
        
        elif zone['type'] == 'star':
            cx, cy = zone['center']
            distance = math.sqrt((x - cx)**2 + (y - cy)**2)
            return distance <= zone['size']
        
        return False
    
    def _spawn_magic_creature(self, pos):
        """Faire apparaître une créature magique."""
        creature_type = random.choice(['butterfly', 'bird', 'firefly'])
        self.magic_creatures.append(MagicCreature(pos[0], pos[1], creature_type))
    
    def is_back_button_clicked(self, pos):
        """Vérifier si le bouton de retour est cliqué."""
        button_x = 640
        button_y = self.screen_height - 270
        button_width = 380
        button_height = 50
        button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        return button_rect.collidepoint(pos)
    
    def get_color_at_pos(self, pos):
        """Obtenir la couleur sous la position de la souris."""
        palette_y = self.screen_height - 110
        palette_height = 80
        
        if palette_y <= pos[1] <= palette_y + palette_height:
            color_size = 50
            spacing = 10
            start_x = (self.screen_width - (color_size * len(self.colors) + spacing * (len(self.colors) - 1))) // 2
            
            for i, color in enumerate(self.colors):
                color_x = start_x + i * (color_size + spacing)
                color_rect = pygame.Rect(color_x, palette_y + 15, color_size, color_size)
                if color_rect.collidepoint(pos):
                    return color
        
        return None
    
    def update(self, dt):
        """Mettre à jour le jeu."""
        if self.game_state == 'coloring':
            # Mettre à jour mascotte
            self.mascot.update(dt)
            
            # Mettre à jour feedback
            self.feedback_system.update(dt)
            
            # Mettre à jour créatures
            for creature in self.magic_creatures[:]:
                creature.update(dt)
                if creature.age >= creature.lifetime:
                    self.magic_creatures.remove(creature)
            
            # Mettre à jour particules
            self.particles = [p for p in self.particles if p.update(dt)]
            
            # Vérifier complétion de zone
            self._check_zone_completion()
    
    def _check_zone_completion(self):
        """Vérifier si la zone actuelle est complétée."""
        if not self.current_drawing or self.zone_completed[self.current_zone]:
            return
        
        zone_zones = [z for z in self.current_drawing.zones if z['zone_index'] == self.current_zone]
        if not zone_zones:
            return
        
        filled_count = sum(1 for z in zone_zones if z.get('filled', False))
        completion = filled_count / len(zone_zones)
        
        if completion >= 0.7:
            self.zone_completed[self.current_zone] = True
            self._on_zone_completed()
    
    def _on_zone_completed(self):
        """Appelé quand une zone est complétée."""
        # Message de félicitations
        zone_name = self.current_drawing.zone_names[self.current_zone]
        self.feedback_system.add_zone_complete_message(f"✨ {zone_name} terminé !")
        
        # Message de la mascotte
        mascot_key = f'zone_{self.current_zone}'
        self.mascot.show_message('celebration', self.current_drawing.mascot_messages.get(mascot_key, ''))
        
        # Faire apparaître des créatures
        for _ in range(5):
            x = random.randint(200, 800)
            y = random.randint(150, 400)
            self._spawn_magic_creature((x, y))
        
        # Passer à la zone suivante ou finir
        if self.current_zone < 2:
            self.current_zone += 1
        else:
            # Toutes les zones complétées !
            self.game_state = 'celebration'
    
    def draw(self):
        """Dessiner le jeu."""
        if self.game_state == 'selection':
            self.draw_selection_screen()
        elif self.game_state == 'coloring':
            self.draw_coloring_screen()
        elif self.game_state == 'celebration':
            self.draw_celebration_screen()
    
    def draw_selection_screen(self):
        """Dessiner l'écran de sélection."""
        # Fond dégradé pastel
        for y in range(self.screen_height):
            progress = y / self.screen_height
            r = int(200 + (255 - 200) * progress)
            g = int(220 + (240 - 220) * progress)
            b = int(255)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.screen_width, y))
        
        # Titre
        font_huge = get_emoji_font(80)
        title = font_huge.render("🌈 Color the Calm 🌈", True, (150, 100, 180))
        title_rect = title.get_rect(center=(self.screen_width // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Sous-titre
        font_large = get_emoji_font(36)
        subtitle = font_large.render("Choisis un monde magique à colorier", True, (120, 80, 150))
        subtitle_rect = subtitle.get_rect(center=(self.screen_width // 2, 170))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Cartes de thèmes
        themes = [
            (ForestDrawing, "🌳", "Forêt\nMagique", (150, 220, 150)),
            (SkyDrawing, "✨", "Ciel\nÉtoilé", (180, 200, 255)),
            (GardenDrawing, "🌺", "Jardin\nEnchanté", (255, 180, 200)),
            (AnimalDrawing, "🦄", "Animaux\nFantastiques", (220, 180, 255))
        ]
        
        card_width = 200
        card_height = 250
        spacing = 40
        start_x = (self.screen_width - (card_width * 4 + spacing * 3)) // 2
        start_y = 250
        
        mouse_pos = pygame.mouse.get_pos()
        
        for i, (theme_class, emoji, name, color) in enumerate(themes):
            card_x = start_x + i * (card_width + spacing)
            card_rect = pygame.Rect(card_x, start_y, card_width, card_height)
            
            # Effet de survol
            is_hovered = card_rect.collidepoint(mouse_pos)
            offset = -10 if is_hovered else 0
            shadow_offset = 5 if is_hovered else 3
            
            # Ombre
            shadow_rect = card_rect.copy()
            shadow_rect.y += shadow_offset
            pygame.draw.rect(self.screen, (180, 180, 180), shadow_rect, border_radius=20)
            
            # Carte
            card_rect.y += offset
            pygame.draw.rect(self.screen, (255, 255, 255), card_rect, border_radius=20)
            pygame.draw.rect(self.screen, color, card_rect, 5, border_radius=20)
            
            # Emoji
            emoji_font = get_emoji_font(100)
            emoji_surf = emoji_font.render(emoji, True, color)
            emoji_rect = emoji_surf.get_rect(center=(card_x + card_width // 2, start_y + 80 + offset))
            self.screen.blit(emoji_surf, emoji_rect)
            
            # Nom
            font_medium = pygame.font.Font(None, 32)
            lines = name.split('\n')
            for j, line in enumerate(lines):
                line_surf = font_medium.render(line, True, (100, 80, 120))
                line_rect = line_surf.get_rect(center=(card_x + card_width // 2, start_y + 170 + j * 35 + offset))
                self.screen.blit(line_surf, line_rect)
        
        # Instructions
        font_small = pygame.font.Font(None, 28)
        instruction = font_small.render("Clique sur une carte pour commencer ✨", True, (120, 100, 140))
        instruction_rect = instruction.get_rect(center=(self.screen_width // 2, 600))
        self.screen.blit(instruction, instruction_rect)
    
    def draw_coloring_screen(self):
        """Dessiner l'écran de coloriage."""
        # Fond blanc doux avec shake
        shake_x = random.randint(-int(self.shake_intensity), int(self.shake_intensity))
        shake_y = random.randint(-int(self.shake_intensity), int(self.shake_intensity))
        
        self.screen.fill((250, 245, 240))
        
        # Zone de dessin (centrée, laisse place pour barre de progression en bas)
        drawing_rect = pygame.Rect(20, 60, self.screen_width - 40, self.screen_height - 290)
        pygame.draw.rect(self.screen, (255, 255, 255), drawing_rect, border_radius=15)
        pygame.draw.rect(self.screen, (220, 220, 220), drawing_rect, 3, border_radius=15)
        
        # Dessiner le coloriage fait
        self.screen.blit(self.coloring_surface, (shake_x, shake_y))
        
        # Dessiner les contours du dessin
        if self.current_drawing:
            self.current_drawing.draw_outline(self.screen)
        
        # Particules
        for particle in self.particles:
            particle.draw(self.screen)
        
        # Créatures magiques
        for creature in self.magic_creatures:
            creature.draw(self.screen)
        
        # Mascotte
        self.mascot.draw(self.screen)
        
        # Instructions en haut
        self._draw_instructions()
        
        # Progression des zones
        self._draw_zone_progress()
        
        # Feedback
        self.feedback_system.draw(self.screen, self.screen_width, self.screen_height)
        
        # Palette de couleurs
        self._draw_palette()
    
    def _draw_instructions(self):
        """Dessiner les instructions."""
        if not self.current_drawing:
            return
        
        font = get_emoji_font(28)
        
        if self.current_zone < len(self.current_drawing.zone_instructions):
            text = f"✨ {self.current_drawing.zone_instructions[self.current_zone]}"
        else:
            text = "✨ Monde complété ! La magie opère ! ✨"
        
        text_surface = font.render(text, True, (100, 80, 120))
        text_rect = text_surface.get_rect(center=(self.screen_width // 2, 30))
        
        # Fond
        bg_rect = text_rect.inflate(30, 15)
        pygame.draw.rect(self.screen, (255, 255, 255, 200), bg_rect, border_radius=15)
        pygame.draw.rect(self.screen, (200, 180, 220), bg_rect, 2, border_radius=15)
        
        self.screen.blit(text_surface, text_rect)
    
    def _draw_zone_progress(self):
        """Dessiner la progression des zones."""
        if not self.current_drawing:
            return
        
        # Position en bas, sous la zone de dessin, avant la palette
        box_y = self.screen_height - 270
        box_width = 600
        box_height = 50
        box_x = 20
        
        # Fond
        pygame.draw.rect(self.screen, (255, 255, 255),
                        (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (200, 200, 200),
                        (box_x, box_y, box_width, box_height), 3, border_radius=15)
        
        # Zones en ligne horizontale
        font_small = pygame.font.Font(None, 20)
        zone_width = (box_width - 40) // 3
        
        for i, zone_name in enumerate(self.current_drawing.zone_names):
            x_pos = box_x + 20 + i * (zone_width + 10)
            
            # Indicateur
            if i == self.current_zone and not self.zone_completed[i]:
                indicator = "▶"
                color = (255, 150, 0)
            elif self.zone_completed[i]:
                indicator = "✓"
                color = (100, 200, 100)
            else:
                indicator = "○"
                color = (180, 180, 180)
            
            text = f"{indicator} {zone_name}"
            text_surf = font_small.render(text, True, color)
            self.screen.blit(text_surf, (x_pos, box_y + 15))
        
        # Bouton de retour à droite de la barre
        button_x = box_x + box_width + 20
        button_width = 380
        button_rect = pygame.Rect(button_x, box_y, button_width, box_height)
        
        # Effet de survol
        mouse_pos = pygame.mouse.get_pos()
        is_hovered = button_rect.collidepoint(mouse_pos)
        button_color = (255, 180, 100) if is_hovered else (255, 220, 180)
        border_color = (255, 150, 50) if is_hovered else (220, 180, 140)
        
        pygame.draw.rect(self.screen, button_color, button_rect, border_radius=10)
        pygame.draw.rect(self.screen, border_color, button_rect, 3, border_radius=10)
        
        # Texte du bouton
        font_button = get_emoji_font(22)
        button_text = font_button.render("◄ Changer de dessin", True, (100, 60, 40))
        button_text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, button_text_rect)
    
    def _draw_palette(self):
        """Dessiner la palette de couleurs."""
        palette_y = self.screen_height - 110
        palette_height = 80
        
        # Fond
        pygame.draw.rect(self.screen, (255, 255, 255),
                        (10, palette_y, self.screen_width - 20, palette_height),
                        border_radius=15)
        pygame.draw.rect(self.screen, (200, 200, 200),
                        (10, palette_y, self.screen_width - 20, palette_height),
                        3, border_radius=15)
        
        # Couleurs
        color_size = 50
        spacing = 10
        start_x = (self.screen_width - (color_size * len(self.colors) + spacing * (len(self.colors) - 1))) // 2
        
        for i, color in enumerate(self.colors):
            color_x = start_x + i * (color_size + spacing)
            color_y = palette_y + 15
            
            # Cercle de couleur
            pygame.draw.circle(self.screen, color, (color_x + color_size // 2, color_y + color_size // 2), color_size // 2)
            
            # Bordure
            border_color = (255, 215, 0) if color == self.current_color else (180, 180, 180)
            border_width = 4 if color == self.current_color else 2
            pygame.draw.circle(self.screen, border_color, (color_x + color_size // 2, color_y + color_size // 2), color_size // 2, border_width)
    
    def draw_celebration_screen(self):
        """Dessiner l'écran de célébration."""
        # Fond semi-transparent
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(230)
        overlay.fill((30, 20, 50))
        self.screen.blit(overlay, (0, 0))
        
        time = pygame.time.get_ticks() / 1000.0
        
        # Confettis
        for i in range(60):
            x = (self.screen_width // 2 + math.sin(time * 2 + i) * 450) % self.screen_width
            y = (time * 120 + i * 25) % self.screen_height
            size = 5 + (i % 4) * 2
            colors = [(255, 200, 150), (255, 150, 200), (150, 200, 255), (200, 255, 150)]
            color = colors[i % len(colors)]
            pygame.draw.circle(self.screen, color, (int(x), int(y)), size)
        
        # Boîte de célébration
        box_width = 700
        box_height = 450
        box_x = self.screen_width // 2 - box_width // 2
        box_y = self.screen_height // 2 - box_height // 2
        
        # Bordure arc-en-ciel
        rainbow_colors = [(255, 150, 180), (255, 200, 150), (255, 255, 180),
                         (180, 255, 180), (180, 220, 255), (220, 180, 255)]
        for i in range(len(rainbow_colors)):
            offset = int(math.sin(time * 3 + i) * 5)
            pygame.draw.rect(self.screen, rainbow_colors[i],
                           (box_x - i*4 + offset, box_y - i*4 + offset,
                            box_width + i*8, box_height + i*8), 4, border_radius=25)
        
        # Fond blanc
        pygame.draw.rect(self.screen, (255, 255, 255),
                        (box_x, box_y, box_width, box_height), border_radius=20)
        
        # Titre
        font_huge = get_emoji_font(80)
        title = font_huge.render("🎉 MAGNIFIQUE ! 🎉", True, (255, 150, 0))
        title_rect = title.get_rect(center=(self.screen_width // 2, box_y + 70))
        self.screen.blit(title, title_rect)
        
        # Messages
        font_large = get_emoji_font(36)
        messages = [
            "Tu as complété ce monde magique !",
            "",
            "Grâce à ta patience et ton attention,",
            "tu as transformé ce dessin en",
            "une œuvre pleine de vie et de couleurs ! ✨",
            "",
            f"🌟 {self.feedback_system.excellent_count} moments parfaits 🌟"
        ]
        
        for i, msg in enumerate(messages):
            msg_surf = font_large.render(msg, True, (100, 80, 120))
            msg_rect = msg_surf.get_rect(center=(self.screen_width // 2, box_y + 160 + i * 40))
            self.screen.blit(msg_surf, msg_rect)
        
        # Icônes tournantes
        if self.current_drawing:
            icon_font = get_emoji_font(50)
            icons = ["🌟", "✨", "🦋", "🌸", "🌈", "💫"]
            for i, icon in enumerate(icons):
                angle = (i / len(icons)) * math.pi * 2 + time * 0.5
                icon_x = self.screen_width // 2 + math.cos(angle) * 200
                icon_y = box_y + 320 + math.sin(angle) * 60
                icon_surf = icon_font.render(icon, True, (255, 180, 200))
                icon_rect = icon_surf.get_rect(center=(icon_x, icon_y))
                self.screen.blit(icon_surf, icon_rect)
        
        # Instruction
        pulse = abs(math.sin(time * 3)) * 0.4 + 0.6
        font_medium = get_emoji_font(30)
        instruction = "Clique pour découvrir un nouveau monde ✨"
        inst_color = (int(255 * pulse), int(180 * pulse), int(200 * pulse))
        inst_surf = font_medium.render(instruction, True, inst_color)
        inst_rect = inst_surf.get_rect(center=(self.screen_width // 2, box_y + box_height - 40))
        self.screen.blit(inst_surf, inst_rect)
    
    def reset_game(self):
        """Réinitialiser le jeu."""
        self.current_drawing = None
        self.current_zone = 0
        self.zone_completed = [False, False, False]
        self.magic_creatures = []
        self.particles = []
        self.feedback_system = FeedbackSystem()
    
    def cleanup(self):
        """Nettoyer et fermer."""
        pygame.quit()


class FeedbackParticle:
    """Particule visuelle lumineuse."""
    
    def __init__(self, x, y, color):
        """Initialiser une particule."""
        self.x = x
        self.y = y
        self.color = color
        self.size = random.randint(4, 8)
        self.velocity_x = random.uniform(-50, 50)
        self.velocity_y = random.uniform(-100, -50)
        self.lifetime = random.uniform(0.5, 1.0)
        self.age = 0
    
    def update(self, dt):
        """Mettre à jour la particule."""
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        self.velocity_y += 200 * dt
        self.age += dt
        return self.age < self.lifetime
    
    def draw(self, screen):
        """Dessiner la particule."""
        alpha = 1 - (self.age / self.lifetime)
        size = int(self.size * alpha)
        if size > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), size)


class Mascot:
    """Mascotte papillon qui guide."""
    
    def __init__(self, x, y):
        """Initialiser la mascotte."""
        self.x = x
        self.y = y
        self.base_y = y
        self.message = ""
        self.message_timer = 0
    
    def show_message(self, message_type, message):
        """Afficher un message."""
        self.message = message
        self.message_timer = 4.0
    
    def update(self, dt):
        """Mettre à jour la mascotte."""
        time_offset = pygame.time.get_ticks() / 1000.0
        self.y = self.base_y + math.sin(time_offset * 2) * 15
        
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ""
    
    def draw(self, screen):
        """Dessiner la mascotte."""
        wing_flap = math.sin(pygame.time.get_ticks() / 200) * 0.5 + 0.5
        
        # Ailes
        left_x = self.x - 15 - int(wing_flap * 10)
        pygame.draw.ellipse(screen, (255, 180, 220),
                          (left_x - 20, self.y - 10, 20, 10))
        
        right_x = self.x + 15 + int(wing_flap * 10)
        pygame.draw.ellipse(screen, (220, 180, 255),
                          (right_x, self.y - 10, 20, 10))
        
        # Corps
        pygame.draw.ellipse(screen, (120, 80, 150),
                          (self.x - 4, self.y - 12, 8, 24))
        
        # Tête
        pygame.draw.circle(screen, (150, 120, 180), (int(self.x), int(self.y - 16)), 6)
        
        # Antennes
        pygame.draw.line(screen, (120, 80, 150),
                       (int(self.x - 2), int(self.y - 20)),
                       (int(self.x - 6), int(self.y - 28)), 2)
        pygame.draw.line(screen, (120, 80, 150),
                       (int(self.x + 2), int(self.y - 20)),
                       (int(self.x + 6), int(self.y - 28)), 2)
        pygame.draw.circle(screen, (255, 200, 255), (int(self.x - 6), int(self.y - 28)), 3)
        pygame.draw.circle(screen, (255, 200, 255), (int(self.x + 6), int(self.y - 28)), 3)
        
        # Message
        if self.message:
            font = pygame.font.Font(None, 22)
            text_surface = font.render(self.message, True, (100, 70, 120))
            
            padding = 10
            bubble_width = text_surface.get_width() + padding * 2
            bubble_height = text_surface.get_height() + padding * 2
            bubble_x = self.x - bubble_width // 2
            bubble_y = self.y - 60
            
            bubble_rect = pygame.Rect(bubble_x, bubble_y, bubble_width, bubble_height)
            pygame.draw.rect(screen, (255, 255, 255), bubble_rect, border_radius=10)
            pygame.draw.rect(screen, (220, 200, 230), bubble_rect, 2, border_radius=10)
            
            screen.blit(text_surface, (bubble_x + padding, bubble_y + padding))


class MagicCreature:
    """Créature magique qui apparaît."""
    
    def __init__(self, x, y, creature_type):
        """Initialiser une créature."""
        self.x = x
        self.y = y
        self.start_y = y
        self.creature_type = creature_type
        self.age = 0
        self.lifetime = random.uniform(3.0, 5.0)
        self.float_speed = random.uniform(0.5, 1.5)
        self.horizontal_speed = random.uniform(-20, 20)
        
        if creature_type == 'butterfly':
            self.colors = [(255, 180, 220), (255, 220, 180)]
            self.size = 15
        elif creature_type == 'bird':
            self.colors = [(180, 220, 255), (150, 200, 255)]
            self.size = 12
        else:  # firefly
            self.colors = [(255, 255, 180), (255, 240, 120)]
            self.size = 8
    
    def update(self, dt):
        """Mettre à jour la créature."""
        self.age += dt
        self.x += self.horizontal_speed * dt
        self.y = self.start_y + math.sin(self.age * self.float_speed) * 30
    
    def draw(self, screen):
        """Dessiner la créature."""
        if self.age >= self.lifetime:
            return
        
        alpha = 1 - (self.age / self.lifetime)
        
        if self.creature_type == 'butterfly':
            wing_flap = math.sin(self.age * 10) * 0.5 + 0.5
            size = int(self.size * alpha)
            
            pygame.draw.circle(screen, self.colors[0],
                             (int(self.x - 10 - wing_flap * 5), int(self.y)), size)
            pygame.draw.circle(screen, self.colors[1],
                             (int(self.x + 10 + wing_flap * 5), int(self.y)), size)
            pygame.draw.circle(screen, (120, 100, 100), (int(self.x), int(self.y)), 4)
        
        elif self.creature_type == 'bird':
            size = int(self.size * alpha)
            pygame.draw.ellipse(screen, self.colors[0],
                              (int(self.x - size), int(self.y - size//2),
                               size * 2, size))
        
        else:  # firefly
            glow_size = int(self.size * alpha * 2)
            pygame.draw.circle(screen, self.colors[1], (int(self.x), int(self.y)), glow_size)
            pygame.draw.circle(screen, (255, 255, 255), (int(self.x), int(self.y)), int(self.size * alpha // 2))


def main():
    """Point d'entrée du jeu."""
    game = ColorTheCalmGame()
    game.run()


if __name__ == "__main__":
    main()
