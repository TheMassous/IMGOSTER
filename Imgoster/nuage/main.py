"""
Safe Zone - Construis ton espace sûr
Jeu de construction d'un refuge mental personnalisé
Pour enfants de 12 ans - Mental Health
"""

import pygame
import math
import random
import sys

# Initialize Pygame
pygame.init()

def get_emoji_font(size):
    """Get a font that supports emoji display."""
    try:
        font = pygame.font.SysFont('segoeuiemoji', size)
        if font:
            return font
    except:
        pass
    
    try:
        return pygame.font.SysFont('arial', size)
    except:
        return pygame.font.Font(None, size)


class Particle:
    """Calming particle effect."""
    def __init__(self, x, y, color=None):
        self.x = x
        self.y = y
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-2, 0)
        self.life = 120
        self.max_life = 120
        self.size = random.randint(2, 4)
        self.color = color if color else (255, 255, 255)
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        return self.life > 0
    
    def draw(self, screen):
        alpha = int(255 * (self.life / self.max_life))
        size = int(self.size * (self.life / self.max_life))
        if size > 0:
            s = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*self.color, alpha), (size, size), size)
            screen.blit(s, (int(self.x - size), int(self.y - size)))


class DecorObject:
    """Placeable object in the safe zone."""
    def __init__(self, x, y, obj_type):
        self.x = x
        self.y = y
        self.obj_type = obj_type
        self.dragging = False
        self.scale = 0
        self.target_scale = 1.0
        
        # Object definitions - ALL objects
        self.objects = {
            # Beach objects
            'palm': {'emoji': '🌴', 'size': 70, 'color': (100, 200, 100)},
            'umbrella': {'emoji': '🏖️', 'size': 65, 'color': (255, 150, 100)},
            'shell': {'emoji': '🐚', 'size': 40, 'color': (255, 220, 200)},
            'crab': {'emoji': '🦀', 'size': 45, 'color': (255, 100, 100)},
            'sun': {'emoji': '☀️', 'size': 55, 'color': (255, 255, 100)},
            'wave': {'emoji': '🌊', 'size': 60, 'color': (100, 150, 255)},
            'dolphin': {'emoji': '🐬', 'size': 50, 'color': (100, 200, 255)},
            'surfboard': {'emoji': '🏄', 'size': 55, 'color': (255, 200, 100)},
            'boat': {'emoji': '⛵', 'size': 60, 'color': (200, 200, 255)},
            'fish': {'emoji': '🐠', 'size': 45, 'color': (255, 150, 200)},
            
            # Forest objects
            'tree': {'emoji': '🌳', 'size': 70, 'color': (100, 200, 100)},
            'pine': {'emoji': '🌲', 'size': 70, 'color': (80, 180, 80)},
            'mushroom': {'emoji': '🍄', 'size': 45, 'color': (255, 100, 100)},
            'deer': {'emoji': '🦌', 'size': 55, 'color': (200, 150, 100)},
            'squirrel': {'emoji': '🐿️', 'size': 40, 'color': (200, 150, 100)},
            'bird': {'emoji': '🐦', 'size': 40, 'color': (100, 200, 255)},
            'butterfly': {'emoji': '🦋', 'size': 40, 'color': (255, 150, 255)},
            'flower': {'emoji': '🌸', 'size': 45, 'color': (255, 150, 200)},
            'leaf': {'emoji': '🍃', 'size': 40, 'color': (150, 255, 150)},
            'campfire': {'emoji': '🔥', 'size': 50, 'color': (255, 150, 50)},
            
            # Room objects
            'couch': {'emoji': '🛋️', 'size': 70, 'color': (200, 150, 100)},
            'bed': {'emoji': '🛏️', 'size': 70, 'color': (200, 200, 255)},
            'book': {'emoji': '📚', 'size': 50, 'color': (150, 150, 200)},
            'lamp': {'emoji': '💡', 'size': 45, 'color': (255, 220, 100)},
            'plant': {'emoji': '🪴', 'size': 50, 'color': (100, 200, 100)},
            'pillow': {'emoji': '🛋️', 'size': 55, 'color': (255, 200, 200)},
            'candle': {'emoji': '🕯️', 'size': 45, 'color': (255, 220, 100)},
            'cat': {'emoji': '🐱', 'size': 50, 'color': (255, 200, 150)},
            'dog': {'emoji': '🐕', 'size': 50, 'color': (200, 150, 100)},
            'teddy': {'emoji': '🧸', 'size': 50, 'color': (200, 150, 100)},
            
            # Sky objects
            'cloud': {'emoji': '☁️', 'size': 65, 'color': (220, 220, 255)},
            'moon': {'emoji': '🌙', 'size': 55, 'color': (255, 255, 200)},
            'star': {'emoji': '⭐', 'size': 40, 'color': (255, 255, 100)},
            'rainbow': {'emoji': '🌈', 'size': 70, 'color': (255, 200, 200)},
            'airplane': {'emoji': '✈️', 'size': 60, 'color': (200, 200, 255)},
            'balloon': {'emoji': '🎈', 'size': 50, 'color': (255, 150, 200)},
            'kite': {'emoji': '🪁', 'size': 55, 'color': (255, 200, 100)},
            'bird_sky': {'emoji': '🕊️', 'size': 45, 'color': (255, 255, 255)},
            'sparkle': {'emoji': '✨', 'size': 40, 'color': (255, 255, 200)},
            'comet': {'emoji': '☄️', 'size': 50, 'color': (255, 200, 100)}
        }
    
    def update(self):
        # Smooth scale animation
        if self.scale < self.target_scale:
            self.scale += 0.05
        elif self.scale > self.target_scale:
            self.scale -= 0.05
    
    def draw(self, screen):
        if self.scale > 0.1:
            obj_info = self.objects.get(self.obj_type, self.objects['star'])
            size = int(obj_info['size'] * self.scale)
            
            # Draw glow if dragging
            if self.dragging:
                glow_surf = pygame.Surface((size * 3, size * 3), pygame.SRCALPHA)
                pygame.draw.circle(glow_surf, (*obj_info['color'], 50), (size * 1.5, size * 1.5), size * 1.5)
                screen.blit(glow_surf, (int(self.x - size * 1.5), int(self.y - size * 1.5)))
            
            # Draw emoji
            emoji_font = get_emoji_font(size)
            emoji_surf = emoji_font.render(obj_info['emoji'], True, (255, 255, 255))
            emoji_rect = emoji_surf.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(emoji_surf, emoji_rect)
    
    def contains_point(self, px, py):
        """Check if point is inside object."""
        obj_info = self.objects.get(self.obj_type, self.objects['star'])
        size = obj_info['size'] * self.scale
        dist = math.sqrt((px - self.x)**2 + (py - self.y)**2)
        return dist < size / 2


