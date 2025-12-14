"""
Color the Calm - Jeu de coloriage interactif pour enfants
Un jeu relaxant qui encourage la précision et les mouvements lents.
"""

import pygame
import math
import random
from coloring_page import ColoringPage, ColorPalette
from feedback_system import FeedbackSystem


class ColorTheCalmGame:
    """
    Jeu principal de coloriage interactif avec histoire magique.
    """
    
    def __init__(self):
        """Initialiser le jeu."""
        pygame.init()
        
        # Configuration de l'écran
        self.screen_width = 1024
        self.screen_height = 768
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("🌈 Color the Calm - Forêt Magique 🌲")
        
        # Horloge
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # Page de coloriage
        self.coloring_page = ColoringPage(self.screen_width, self.screen_height)
        
        # Palette de couleurs
        self.color_palette = ColorPalette(50, self.screen_height - 120)
        
        # Système de feedback
        self.feedback_system = FeedbackSystem()
        
        # Mascotte guide (papillon)
        self.mascot = Mascot(150, 150)
        
        # État du jeu
        self.running = True
        self.current_color = (255, 100, 150)  # Rose par défaut
        self.is_coloring = False
        self.last_mouse_pos = None
        self.mouse_speed = 0
        
        # Particules de feedback
        self.particles = []
        
        # Créatures magiques qui apparaissent
        self.magic_creatures = []
        
        # Progression narrative
        self.current_zone = 0  # 0=ciel, 1=arbres, 2=animaux
        self.zone_completion = [0.0, 0.0, 0.0]  # Progression de chaque zone
        self.zone_completed = [False, False, False]
        self.story_phase = 0  # 0=intro, 1=en cours, 2=finale
        
        # Collection magique
        self.magic_collection = []
        self.show_final_celebration = False
        
    def run(self):
        """Boucle principale du jeu."""
        print("\n" + "="*70)
        print("� COLOR THE CALM - LA FLEUR MAGIQUE 🌸")
        print("="*70)
        print("Bienvenue dans le Jardin Magique !")
        print("\n📜 HISTOIRE :\n")
        print("  Il était une fois une fleur magique qui a perdu ses couleurs...")
        print("  Les créatures magiques sont parties et tout est devenu gris.")
        print("  🦋 TA MISSION : Redonner vie à la fleur en la coloriant !\n")
        print("📖 COMMENT JOUER :\n")
        print("  👉 ETAPE 1 : Colorie les PÉTALES pour faire briller la fleur")
        print("  💐 ETAPE 2 : Colorie le CŒUR et la TIGE pour la renforcer")
        print("  🍃 ETAPE 3 : Colorie les FEUILLES pour compléter la magie\n")
        print("  🎨 Choisis une couleur dans la palette en bas")
        print("  💆 Clique et glisse DOUCEMENT pour colorier")
        print("  ✨ Reste dans les lignes pour des effets magiques !\n")
        print("💡 ASTUCE : Plus tu colories lentement et précisément,")
        print("           plus tu verras apparaître de créatures magiques !\n")
        print("="*70 + "\n")
        
        # Message initial de la mascotte
        self.mascot.show_message('intro')
        
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            
            # Récupérer la position de la souris
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()[0]
            
            # Gérer les événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    elif event.key == pygame.K_r:
                        # Réinitialiser la page
                        self.coloring_page.reset()
                        self.particles = []
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Vérifier si on clique sur la palette
                    selected_color = self.color_palette.get_color_at(mouse_pos)
                    if selected_color:
                        self.current_color = selected_color
                    elif self.show_final_celebration:
                        # Clic pour fermer la célébration
                        self.show_final_celebration = False
                    else:
                        self.is_coloring = True
                        self.last_mouse_pos = mouse_pos
                elif event.type == pygame.MOUSEBUTTONUP:
                    self.is_coloring = False
                    self.last_mouse_pos = None
                    self.mouse_speed = 0
            
            # Calculer la vitesse de la souris
            if mouse_pressed and self.last_mouse_pos:
                dx = mouse_pos[0] - self.last_mouse_pos[0]
                dy = mouse_pos[1] - self.last_mouse_pos[1]
                distance = math.sqrt(dx*dx + dy*dy)
                self.mouse_speed = distance / (dt + 0.001)  # Pixels par seconde
            
            # Colorier si la souris est pressée
            if self.is_coloring and mouse_pressed:
                # Vérifier si on est sur la zone de coloriage
                if not self.color_palette.is_over_palette(mouse_pos):
                    result = self.coloring_page.color_at(mouse_pos, self.current_color, self.current_zone)
                    
                    # Générer du feedback basé sur la vitesse et la précision
                    if result['success']:
                        is_slow = self.mouse_speed < 200  # Vitesse lente
                        is_precise = result['in_bounds']
                        is_correct_zone = result['correct_zone']
                        
                        # Ajouter des particules selon la qualité
                        if is_slow and is_precise and is_correct_zone:
                            # Excellent ! Particules dorées
                            self.feedback_system.add_excellent_feedback()
                            self._spawn_particles(mouse_pos, (255, 220, 100), 3)
                            
                            # Parfois faire apparaître une créature magique
                            if random.random() < 0.03:  # 3% de chance
                                self._spawn_magic_creature(mouse_pos)
                        elif is_slow and is_correct_zone:
                            # Bien, mais sorti des limites
                            self.feedback_system.add_good_feedback()
                            self._spawn_particles(mouse_pos, (150, 200, 255), 1)
                        elif is_precise:
                            # Précis mais trop rapide
                            self.feedback_system.add_warning_feedback("Doucement !")
                        elif not is_correct_zone:
                            # Mauvaise zone
                            self.feedback_system.add_warning_feedback("Colorie la zone actuelle d'abord !")
                        else:
                            # Trop rapide et imprécis
                            self.feedback_system.add_warning_feedback("Ralentis !")
            
            self.last_mouse_pos = mouse_pos
            
            # Mettre à jour les particules
            self.particles = [p for p in self.particles if p.update(dt)]
            
            # Mettre à jour les créatures magiques
            for creature in self.magic_creatures:
                creature.update(dt)
            
            # Vérifier la complétion des zones
            self._check_zone_completion()
            
            # Mettre à jour le système de feedback
            self.feedback_system.update(dt)
            
            # Mettre à jour la mascotte
            self.mascot.update(dt)
            
            # Dessiner
            self.screen.fill((245, 240, 250))  # Fond doux lavande
            
            # Dessiner la page de coloriage
            self.coloring_page.draw(self.screen)
            
            # Dessiner les créatures magiques
            for creature in self.magic_creatures:
                creature.draw(self.screen)
            
            # Dessiner la palette
            self.color_palette.draw(self.screen, self.current_color)
            
            # Dessiner les particules
            for particle in self.particles:
                particle.draw(self.screen)
            
            # Dessiner le feedback
            self.feedback_system.draw(self.screen, self.screen_width, self.screen_height)
            
            # Dessiner la mascotte
            self.mascot.draw(self.screen)
            
            # Afficher les instructions et progression
            self._draw_instructions()
            self._draw_zone_progress()
            
            # Dessiner l'écran de célébration si terminé
            if self.show_final_celebration:
                self._draw_final_celebration()
            
            pygame.display.flip()
        
        self.cleanup()
    
    def _spawn_particles(self, position, color, count):
        """Créer des particules de feedback."""
        for _ in range(count):
            particle = FeedbackParticle(position[0], position[1], color)
            self.particles.append(particle)
    
    def _spawn_magic_creature(self, position):
        """Faire apparaître une créature magique."""
        creature_types = ['butterfly', 'bird', 'firefly']
        creature_type = random.choice(creature_types)
        creature = MagicCreature(position[0], position[1], creature_type)
        self.magic_creatures.append(creature)
    
    def _check_zone_completion(self):
        """Vérifier si une zone est complétée."""
        # Calculer le pourcentage de coloriage pour la zone actuelle
        colored_pixels = self.coloring_page.get_zone_colored_percentage(self.current_zone)
        self.zone_completion[self.current_zone] = colored_pixels
        
        # Si la zone est complétée à 70%
        if colored_pixels >= 0.7 and not self.zone_completed[self.current_zone]:
            self.zone_completed[self.current_zone] = True
            self._on_zone_completed()
    
    def _on_zone_completed(self):
        """Appelé quand une zone est complétée."""
        zone_names = ["les pétales", "le cœur", "les feuilles"]
        zone_name = zone_names[self.current_zone]
        
        # Message de félicitations
        self.feedback_system.add_zone_complete_message(f"Zone complétée : {zone_name} !")
        
        # Message de la mascotte
        if self.current_zone == 0:
            self.mascot.show_message('petals_complete')
        elif self.current_zone == 1:
            self.mascot.show_message('heart_complete')
        elif self.current_zone == 2:
            self.mascot.show_message('leaves_complete')
        
        # Faire apparaître des créatures magiques
        for _ in range(5):
            x = random.randint(200, 800)
            y = random.randint(150, 400)
            self._spawn_magic_creature((x, y))
        
        # Passer à la zone suivante
        if self.current_zone < 2:
            self.current_zone += 1
        else:
            # Toutes les zones complétées !
            self.show_final_celebration = True
            self.magic_collection.append(f"Fleur Magique - {pygame.time.get_ticks()}")
    
    def _draw_instructions(self):
        """Afficher les instructions en haut de l'écran."""
        font = pygame.font.Font(None, 26)
        
        # Instruction basée sur la zone actuelle
        instructions = [
            "� ETAPE 1: Colorie les PÉTALES avec des couleurs douces ✨",
            "💐 ETAPE 2: Colorie le CŒUR et la TIGE pour renforcer la fleur 💚",
            "🍃 ETAPE 3: Colorie les FEUILLES pour compléter la magie 🦋"
        ]
        
        if self.current_zone < len(instructions):
            text = instructions[self.current_zone]
        else:
            text = "✨ Fleur complétée ! Regarde la magie opérer ! ✨"
        
        text_surface = font.render(text, True, (100, 80, 120))
        text_rect = text_surface.get_rect(center=(self.screen_width // 2, 30))
        
        # Fond doux
        bg_rect = text_rect.inflate(30, 15)
        pygame.draw.rect(self.screen, (255, 255, 255, 200), bg_rect, border_radius=15)
        pygame.draw.rect(self.screen, (200, 180, 220), bg_rect, 2, border_radius=15)
        
        self.screen.blit(text_surface, text_rect)
    
    def _draw_zone_progress(self):
        """Afficher la progression des zones."""
        font_title = pygame.font.Font(None, 24)
        font_small = pygame.font.Font(None, 20)
        
        # Position en haut à gauche
        box_x = 20
        box_y = 70
        box_width = 250
        box_height = 140
        
        # Fond
        pygame.draw.rect(self.screen, (255, 255, 255), 
                        (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (200, 200, 200),
                        (box_x, box_y, box_width, box_height), 3, border_radius=15)
        
        # Titre
        title = font_title.render("Progression", True, (100, 100, 150))
        self.screen.blit(title, (box_x + 15, box_y + 10))
        
        # Zones
        zone_names = ["🌸 Pétales", "💐 Cœur", "🍃 Feuilles"]
        zone_colors = [(255, 150, 200), (255, 215, 0), (100, 200, 100)]
        
        for i, (name, color) in enumerate(zip(zone_names, zone_colors)):
            y_pos = box_y + 40 + i * 30
            
            # Nom de la zone
            if i == self.current_zone and not self.zone_completed[i]:
                name_text = f"▶ {name}"
                name_color = (255, 150, 0)
            else:
                name_text = f"  {name}"
                name_color = (100, 100, 100)
            
            name_surface = font_small.render(name_text, True, name_color)
            self.screen.blit(name_surface, (box_x + 15, y_pos))
            
            # Barre de progression
            bar_x = box_x + 110
            bar_width = 120
            bar_height = 15
            
            # Fond de la barre
            pygame.draw.rect(self.screen, (230, 230, 230),
                           (bar_x, y_pos, bar_width, bar_height), border_radius=7)
            
            # Progression
            progress_width = int(bar_width * self.zone_completion[i])
            if progress_width > 0:
                pygame.draw.rect(self.screen, color,
                               (bar_x, y_pos, progress_width, bar_height), border_radius=7)
            
            # Checkmark si complété
            if self.zone_completed[i]:
                check_surface = font_small.render("✓", True, (0, 200, 0))
                self.screen.blit(check_surface, (bar_x + bar_width + 5, y_pos - 2))
    
    def _draw_final_celebration(self):
        """Afficher l'écran de célébration finale."""
        # Overlay semi-transparent
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(220)
        overlay.fill((30, 20, 50))
        self.screen.blit(overlay, (0, 0))
        
        time = pygame.time.get_ticks() / 1000.0
        
        # Pluie d'étoiles et confettis
        for i in range(50):
            x = (self.screen_width // 2 + math.sin(time * 2 + i) * 400) % self.screen_width
            y = (time * 100 + i * 30) % self.screen_height
            size = 6 + (i % 4) * 3
            colors = [(255, 220, 100), (255, 150, 200), (150, 200, 255), (200, 255, 150)]
            color = colors[i % len(colors)]
            pygame.draw.circle(self.screen, color, (int(x), int(y)), size)
        
        # Boîte de célébration
        box_width = 700
        box_height = 450
        box_x = self.screen_width // 2 - box_width // 2
        box_y = self.screen_height // 2 - box_height // 2
        
        # Bordure arc-en-ciel animée
        rainbow_colors = [(255, 100, 150), (255, 200, 100), (255, 255, 150),
                         (150, 255, 150), (150, 200, 255), (200, 150, 255)]
        for i in range(len(rainbow_colors)):
            offset = int(math.sin(time * 3 + i) * 4)
            pygame.draw.rect(self.screen, rainbow_colors[i],
                           (box_x - i*3 + offset, box_y - i*3 + offset,
                            box_width + i*6, box_height + i*6), 3, border_radius=25)
        
        # Fond blanc
        pygame.draw.rect(self.screen, (255, 255, 255),
                        (box_x, box_y, box_width, box_height), border_radius=20)
        
        # Titre animé
        font_huge = pygame.font.Font(None, 70)
        title_text = "🌈 BRAVO ! 🌈"
        title_surface = font_huge.render(title_text, True, (255, 150, 0))
        title_rect = title_surface.get_rect(center=(self.screen_width // 2, box_y + 60))
        self.screen.blit(title_surface, title_rect)
        
        # Messages
        font_large = pygame.font.Font(None, 36)
        messages = [
            "Tu as redonné vie à la fleur magique !",
            "",
            "Grâce à ta patience et ta précision,",
            "ses couleurs brillent à nouveau ! 🌸✨",
            "",
            "Les créatures magiques sont revenues 🦋🐦"
        ]
        
        for i, msg in enumerate(messages):
            msg_surface = font_large.render(msg, True, (80, 50, 120))
            msg_rect = msg_surface.get_rect(center=(self.screen_width // 2, box_y + 140 + i * 45))
            self.screen.blit(msg_surface, msg_rect)
        
        # Dessin de fleur magique (icônes)
        icons = "🌸💐🍃🦋✨🌺🌼🌻"
        icon_font = pygame.font.Font(None, 40)
        for i, icon in enumerate(icons):
            angle = (i / len(icons)) * math.pi * 2 + time
            icon_x = self.screen_width // 2 + math.cos(angle) * 150
            icon_y = box_y + 320 + math.sin(angle) * 40
            icon_surface = icon_font.render(icon, True, (255, 100, 150))
            icon_rect = icon_surface.get_rect(center=(icon_x, icon_y))
            self.screen.blit(icon_surface, icon_rect)
        
        # Instruction
        pulse = abs(math.sin(time * 3)) * 0.3 + 0.7
        font_medium = pygame.font.Font(None, 30)
        instruction = "Clique n'importe où pour continuer..."
        inst_color = (int(255 * pulse), int(150 * pulse), int(200 * pulse))
        inst_surface = font_medium.render(instruction, True, inst_color)
        inst_rect = inst_surface.get_rect(center=(self.screen_width // 2, box_y + box_height - 40))
        self.screen.blit(inst_surface, inst_rect)
    
    def cleanup(self):
        """Nettoyer et fermer le jeu."""
        pygame.quit()


class FeedbackParticle:
    """Particule visuelle pour le feedback."""
    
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
        self.velocity_y += 200 * dt  # Gravité
        self.age += dt
        return self.age < self.lifetime
    
    def draw(self, screen):
        """Dessiner la particule."""
        alpha = 1 - (self.age / self.lifetime)
        size = int(self.size * alpha)
        if size > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), size)


class Mascot:
    """Mascotte papillon qui guide l'enfant."""
    
    def __init__(self, x, y):
        """Initialiser la mascotte."""
        self.x = x
        self.y = y
        self.base_y = y
        self.wing_flap = 0
        self.message = ""
        self.message_timer = 0
        
        self.messages = {
            'intro': [
                "🦋 Bienvenue ! Je suis ton guide magique.",
                "� Aide-moi à redonner vie à cette fleur !"
            ],
            'petals_complete': [
                "✨ Les pétales brillent à nouveau !",
                "🌸 La fleur reprend des couleurs !"
            ],
            'heart_complete': [
                "💐 Le cœur de la fleur rayonne !",
                "🌼 La magie se répand !"
            ],
            'leaves_complete': [
                "🍃 Les feuilles sont éclatantes !",
                "🎉 La fleur est sauvée !"
            ]
        }
    
    def show_message(self, message_type):
        """Afficher un message."""
        if message_type in self.messages:
            self.message = random.choice(self.messages[message_type])
            self.message_timer = 5.0
    
    def update(self, dt):
        """Mettre à jour la mascotte."""
        # Animation de battement d'ailes
        self.wing_flap = math.sin(pygame.time.get_ticks() / 200) * 0.5 + 0.5
        
        # Mouvement flottant
        time_offset = pygame.time.get_ticks() / 1000.0
        self.y = self.base_y + math.sin(time_offset * 2) * 15
        
        # Timer du message
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ""
    
    def draw(self, screen):
        """Dessiner la mascotte."""
        # Ailes
        wing_colors = [(255, 150, 200), (200, 150, 255)]
        wing_size = 20 + int(self.wing_flap * 5)
        
        # Aile gauche
        left_x = self.x - 15 - int(self.wing_flap * 10)
        pygame.draw.ellipse(screen, wing_colors[0], 
                          (left_x - wing_size, self.y - wing_size//2, 
                           wing_size, wing_size//2))
        
        # Aile droite
        right_x = self.x + 15 + int(self.wing_flap * 10)
        pygame.draw.ellipse(screen, wing_colors[1],
                          (right_x, self.y - wing_size//2,
                           wing_size, wing_size//2))
        
        # Corps
        pygame.draw.ellipse(screen, (100, 50, 150),
                          (self.x - 5, self.y - 15, 10, 30))
        
        # Tête
        pygame.draw.circle(screen, (150, 100, 200), (int(self.x), int(self.y - 20)), 8)
        
        # Antennes
        pygame.draw.line(screen, (100, 50, 150),
                       (int(self.x - 3), int(self.y - 26)),
                       (int(self.x - 8), int(self.y - 35)), 2)
        pygame.draw.line(screen, (100, 50, 150),
                       (int(self.x + 3), int(self.y - 26)),
                       (int(self.x + 8), int(self.y - 35)), 2)
        pygame.draw.circle(screen, (255, 200, 255), (int(self.x - 8), int(self.y - 35)), 3)
        pygame.draw.circle(screen, (255, 200, 255), (int(self.x + 8), int(self.y - 35)), 3)
        
        # Message
        if self.message:
            font = pygame.font.Font(None, 24)
            text_surface = font.render(self.message, True, (80, 50, 120))
            
            # Bulle de dialogue
            padding = 10
            bubble_width = text_surface.get_width() + padding * 2
            bubble_height = text_surface.get_height() + padding * 2
            bubble_x = self.x - bubble_width // 2
            bubble_y = self.y - 70
            
            bubble_rect = pygame.Rect(bubble_x, bubble_y, bubble_width, bubble_height)
            pygame.draw.rect(screen, (255, 255, 255), bubble_rect, border_radius=10)
            pygame.draw.rect(screen, (200, 180, 220), bubble_rect, 2, border_radius=10)
            
            screen.blit(text_surface, (bubble_x + padding, bubble_y + padding))


class MagicCreature:
    """Créature magique qui apparaît quand on colorie bien."""
    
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
        
        # Couleurs selon le type
        if creature_type == 'butterfly':
            self.colors = [(255, 150, 200), (255, 200, 150)]
            self.size = 15
        elif creature_type == 'bird':
            self.colors = [(150, 200, 255), (100, 180, 255)]
            self.size = 12
        else:  # firefly
            self.colors = [(255, 255, 150), (255, 230, 100)]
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
            # Papillon simple
            wing_flap = math.sin(self.age * 10) * 0.5 + 0.5
            wing_size = int(self.size * alpha)
            
            # Ailes
            pygame.draw.circle(screen, self.colors[0], 
                             (int(self.x - 10 - wing_flap * 5), int(self.y)), wing_size)
            pygame.draw.circle(screen, self.colors[1],
                             (int(self.x + 10 + wing_flap * 5), int(self.y)), wing_size)
            
            # Corps
            pygame.draw.circle(screen, (100, 100, 100), (int(self.x), int(self.y)), 4)
        
        elif self.creature_type == 'bird':
            # Oiseau simple
            wing_y = int(self.y + math.sin(self.age * 8) * 5)
            size = int(self.size * alpha)
            
            # Corps
            pygame.draw.ellipse(screen, self.colors[0],
                              (int(self.x - size), int(self.y - size//2),
                               size * 2, size))
            
            # Ailes
            pygame.draw.arc(screen, self.colors[1],
                          pygame.Rect(int(self.x - size*2), wing_y - size,
                                    size * 2, size),
                          0, math.pi, 2)
        
        else:  # firefly
            # Luciole brillante
            glow_size = int(self.size * alpha * 2)
            core_size = int(self.size * alpha)
            
            # Lueur
            for i in range(3):
                size = glow_size - i * 3
                if size > 0:
                    color_alpha = int(100 * alpha / (i + 1))
                    pygame.draw.circle(screen, (*self.colors[0], color_alpha),
                                     (int(self.x), int(self.y)), size)
            
            # Centre brillant
            pygame.draw.circle(screen, self.colors[1], (int(self.x), int(self.y)), core_size)


def main():
    """Point d'entrée principal."""
    try:
        game = ColorTheCalmGame()
        game.run()
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