class Ambient:
    """Background ambient effects."""
    def __init__(self, ambiance_type):
        self.type = ambiance_type
        self.time = 0
        self.particles = []
        
    def update(self):
        self.time += 1
        
        # Spawn ambient particles
        if self.time % 20 == 0:
            x = random.randint(0, 1024)
            y = random.randint(0, 768)
            
            if self.type == 'beach':
                self.particles.append(Particle(x, y, (200, 230, 255)))
            elif self.type == 'forest':
                self.particles.append(Particle(x, y, (150, 255, 150)))
            elif self.type == 'room':
                self.particles.append(Particle(x, y, (255, 240, 200)))
            elif self.type == 'sky':
                self.particles.append(Particle(x, y, (255, 255, 200)))
        
        # Update particles
        self.particles = [p for p in self.particles if p.update()]
    
    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)


class SafeZoneGame:
    """Main game class."""
    
    def __init__(self):
        self.screen_width = 1024
        self.screen_height = 768
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Safe Zone - Ton espace sûr 🌟")
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.time = 0
        
        # Game phases
        self.phase = "welcome"  # welcome, choose_ambiance, build, interact
        
        # Settings
        self.ambiance = None  # beach, forest, room, sky
        self.lighting = "day"  # day, sunset, night
        self.ambient_sound = None
        
        # Build phase
        self.objects = []
        self.dragging_object = None
        self.mouse_offset = (0, 0)
        
        # UI
        self.selected_object_type = None
        
        # Ambiance-specific object palettes
        self.ambiance_palettes = {
            'beach': ['palm', 'umbrella', 'shell', 'crab', 'sun', 'wave', 'dolphin', 'surfboard', 'boat', 'fish'],
            'forest': ['tree', 'pine', 'mushroom', 'deer', 'squirrel', 'bird', 'butterfly', 'flower', 'leaf', 'campfire'],
            'room': ['couch', 'bed', 'book', 'lamp', 'plant', 'pillow', 'candle', 'cat', 'dog', 'teddy'],
            'sky': ['cloud', 'moon', 'star', 'rainbow', 'airplane', 'balloon', 'kite', 'bird_sky', 'sparkle', 'comet']
        }
        
        self.object_palette = []
        
        # Return button
        self.return_button_rect = pygame.Rect(20, 20, 180, 50)
        self.return_button_hover = False
        
        # Ambiance effects
        self.ambient_effect = None
        
        # Interaction phase
        self.calm_level = 100
        self.interaction_particles = []
        
        # Messages
        self.message = "✨ Bienvenue dans ta Safe Zone magique ! ✨"
        self.message_timer = 0
        
        # Ambiance-specific messages
        self.ambiance_messages = {
            'beach': {
                'welcome': '🏖️ Bienvenue sur ta plage paradisiaque ! 🌊',
                'build': '🐚 Crée ton coin de paradis au bord de la mer ! ☀️',
                'interact': '🌴 Respire l\'air marin et détends-toi... 🌊',
                'calm': ['🐠 Les vagues te bercent doucement...', '🦀 Le soleil brille sur ta plage...', '🐬 Sens le sable sous tes pieds...']
            },
            'forest': {
                'welcome': '🌲 Bienvenue dans ta forêt enchantée ! 🦋',
                'build': '🍄 Construis ton refuge secret dans la nature ! 🌿',
                'interact': '🦌 Écoute les chants des oiseaux... 🎶',
                'calm': ['🐿️ Les arbres te protègent...', '🦋 La nature t\'apaise...', '🌸 L\'air frais te ressource...']
            },
            'room': {
                'welcome': '🛏️ Bienvenue dans ta chambre cozy ! ✨',
                'build': '📚 Aménage ton petit nid douillet ! 🕯️',
                'interact': '😴 Profite de ton espace bien à toi... 💤',
                'calm': ['🐱 Ton refuge est si confortable...', '📖 Tu es en sécurité ici...', '🧸 Tout est calme et paisible...']
            },
            'sky': {
                'welcome': '☁️ Bienvenue dans ton ciel étoilé ! 🌙',
                'build': '⭐ Crée ton univers céleste magique ! ✨',
                'interact': '🌟 Flotte parmi les étoiles... 💫',
                'calm': ['🎈 Tu voles librement...', '🌈 Les nuages te portent...', '✨ Le ciel est infini et doux...']
            }
        }
        
    def set_message(self, msg):
        """Set display message."""
        self.message = msg
        self.message_timer = 300
    
    def handle_events(self):
        """Handle game events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE and self.phase == "welcome":
                    self.phase = "choose_ambiance"
                    self.set_message("Choisis ton ambiance")
                elif event.key == pygame.K_RETURN and self.phase == "build":
                    self.phase = "interact"
                    self.set_message("Profite de ton espace calme")
                elif event.key == pygame.K_BACKSPACE and self.phase == "interact":
                    self.phase = "build"
                    self.set_message("Continue à personnaliser ton espace")
                    
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    # Check return button first
                    if (self.phase in ["build", "interact"]) and self.return_button_rect.collidepoint(event.pos):
                        self.return_to_selection()
                    else:
                        self.handle_click(event.pos)
            elif event.type == pygame.MOUSEMOTION:
                # Update return button hover state
                if self.phase in ["build", "interact"]:
                    self.return_button_hover = self.return_button_rect.collidepoint(event.pos)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.dragging_object:
                        self.dragging_object.dragging = False
                        self.dragging_object = None
                        
                # Update dragging in MOUSEMOTION from above
                if self.dragging_object:
                    mouse_pos = pygame.mouse.get_pos()
                    self.dragging_object.x = mouse_pos[0] + self.mouse_offset[0]
                    self.dragging_object.y = mouse_pos[1] + self.mouse_offset[1]
    
    def return_to_selection(self):
        """Return to ambiance selection screen."""
        self.phase = "choose_ambiance"
        self.ambiance = None
        self.objects.clear()
        self.object_palette = []
        self.selected_object_type = None
        self.ambient_effect = None
        self.calm_level = 100
        self.interaction_particles.clear()
        self.set_message("🎨 Choisis une nouvelle ambiance pour ton refuge ! ✨")
    
    def handle_click(self, pos):
        """Handle mouse click."""
        if self.phase == "choose_ambiance":
            self.handle_ambiance_click(pos)
        elif self.phase == "build":
            self.handle_build_click(pos)
        elif self.phase == "interact":
            self.handle_interact_click(pos)
    
    def handle_ambiance_click(self, pos):
        """Handle click in ambiance selection."""
        # Ambiance buttons (4 quadrants)
        x, y = pos
        half_w = self.screen_width // 2
        half_h = self.screen_height // 2
        
        if y < half_h:
            if x < half_w:
                self.ambiance = "beach"
                self.set_message(self.ambiance_messages['beach']['welcome'])
            else:
                self.ambiance = "forest"
                self.set_message(self.ambiance_messages['forest']['welcome'])
        else:
            if x < half_w:
                self.ambiance = "room"
                self.set_message(self.ambiance_messages['room']['welcome'])
            else:
                self.ambiance = "sky"
                self.set_message(self.ambiance_messages['sky']['welcome'])
        
        # Create ambient effect
        self.ambient_effect = Ambient(self.ambiance)
        
        # Set appropriate object palette for the ambiance
        self.object_palette = self.ambiance_palettes.get(self.ambiance, [])
        
        # Move to lighting choice
        pygame.time.wait(500)
        self.handle_lighting_click((self.screen_width // 2, 200))  # Auto-select day
    
    def handle_lighting_click(self, pos):
        """Handle lighting selection."""
        # For simplicity, default to day, but could add selection UI
        self.lighting = "day"
        self.phase = "build"
        if self.ambiance and self.ambiance in self.ambiance_messages:
            self.set_message(self.ambiance_messages[self.ambiance]['build'])
        else:
            self.set_message("🎨 Crée ton espace magique ! ✨")
    
    def handle_build_click(self, pos):
        """Handle click in build phase."""
        x, y = pos
        
        # Check if clicking on palette (bottom bar)
        if y > self.screen_height - 100:
            # Select object from palette
            palette_x = 80
            palette_spacing = 60
            for i, obj_type in enumerate(self.object_palette):
                obj_x = palette_x + i * palette_spacing
                if abs(x - obj_x) < 25 and y > self.screen_height - 80:
                    self.selected_object_type = obj_type
                    self.set_message(f"✨ {obj_type} sélectionné ! Clique pour le placer 👆")
                    return
        
        # Check if clicking on existing object to drag
        for obj in reversed(self.objects):
            if obj.contains_point(x, y):
                obj.dragging = True
                self.dragging_object = obj
                self.mouse_offset = (obj.x - x, obj.y - y)
                return
        
        # Place new object if one is selected
        if self.selected_object_type and y < self.screen_height - 100:
            new_obj = DecorObject(x, y, self.selected_object_type)
            self.objects.append(new_obj)
            
            # Spawn particles
            for _ in range(10):
                self.interaction_particles.append(Particle(x, y, (255, 255, 200)))
            
            self.set_message(f"💫 {self.selected_object_type} ajouté ! Continue ! 🎨")
    
    def handle_interact_click(self, pos):
        """Handle click in interact phase."""
        # Click anywhere creates calming particles
        x, y = pos
        for _ in range(20):
            self.interaction_particles.append(Particle(x, y, (150, 200, 255)))
        
        # Increase calm level
        self.calm_level = min(100, self.calm_level + 5)
        
        # Show ambiance-specific calm messages
        if self.calm_level == 100:
            self.set_message("😌 Tu es parfaitement calme et serein(e) ! 💖")
        elif self.calm_level > 80 and random.random() < 0.3:
            if self.ambiance in self.ambiance_messages:
                calm_msgs = self.ambiance_messages[self.ambiance]['calm']
                self.set_message(random.choice(calm_msgs))
    
    def update(self):
        """Update game logic."""
        self.time += 1
        
        # Update message timer
        if self.message_timer > 0:
            self.message_timer -= 1
        
        # Update ambient effects
        if self.ambient_effect:
            self.ambient_effect.update()
        
        # Update objects
        for obj in self.objects:
            obj.update()
        
        # Update particles
        self.interaction_particles = [p for p in self.interaction_particles if p.update()]
        
        # Slowly decrease calm level in interact mode
        if self.phase == "interact" and self.time % 120 == 0:
            self.calm_level = max(0, self.calm_level - 1)
    
    def draw_gradient_background(self):
        """Draw gradient background based on ambiance and lighting."""
        # Base colors by ambiance
        if self.ambiance == "beach":
            top = (135, 206, 250) if self.lighting == "day" else (50, 50, 100)
            bottom = (255, 220, 150) if self.lighting == "day" else (30, 30, 60)
        elif self.ambiance == "forest":
            top = (100, 180, 100) if self.lighting == "day" else (30, 60, 30)
            bottom = (50, 120, 50) if self.lighting == "day" else (20, 40, 20)
        elif self.ambiance == "room":
            top = (220, 200, 180) if self.lighting == "day" else (60, 50, 40)
            bottom = (180, 160, 140) if self.lighting == "day" else (40, 35, 30)
        elif self.ambiance == "sky":
            top = (150, 200, 255) if self.lighting == "day" else (20, 20, 50)
            bottom = (200, 230, 255) if self.lighting == "day" else (40, 40, 80)
        else:
            # Default (welcome/choose)
            top = (100, 150, 200)
            bottom = (150, 200, 250)
        
        # Draw gradient
        for y in range(self.screen_height):
            ratio = y / self.screen_height
            r = int(top[0] * (1 - ratio) + bottom[0] * ratio)
            g = int(top[1] * (1 - ratio) + bottom[1] * ratio)
            b = int(top[2] * (1 - ratio) + bottom[2] * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.screen_width, y))
    
    def draw_welcome(self):
        """Draw welcome screen."""
        font_big = get_emoji_font(56)
        font_med = get_emoji_font(32)
        font_small = get_emoji_font(24)
        
        # Title with animation
        pulse = math.sin(self.time / 20) * 0.1 + 0.9
        title_size = int(56 * pulse)
        font_big = get_emoji_font(title_size)
        
        title = "✨ Safe Zone ✨"
        title_surf = font_big.render(title, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen_width // 2, 180))
        
        # Rainbow shadow effect
        colors = [(255, 200, 200), (255, 255, 200), (200, 255, 200), (200, 200, 255), (255, 200, 255)]
        for i, color in enumerate(colors):
            shadow_surf = font_big.render(title, True, color)
            offset = 5 - i
            shadow_rect = shadow_surf.get_rect(center=(self.screen_width // 2 + offset, 180 + offset))
            self.screen.blit(shadow_surf, shadow_rect)
        
        self.screen.blit(title_surf, title_rect)
        
        # Subtitle
        subtitle = "🌈 Ton refuge magique personnel 🌈"
        subtitle_surf = font_small.render(subtitle, True, (255, 255, 200))
        subtitle_rect = subtitle_surf.get_rect(center=(self.screen_width // 2, 240))
        self.screen.blit(subtitle_surf, subtitle_rect)
        
        # Description
        lines = [
            "🎨 Crée un espace qui te ressemble",
            "💖 Un endroit où tu te sens bien",
            "🌟 Ton coin de paix et de bonheur"
        ]
        
        y_pos = 320
        for line in lines:
            text_surf = font_med.render(line, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=(self.screen_width // 2, y_pos))
            self.screen.blit(text_surf, text_rect)
            y_pos += 50
        
        # Instructions with pulse
        inst = "✨ Appuie sur ESPACE pour commencer ton aventure ! ✨"
        inst_surf = font_small.render(inst, True, (200, 255, 200))
        inst_rect = inst_surf.get_rect(center=(self.screen_width // 2, 520))
        
        # Pulsing effect
        pulse = math.sin(self.time / 30) * 0.3 + 0.7
        inst_surf.set_alpha(int(255 * pulse))
        self.screen.blit(inst_surf, inst_rect)
    
    def draw_choose_ambiance(self):
        """Draw ambiance selection screen."""
        font = get_emoji_font(32)
        font_title = get_emoji_font(40)
        
        # Animated title
        pulse = math.sin(self.time / 25) * 0.1 + 0.9
        title_size = int(40 * pulse)
        font_title = get_emoji_font(title_size)
        
        title_surf = font_title.render("✨ Choisis ton ambiance magique ! 🌈", True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen_width // 2, 50))
        
        # Title glow
        glow_surf = font_title.render("✨ Choisis ton ambiance magique ! 🌈", True, (255, 255, 200))
        glow_surf.set_alpha(100)
        self.screen.blit(glow_surf, title_rect)
        self.screen.blit(title_surf, title_rect)
        
        # Draw 4 quadrants
        half_w = self.screen_width // 2
        half_h = self.screen_height // 2
        
        ambiances = [
            ("🏖️ Plage Paradisiaque 🌊", (half_w // 2, half_h // 2 + 50), (135, 206, 250)),
            ("🌲 Forêt Enchantée 🦋", (half_w + half_w // 2, half_h // 2 + 50), (100, 180, 100)),
            ("🛏️ Chambre Cozy 💤", (half_w // 2, half_h + half_h // 2), (220, 200, 180)),
            ("☁️ Ciel Étoilé 🌙", (half_w + half_w // 2, half_h + half_h // 2), (150, 200, 255))
        ]
        
        for label, center, color in ambiances:
            # Draw colored area
            rect = pygame.Rect(center[0] - 200, center[1] - 100, 400, 200)
            surf = pygame.Surface((400, 200), pygame.SRCALPHA)
            surf.fill((*color, 150))
            self.screen.blit(surf, rect.topleft)
            pygame.draw.rect(self.screen, (255, 255, 255), rect, 3)
            
            # Draw label
            text_surf = font.render(label, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=center)
            self.screen.blit(text_surf, text_rect)
    
    def draw_build(self):
        """Draw build phase."""
        # Draw ambient effects
        if self.ambient_effect:
            self.ambient_effect.draw(self.screen)
        
        # Draw objects
        for obj in self.objects:
            obj.draw(self.screen)
        
        # Draw particles
        for particle in self.interaction_particles:
            particle.draw(self.screen)
        
        # Draw object palette at bottom
        palette_bg = pygame.Surface((self.screen_width, 100), pygame.SRCALPHA)
        palette_bg.fill((50, 50, 50, 200))
        self.screen.blit(palette_bg, (0, self.screen_height - 100))
        
        # Draw palette objects
        font_small = get_emoji_font(40)
        palette_x = 80
        palette_spacing = 60
        
        for i, obj_type in enumerate(self.object_palette):
            x = palette_x + i * palette_spacing
            y = self.screen_height - 60
            
            # Highlight selected
            if obj_type == self.selected_object_type:
                pygame.draw.circle(self.screen, (255, 255, 100), (x, y), 28, 3)
            
            # Draw object emoji
            obj_info = DecorObject(0, 0, obj_type).objects[obj_type]
            emoji_surf = font_small.render(obj_info['emoji'], True, (255, 255, 255))
            emoji_rect = emoji_surf.get_rect(center=(x, y))
            self.screen.blit(emoji_surf, emoji_rect)
        
        # Instructions
        font = get_emoji_font(24)
        inst_lines = [
           
        ]
        
        y_pos = 10
        for line in inst_lines:
            inst_surf = font.render(line, True, (255, 255, 255))
            inst_rect = inst_surf.get_rect(center=(self.screen_width // 2, y_pos))
            
            # Background
            bg_rect = inst_rect.inflate(20, 10)
            bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            bg_surf.fill((0, 0, 0, 150))
            self.screen.blit(bg_surf, bg_rect.topleft)
            self.screen.blit(inst_surf, inst_rect)
            y_pos += 35
        
        # Draw return button
        self.draw_return_button()
    
    def draw_interact(self):
        """Draw interact phase."""
        # Draw ambient effects
        if self.ambient_effect:
            self.ambient_effect.draw(self.screen)
        
        # Draw objects
        for obj in self.objects:
            obj.draw(self.screen)
        
        # Draw particles
        for particle in self.interaction_particles:
            particle.draw(self.screen)
        
        # Draw calm level indicator
        font = get_emoji_font(32)
        
        # Calm bar
        bar_width = 300
        bar_height = 30
        bar_x = self.screen_width // 2 - bar_width // 2
        bar_y = 30
        
        # Background
        pygame.draw.rect(self.screen, (100, 100, 100), 
                        (bar_x, bar_y, bar_width, bar_height), 
                        border_radius=15)
        
        # Fill
        fill_width = int(bar_width * (self.calm_level / 100))
        color = (100, 255, 150) if self.calm_level > 70 else (255, 200, 100) if self.calm_level > 40 else (255, 100, 100)
        
        if fill_width > 0:
            pygame.draw.rect(self.screen, color, 
                           (bar_x, bar_y, fill_width, bar_height), 
                           border_radius=15)
        
        # Label
        label = f"😌 Calme: {int(self.calm_level)}%"
        label_surf = font.render(label, True, (255, 255, 255))
        label_rect = label_surf.get_rect(center=(bar_x + bar_width // 2, bar_y + bar_height // 2))
        self.screen.blit(label_surf, label_rect)
        
        # Instructions
        font_small = get_emoji_font(24)
        instructions = [
            "✨ Clique partout pour créer de la magie apaisante 💫",
          
        ]
        
        y_pos = self.screen_height - 120
        for inst in instructions:
            inst_surf = font_small.render(inst, True, (255, 255, 255))
            inst_rect = inst_surf.get_rect(center=(self.screen_width // 2, y_pos))
            
            bg_rect = inst_rect.inflate(20, 10)
            bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            bg_surf.fill((0, 0, 0, 150))
            self.screen.blit(bg_surf, bg_rect.topleft)
            self.screen.blit(inst_surf, inst_rect)
            y_pos += 35
        
        # Draw return button
        self.draw_return_button()
    
    def draw_return_button(self):
        """Draw return to selection button."""
        # Button background
        button_color = (255, 200, 100) if self.return_button_hover else (100, 150, 255)
        button_surf = pygame.Surface((self.return_button_rect.width, self.return_button_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(button_surf, (*button_color, 220), 
                        (0, 0, self.return_button_rect.width, self.return_button_rect.height), 
                        border_radius=15)
        pygame.draw.rect(button_surf, (255, 255, 255), 
                        (0, 0, self.return_button_rect.width, self.return_button_rect.height), 
                        3, border_radius=15)
        self.screen.blit(button_surf, self.return_button_rect.topleft)
        
        # Button text
        font = get_emoji_font(24)
        text = "← Changer ambiance"
        text_surf = font.render(text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.return_button_rect.center)
        self.screen.blit(text_surf, text_rect)
    
    def draw_message(self):
        """Draw current message."""
        if self.message_timer > 0:
            font = get_emoji_font(28)
            msg_surf = font.render(self.message, True, (255, 255, 255))
            msg_rect = msg_surf.get_rect(center=(self.screen_width // 2, 100))
            
            # Background
            bg_rect = msg_rect.inflate(30, 20)
            bg_surf = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            
            # Fade out effect
            alpha = min(255, self.message_timer * 2)
            bg_surf.fill((100, 150, 255, alpha))
            
            self.screen.blit(bg_surf, bg_rect.topleft)
            
            msg_surf.set_alpha(alpha)
            self.screen.blit(msg_surf, msg_rect)
    
    def draw(self):
        """Draw everything."""
        # Background
        self.draw_gradient_background()
        
        # Draw based on phase
        if self.phase == "welcome":
            self.draw_welcome()
        elif self.phase == "choose_ambiance":
            self.draw_choose_ambiance()
        elif self.phase == "build":
            self.draw_build()
        elif self.phase == "interact":
            self.draw_interact()
        
        # Draw message overlay
        self.draw_message()
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


def main():
    """Entry point."""
    game = SafeZoneGame()
    game.run()


if __name__ == "__main__":
    main()
