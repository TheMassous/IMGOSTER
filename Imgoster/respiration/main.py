"""
La Fleur Magique des Saisons - Main Module
A calming game where children "breathe" through 4 seasonal phases to grow a magical plant.
Encourages slow, steady breathing through peaceful plant growth with interactive challenges.
"""

import pygame
import sys
import random
import math
from breath_detector import BreathDetector
from plant import Plant, Sparkle, WaterDrop, Sun, FallingRock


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


class Mascot:
    """
    A friendly mascot character that gives encouraging messages.
    Appears near the plant to provide gentle guidance.
    """
    
    def __init__(self, x, y):
        """
        Initialize the mascot.
        
        Args:
            x: X position
            y: Y position
        """
        self.x = x
        self.y = y
        self.base_y = y
        self.message = ""
        self.message_timer = 0
        self.float_offset = random.uniform(0, math.pi * 2)
        
        # Mascot type (butterfly)
        self.mascot_type = "butterfly"
        self.wing_flap = 0
        
        # Encouraging messages in French for seasonal phases
        self.messages = {
            # Spring - Printemps
            'spring_start': [
                "Inspirez et expirez… la magie arrive 🌱",
                "Doucement… la graine se réveille 🌿",
                "Souffle magique pour faire pousser 💚"
            ],
            'spring_growing': [
                "Les feuilles apparaissent ! 🌱",
                "Continue doucement 💚",
                "La pousse grandit bien ! 🌿"
            ],
            # Summer - Été
            'summer_start': [
                "C'est l'été ! Nourris ta fleur 🌞",
                "Clique sur les gouttes et bouge le soleil ☀️",
                "Bravo ! Continue comme ça 🌸"
            ],
            'summer_progress': [
                "Le bourgeon apparaît ! 🌸",
                "Magnifique ! La fleur pousse ✨",
                "Continue de nourrir ta plante 💛"
            ],
            # Autumn - Automne
            'autumn_start': [
                "L'automne arrive… attrape les étoiles ! 🍂",
                "Le fruit magique se prépare ✨",
                "Souffle doucement et attrape les étoiles 🌟"
            ],
            'autumn_progress': [
                "Le fruit grandit ! 🍎",
                "Parfait ! Continue ✨",
                "Les étoiles nourrissent le fruit 🌟"
            ],
            # Winter - Hiver
            'winter_start': [
                "C'est l'hiver ! Dernier souffle magique ❄️",
                "Maintiens ton souffle pour la floraison ✨",
                "La fleur va s'ouvrir complètement ! 🌸"
            ],
            'winter_complete': [
                "Félicitations ! Ta fleur magique est prête 🌟",
                "Magnifique ! Merci pour ton souffle calme 💛",
                "Bravo ! Tu as traversé toutes les saisons ! 🌈✨"
            ],
        }
        
        self.last_message_time = 0
        self.min_message_interval = 4.0  # At least 4 seconds between messages
    
    def show_message(self, message_type):
        """
        Show an encouraging message.
        
        Args:
            message_type: Type of message ('start', 'growing', 'calm', 'flower', 'complete')
        """
        import time
        current_time = time.time()
        
        # Don't spam messages (except for completion)
        if message_type != 'complete':
            if current_time - self.last_message_time < self.min_message_interval:
                return
        
        if message_type in self.messages:
            self.message = random.choice(self.messages[message_type])
            self.message_timer = 4.0  # Show for 4 seconds
            self.last_message_time = current_time
    
    def update(self, dt):
        """
        Update mascot animation.
        
        Args:
            dt: Delta time
        """
        # Gentle floating motion
        time_offset = pygame.time.get_ticks() / 1000.0 + self.float_offset
        self.y = self.base_y + math.sin(time_offset * 1.5) * 20
        
        # Wing flapping
        self.wing_flap = math.sin(time_offset * 8) * 0.3  # Fast flapping
        
        # Update message timer
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ""
    
    def draw(self, screen):
        """
        Draw the mascot (butterfly).
        
        Args:
            screen: Pygame surface to draw on
        """
        # Body
        body_color = (100, 80, 150)
        pygame.draw.ellipse(screen, body_color,
                          pygame.Rect(self.x - 5, self.y - 15, 10, 30))
        
        # Head
        pygame.draw.circle(screen, body_color, (int(self.x), int(self.y - 15)), 8)
        
        # Eyes
        eye_color = (255, 255, 255)
        pygame.draw.circle(screen, eye_color, (int(self.x - 3), int(self.y - 16)), 3)
        pygame.draw.circle(screen, eye_color, (int(self.x + 3), int(self.y - 16)), 3)
        pygame.draw.circle(screen, (50, 50, 50), (int(self.x - 3), int(self.y - 16)), 2)
        pygame.draw.circle(screen, (50, 50, 50), (int(self.x + 3), int(self.y - 16)), 2)
        
        # Wings (flapping animation)
        wing_colors = [
            (255, 150, 200),  # Pink
            (200, 150, 255),  # Purple
        ]
        
        # Left wing
        left_wing_offset = -25 - self.wing_flap * 15
        self._draw_wing(screen, self.x + left_wing_offset, self.y, wing_colors[0])
        
        # Right wing
        right_wing_offset = 25 + self.wing_flap * 15
        self._draw_wing(screen, self.x + right_wing_offset, self.y, wing_colors[1])
        
        # Message drawing removed - no speech bubble
    
    def _draw_wing(self, screen, x, y, color):
        """
        Draw a single butterfly wing.
        
        Args:
            screen: Pygame surface
            x, y: Position
            color: Wing color
        """
        # Wing as two overlapping circles
        pygame.draw.circle(screen, color, (int(x), int(y - 10)), 15)
        pygame.draw.circle(screen, color, (int(x), int(y + 5)), 12)
        
        # Wing outline
        pygame.draw.circle(screen, (255, 255, 255), (int(x), int(y - 10)), 15, 2)
        pygame.draw.circle(screen, (255, 255, 255), (int(x), int(y + 5)), 12, 2)
    
    def _draw_message(self, screen):
        """
        Draw the mascot's message in a speech bubble.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Use a font that supports emojis
        font = get_emoji_font(32)
        text_surface = font.render(self.message, True, (80, 80, 80))
        
        # Speech bubble background
        padding = 15
        bubble_width = text_surface.get_width() + padding * 2
        bubble_height = text_surface.get_height() + padding * 2
        bubble_x = self.x - bubble_width // 2
        bubble_y = self.y - 70
        
        # Draw bubble (rounded rectangle)
        bubble_rect = pygame.Rect(bubble_x, bubble_y, bubble_width, bubble_height)
        pygame.draw.rect(screen, (255, 255, 255), bubble_rect, border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200), bubble_rect, 2, border_radius=15)
        
        # Draw text
        text_x = bubble_x + padding
        text_y = bubble_y + padding
        screen.blit(text_surface, (text_x, text_y))


class MagicFlowerGame:
    """
    A friendly cloud character that gives encouraging messages.
    Appears occasionally to provide gentle guidance.
    """
    
    def __init__(self, x, y):
        """
        Initialize the cloud character.
        
        Args:
            x: X position
            y: Y position
        """
        self.x = x
        self.y = y
        self.base_y = y
        self.message = ""
        self.message_timer = 0
        self.float_offset = random.uniform(0, math.pi * 2)
        
        # Encouraging messages for different situations
        self.messages = {
            'start': ["Take a deep breath 🎈", "Blow gently 💨", "Nice and slow 🌈"],
            'calm': ["Beautiful! 💛", "So calm! ✨", "Perfect breathing! 🌟"],
            'good': ["Great job! 🎈", "Keep going! 💚", "You're doing amazing! 🌈"],
            'idle': ["Ready when you are 💙", "Take your time 🌸"],
        }
        
        self.last_message_time = 0
        self.min_message_interval = 5.0  # At least 5 seconds between messages
    
    def show_message(self, message_type):
        """
        Show an encouraging message.
        
        Args:
            message_type: Type of message ('start', 'calm', 'good', 'idle')
        """
        import time
        current_time = time.time()
        
        # Don't spam messages
        if current_time - self.last_message_time < self.min_message_interval:
            return
        
        if message_type in self.messages:
            self.message = random.choice(self.messages[message_type])
            self.message_timer = 3.0  # Show for 3 seconds
            self.last_message_time = current_time
    
    def update(self, dt):
        """
        Update cloud animation.
        
        Args:
            dt: Delta time
        """
        # Gentle floating motion
        time_offset = pygame.time.get_ticks() / 1000.0 + self.float_offset
        self.y = self.base_y + math.sin(time_offset * 0.7) * 15
        
        # Update message timer
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ""
    
    def draw(self, screen):
        """
        Draw the cloud character.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Cloud color (soft white)
        cloud_color = (255, 255, 255)
        
        # Draw cloud as overlapping circles
        cloud_circles = [
            (self.x - 30, self.y, 25),
            (self.x, self.y - 10, 30),
            (self.x + 30, self.y, 25),
            (self.x + 15, self.y + 10, 20),
            (self.x - 15, self.y + 10, 20),
        ]
        
        for cx, cy, radius in cloud_circles:
            pygame.draw.circle(screen, cloud_color, (int(cx), int(cy)), radius)
        
        # Draw face
        face_color = (100, 100, 100)
        
        # Eyes
        pygame.draw.circle(screen, face_color, (int(self.x - 12), int(self.y - 5)), 3)
        pygame.draw.circle(screen, face_color, (int(self.x + 12), int(self.y - 5)), 3)
        
        # Smile
        smile_points = [
            (self.x - 10, self.y + 5),
            (self.x, self.y + 12),
            (self.x + 10, self.y + 5),
        ]
        pygame.draw.lines(screen, face_color, False, 
                         [(int(p[0]), int(p[1])) for p in smile_points], 2)
        
        # Draw message if active
        if self.message:
            self._draw_message(screen)
    
    def _draw_message(self, screen):
        """
        Draw the character's message in a speech bubble.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Use a font that supports emojis
        font = get_emoji_font(36)
        text_surface = font.render(self.message, True, (80, 80, 80))
        
        # Speech bubble background
        padding = 20
        bubble_width = text_surface.get_width() + padding * 2
        bubble_height = text_surface.get_height() + padding * 2
        bubble_x = self.x - bubble_width // 2
        bubble_y = self.y - 80
        
        # Draw bubble (rounded rectangle)
        bubble_rect = pygame.Rect(bubble_x, bubble_y, bubble_width, bubble_height)
        pygame.draw.rect(screen, (255, 255, 255), bubble_rect, border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200), bubble_rect, 2, border_radius=15)
        
        # Draw text
        text_x = bubble_x + padding
        text_y = bubble_y + padding
        screen.blit(text_surface, (text_x, text_y))


class SeasonalFlowerGame:
    """
    Main game class with 4 seasonal phases.
    """
    
    # Season constants
    SPRING = 0  # Faire pousser la graine
    SUMMER = 1  # Nourrir la fleur
    AUTUMN = 2  # Préparer le fruit magique
    WINTER = 3  # Bouquet final
    
    def __init__(self):
        """Initialize the game."""
        pygame.init()
        
        # Screen setup
        self.screen_width = 1024
        self.screen_height = 768
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("🌸 La Fleur Magique des Saisons 🌸")
        
        # Clock
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # Current season
        self.current_season = self.SPRING
        self.season_progress = 0.0  # 0.0 to 1.0 per season
        
        # Breath detection
        self.breath_detector = BreathDetector()
        
        # Plant
        plant_x = self.screen_width // 2
        plant_y = self.screen_height - 100
        self.plant = Plant(plant_x, plant_y)
        
        # Mascot
        self.mascot = Mascot(self.screen_width - 150, 150)
        
        # Sparkles and effects
        self.sparkles = []
        self.ground_flowers = []  # Spring: flowers appear on ground
        
        # Summer phase objects
        self.water_drops = []
        self.sun = Sun(150, 150)
        self.water_collected = 0
        self.sun_time_over_plant = 0
        
        # Autumn phase objects
        self.falling_rocks = []
        self.rocks_collected = 0
        self.rock_spawn_timer = 0
        
        # Winter phase
        self.final_breath_time = 0
        
        # Breath balance system (for Spring and Winter)
        self.breath_intensity_history = []  # Track breathing intensity
        self.last_breath_time = 0
        self.broken_leaves = 0
        self.breath_warning = False
        self.breath_warning_timer = 0
        
        # Game state
        self.running = True
        self.game_completed = False
        self.show_celebration_screen = False
        
        # Message timing
        self.last_message_time = 0
        self.season_just_changed = False
        
    def _get_season_colors(self):
        """Get background colors based on current season."""
        if self.current_season == self.SPRING:
            return {
                'sky_top': (180, 220, 255),      # Light blue
                'sky_bottom': (220, 240, 255),   # Very light blue
                'grass': (120, 200, 120),        # Fresh green
            }
        elif self.current_season == self.SUMMER:
            return {
                'sky_top': (135, 206, 250),      # Sky blue
                'sky_bottom': (255, 250, 200),   # Warm yellow
                'grass': (100, 180, 100),        # Dark green
            }
        elif self.current_season == self.AUTUMN:
            return {
                'sky_top': (200, 180, 150),      # Warm beige
                'sky_bottom': (255, 220, 180),   # Warm orange
                'grass': (180, 150, 100),        # Golden brown
            }
        else:  # WINTER
            return {
                'sky_top': (200, 220, 240),      # Pale blue
                'sky_bottom': (240, 245, 255),   # Almost white
                'grass': (200, 220, 200),        # Pale green
            }
    
    def _draw_gradient_background(self):
        """Draw seasonal gradient background."""
        colors = self._get_season_colors()
        
        # Sky gradient
        for y in range(self.screen_height - 150):
            ratio = y / (self.screen_height - 150)
            r = int(colors['sky_top'][0] * (1 - ratio) + colors['sky_bottom'][0] * ratio)
            g = int(colors['sky_top'][1] * (1 - ratio) + colors['sky_bottom'][1] * ratio)
            b = int(colors['sky_top'][2] * (1 - ratio) + colors['sky_bottom'][2] * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.screen_width, y))
        
        # Grass
        grass_rect = pygame.Rect(0, self.screen_height - 150, self.screen_width, 150)
        pygame.draw.rect(self.screen, colors['grass'], grass_rect)
        
        # Grass details
        detail_color = tuple(max(0, c - 20) for c in colors['grass'])
        for i in range(0, self.screen_width, 30):
            y_offset = random.randint(-5, 5)
            pygame.draw.line(self.screen, detail_color,
                           (i, self.screen_height - 150 + y_offset),
                           (i, self.screen_height - 130 + y_offset), 2)
    
    def _draw_season_decorations(self):
        """Draw decorations specific to current season."""
        if self.current_season == self.SPRING:
            # Small flowers on ground with stems
            for flower in self.ground_flowers:
                x, y, color = flower
                # Stem
                pygame.draw.line(self.screen, (100, 180, 100),
                               (int(x), int(y)), (int(x), int(y + 10)), 2)
                # Flower petals (bigger and cuter)
                for i in range(4):
                    angle = (i / 4) * math.pi * 2
                    px = x + math.cos(angle) * 6
                    py = y + math.sin(angle) * 6
                    pygame.draw.circle(self.screen, color, (int(px), int(py)), 6)
                # Center
                pygame.draw.circle(self.screen, (255, 255, 100), (int(x), int(y)), 4)
        
        elif self.current_season == self.SUMMER:
            # Clouds with cute faces
            time_offset = pygame.time.get_ticks() / 15000.0
            for i in range(3):
                y = 100 + i * 120
                x = ((i * 250 + time_offset * 30) % (self.screen_width + 200)) - 100
                # Cloud body
                for offset in [-25, -10, 10, 25]:
                    pygame.draw.circle(self.screen, (255, 255, 255), 
                                     (int(x + offset), int(y)), 20)
                # Cute face
                pygame.draw.circle(self.screen, (100, 100, 100), (int(x - 8), int(y - 5)), 2)
                pygame.draw.circle(self.screen, (100, 100, 100), (int(x + 8), int(y - 5)), 2)
                pygame.draw.arc(self.screen, (100, 100, 100),
                              pygame.Rect(x - 10, y, 20, 12), 3.5, 5.9, 2)
        
        elif self.current_season == self.AUTUMN:
            # Falling leaves
            time_offset = pygame.time.get_ticks() / 1000.0
            for i in range(5):
                x = (i * 200 + time_offset * 20) % self.screen_width
                y = (time_offset * 30 + i * 100) % self.screen_height
                leaf_color = random.choice([(255, 200, 100), (255, 150, 50), (200, 100, 50)])
                # Simple leaf shape
                points = [
                    (x, y),
                    (x + 8, y + 4),
                    (x + 4, y + 12),
                    (x - 4, y + 8)
                ]
                pygame.draw.polygon(self.screen, leaf_color, points)
        
        else:  # WINTER
            # Snowflakes
            time_offset = pygame.time.get_ticks() / 1000.0
            for i in range(8):
                x = (i * 120 + math.sin(time_offset + i) * 20) % self.screen_width
                y = (time_offset * 40 + i * 90) % self.screen_height
                # Draw snowflake
                size = 6
                pygame.draw.line(self.screen, (255, 255, 255), 
                               (x - size, y), (x + size, y), 2)
                pygame.draw.line(self.screen, (255, 255, 255), 
                               (x, y - size), (x, y + size), 2)
                pygame.draw.line(self.screen, (255, 255, 255),
                               (x - size*0.7, y - size*0.7), 
                               (x + size*0.7, y + size*0.7), 2)
    
    def _spawn_sparkles(self):
        """Spawn sparkles around the plant."""
        plant_top_y = self.plant.y - self.plant.height
        for _ in range(random.randint(1, 3)):
            sparkle = Sparkle(self.plant.x, plant_top_y)
            self.sparkles.append(sparkle)
    
    def _spawn_warning_sparkles(self):
        """Spawn red warning sparkles when breathing too hard."""
        plant_top_y = self.plant.y - self.plant.height
        sparkle = Sparkle(self.plant.x, plant_top_y)
        sparkle.color = (255, 50, 50)  # Red warning color
        self.sparkles.append(sparkle)
    
    def _update_spring(self, breath_info, dt):
        """Update Spring phase logic."""
        # Check breath balance
        if breath_info['is_breathing']:
            # Add current intensity to history
            self.breath_intensity_history.append(breath_info['strength'])
            if len(self.breath_intensity_history) > 10:
                self.breath_intensity_history.pop(0)
            
            # Check if breathing is too strong or irregular
            if len(self.breath_intensity_history) >= 3:
                avg_intensity = sum(self.breath_intensity_history) / len(self.breath_intensity_history)
                variation = max(self.breath_intensity_history) - min(self.breath_intensity_history)
                
                # Too strong or too irregular = break leaves!
                if avg_intensity > 0.8 or variation > 0.6:
                    if random.random() < 0.15:  # 15% chance per frame
                        self.broken_leaves += 1
                        self.breath_warning = True
                        self.breath_warning_timer = 2.0
                        # Reduce plant growth
                        if self.plant.growth_progress > 0.1:
                            self.plant.growth_progress -= 0.05
                        # Spawn red warning sparkles
                        for _ in range(3):
                            self._spawn_warning_sparkles()
        
        # Update warning timer
        if self.breath_warning_timer > 0:
            self.breath_warning_timer -= dt
            if self.breath_warning_timer <= 0:
                self.breath_warning = False
        
        # Plant grows with breathing (only if balanced)
        if breath_info['is_breathing'] and not self.breath_warning:
            self.plant.update(breath_info['strength'], dt, breath_info['is_calm'])
        
        # Spawn ground flowers if breathing is calm
        if breath_info['is_calm'] and random.random() < 0.05:
            x = random.randint(100, self.screen_width - 100)
            y = self.screen_height - random.randint(120, 140)
            color = random.choice([(255, 200, 220), (255, 220, 180), (200, 220, 255)])
            self.ground_flowers.append((x, y, color))
        
        # Progress when plant reaches small stage
        self.season_progress = min(1.0, self.plant.growth_progress * 2)  # Advance at 50% growth
        
        if self.season_progress >= 1.0 and not self.season_just_changed:
            self.current_season = self.SUMMER
            self.season_just_changed = True
            self.mascot.show_message('summer_start')
            self.season_progress = 0.0
            # Reset breath tracking for next phase
            self.breath_intensity_history = []
            self.broken_leaves = 0
    
    def _update_summer(self, breath_info, dt, mouse_pos, mouse_pressed, mouse_clicked):
        """Update Summer phase logic."""
        # Continue growing
        self.plant.update(breath_info['strength'] * 0.5, dt, breath_info['is_calm'])
        
        # Spawn water drops
        if len(self.water_drops) < 3 and random.random() < 0.02:
            self.water_drops.append(WaterDrop(self.screen_width, self.screen_height))
        
        # Update water drops
        self.water_drops = [drop for drop in self.water_drops if drop.update(dt)]
        
        # Check water drop clicks
        if mouse_clicked:
            for drop in self.water_drops:
                if drop.is_clicked(mouse_pos):
                    drop.collected = True
                    self.water_collected += 1
                    self._spawn_sparkles()
        
        # Update sun
        self.sun.update(dt, mouse_pos, mouse_pressed)
        if self.sun.is_over_plant(self.plant.x, self.plant.y - self.plant.height / 2):
            self.sun_time_over_plant += dt
        
        # Progress: collect 5 drops and have sun over plant for 3 seconds total
        if self.water_collected >= 5 and self.sun_time_over_plant >= 3:
            self.season_progress = 1.0
        else:
            self.season_progress = (self.water_collected / 5) * 0.7 + (min(3, self.sun_time_over_plant) / 3) * 0.3
        
        if self.season_progress >= 1.0 and not self.season_just_changed:
            self.current_season = self.AUTUMN
            self.season_just_changed = True
            self.mascot.show_message('autumn_start')
            self.season_progress = 0.0
    
    def _update_autumn(self, breath_info, dt, mouse_pos, mouse_clicked):
        """Update Autumn phase logic."""
        # Continue growing slowly
        self.plant.update(breath_info['strength'] * 0.3, dt, breath_info['is_calm'])
        
        # Spawn falling rocks
        self.rock_spawn_timer += dt
        if self.rock_spawn_timer >= 1.5 and len(self.falling_rocks) < 2:
            self.falling_rocks.append(FallingRock(self.screen_width))
            self.rock_spawn_timer = 0
        
        # Update falling rocks
        self.falling_rocks = [rock for rock in self.falling_rocks if rock.update(dt, self.screen_height)]
        
        # Check rock clicks
        if mouse_clicked:
            for rock in self.falling_rocks:
                if rock.is_clicked(mouse_pos):
                    rock.collected = True
                    self.rocks_collected += 1
                    self._spawn_sparkles()
        
        # Progress: collect 8 rocks while breathing
        self.season_progress = min(1.0, self.rocks_collected / 8)
        
        if self.season_progress >= 1.0 and not self.season_just_changed:
            self.current_season = self.WINTER
            self.season_just_changed = True
            self.mascot.show_message('winter_start')
            self.season_progress = 0.0
            self.final_breath_time = 0
    
    def _update_winter(self, breath_info, dt):
        """Update Winter phase logic."""
        # Grow to full flower with sustained breath
        if breath_info['is_breathing']:
            self.final_breath_time += dt
            self.plant.update(0.8, dt, True)  # Strong growth
        
        # Progress: sustain breath for 5 seconds
        self.season_progress = min(1.0, self.final_breath_time / 5)
        
        if self.season_progress >= 1.0 and not self.game_completed:
            self.game_completed = True
            self.show_celebration_screen = True
            self.mascot.show_message('winter_complete')
            # Celebration sparkles
            for _ in range(40):
                self._spawn_sparkles()
    
    def run(self):
        """Main game loop."""
        print("\n" + "="*60)
        print("🌸 LA FLEUR MAGIQUE DES SAISONS 🌸")
        print("="*60)
        print("Bienvenue ! Fais grandir ta fleur magique a travers les 4 saisons.")
        print("\n📖 COMMENT JOUER - 4 ETAPES SIMPLES :\n")
        print("  🌱 ETAPE 1 - PRINTEMPS:")
        print("     → Souffle doucement dans le micro (ou maintiens ESPACE)")
        print("     → ATTENTION: Souffle equilibre ! Trop fort = feuilles cassees")
        print("     → Objectif: 10 feuilles\n")
        print("  ☀️  ETAPE 2 - ETE:")
        print("     → Clique sur les gouttes d'eau bleues")
        print("     → Puis deplace le soleil vers la plante")
        print("     → Objectif: 5 gouttes collectees\n")
        print("  🍂 ETAPE 3 - AUTOMNE:")
        print("     → Clique vite sur les rochers magiques qui tombent!")
        print("     → Ils font grandir la plante")
        print("     → Objectif: 8 rochers attrapes\n")
        print("  ❄️  ETAPE 4 - HIVER:")
        print("     → Grand souffle final equilibre!")
        print("     → Souffle pour faire apparaitre la fleur magique")
        print("     → La belle fleur arc-en-ciel apparait!\n")
        print("💡 ASTUCE: Regarde la boite en haut a droite pour voir ta progression!\n")
        print("="*60 + "\n")
        
        self.mascot.show_message('spring_start')
        
        # Main game loop
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            
            # Get mouse state
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()[0]
            mouse_clicked = False
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    elif event.key == pygame.K_r and self.game_completed:
                        self.__init__()  # Restart
                        return self.run()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_clicked = True
                    # Click to dismiss celebration screen
                    if self.show_celebration_screen:
                        self.show_celebration_screen = False
            
            # Check input
            keys = pygame.key.get_pressed()
            is_input_held = keys[pygame.K_SPACE] or mouse_pressed
            
            # Update breath detector
            breath_info = self.breath_detector.update(is_input_held)
            
            # Reset season change flag
            if self.season_just_changed:
                import time
                if time.time() - self.last_message_time > 2:
                    self.season_just_changed = False
                    self.last_message_time = time.time()
            
            # Update based on current season
            if not self.game_completed:
                if self.current_season == self.SPRING:
                    self._update_spring(breath_info, dt)
                elif self.current_season == self.SUMMER:
                    self._update_summer(breath_info, dt, mouse_pos, mouse_pressed, mouse_clicked)
                elif self.current_season == self.AUTUMN:
                    self._update_autumn(breath_info, dt, mouse_pos, mouse_clicked)
                elif self.current_season == self.WINTER:
                    self._update_winter(breath_info, dt)
            
            # Update sparkles
            self.sparkles = [s for s in self.sparkles if s.update(dt)]
            
            # Spawn sparkles while breathing
            if breath_info['is_breathing'] and not self.game_completed:
                if random.random() < 0.1:
                    self._spawn_sparkles()
            
            # Update mascot
            self.mascot.update(dt)
            
            # Drawing
            self._draw_gradient_background()
            self._draw_season_decorations()
            
            # Draw sparkles
            for sparkle in self.sparkles:
                sparkle.draw(self.screen)
            
            # Draw seasonal interactive objects
            if self.current_season == self.SUMMER:
                self.sun.draw(self.screen)
                for drop in self.water_drops:
                    drop.draw(self.screen)
            elif self.current_season == self.AUTUMN:
                for rock in self.falling_rocks:
                    rock.draw(self.screen)
            
            # Draw plant
            self.plant.draw(self.screen)
            
            # Draw mascot
            self.mascot.draw(self.screen)
            
            # Draw UI
            self._draw_ui()
            
            # Draw celebration screen on top if game completed
            if self.show_celebration_screen:
                self._draw_celebration_screen()
            
            pygame.display.flip()
        
        self.cleanup()
    
    def _draw_objective_box(self, font_small):
        """Draw a visual objective box showing clear goals for each season."""
        objectives = [
            {"icon": "Feuilles", "text": "Fais grandir 10 feuilles !", "target": 10, "current": int(self.season_progress * 10), "color": (100, 220, 100)},
            {"icon": "Gouttes", "text": "Collecte 5 gouttes d'eau !", "target": 5, "current": 5 - len(self.water_drops), "color": (100, 200, 255)},
            {"icon": "Rochers", "text": "Attrape 8 rochers magiques !", "target": 8, "current": self.rocks_collected, "color": (150, 100, 80)},
            {"icon": "Fleur", "text": "Fais fleurir la plante !", "target": 1, "current": 1 if self.season_progress >= 1.0 else 0, "color": (255, 150, 200)}
        ]
        
        obj = objectives[self.current_season]
        
        # Box position (top right)
        box_width = 300
        box_height = 110
        box_x = self.screen_width - box_width - 20
        box_y = 20
        
        # Background box with rainbow border
        border_colors = [(255, 100, 150), (100, 200, 255), (255, 200, 100), (150, 255, 150)]
        border_color = border_colors[self.current_season]
        
        pygame.draw.rect(self.screen, (255, 255, 255), 
                        (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, border_color,
                        (box_x, box_y, box_width, box_height), 5, border_radius=15)
        
        # Icon circle background
        pygame.draw.circle(self.screen, obj["color"], (box_x + 40, box_y + 35), 30)
        pygame.draw.circle(self.screen, (255, 255, 255), (box_x + 40, box_y + 35), 30, 3)
        
        # Icon text
        font_icon = get_emoji_font(20)
        icon_lines = obj["icon"].split()
        if len(icon_lines) == 1:
            icon_surface = font_icon.render(obj["icon"], True, (255, 255, 255))
            self.screen.blit(icon_surface, (box_x + 40 - icon_surface.get_width() // 2, 
                                           box_y + 35 - icon_surface.get_height() // 2))
        else:
            for i, line in enumerate(icon_lines):
                icon_surface = font_icon.render(line, True, (255, 255, 255))
                self.screen.blit(icon_surface, (box_x + 40 - icon_surface.get_width() // 2, 
                                               box_y + 25 + i * 15 - icon_surface.get_height() // 2))
        
        # Text
        font_objective = get_emoji_font(26)
        text_surface = font_objective.render(obj["text"], True, (80, 80, 80))
        self.screen.blit(text_surface, (box_x + 85, box_y + 20))
        
        # Progress indicator with cute icons
        progress_y = box_y + 70
        icon_size = 22
        spacing = 28
        
        # Limit displayed icons to fit
        max_display = min(obj["target"], 9)
        for i in range(max_display):
            icon_x = box_x + 20 + i * spacing
            if i < obj["current"]:
                # Filled icon (completed)
                pygame.draw.circle(self.screen, border_color, 
                                 (icon_x + icon_size // 2, progress_y + icon_size // 2), 
                                 icon_size // 2)
                pygame.draw.circle(self.screen, (255, 255, 255), 
                                 (icon_x + icon_size // 2, progress_y + icon_size // 2), 
                                 icon_size // 2 - 3)
                # Check mark using font
                font_check = get_emoji_font(18)
                check = font_check.render("V", True, border_color)
                self.screen.blit(check, (icon_x + 6, progress_y + 3))
            else:
                # Empty icon (to do)
                pygame.draw.circle(self.screen, (200, 200, 200), 
                                 (icon_x + icon_size // 2, progress_y + icon_size // 2), 
                                 icon_size // 2)
                pygame.draw.circle(self.screen, (230, 230, 230), 
                                 (icon_x + icon_size // 2, progress_y + icon_size // 2), 
                                 icon_size // 2 - 3)

    def _draw_season_bar(self):
        """Draw season indicator showing current season only."""
        font = get_emoji_font(36)
        
        # Season definitions
        seasons = [
            ("🌱 Printemps", (100, 220, 100)),
            ("☀️ Été", (255, 200, 50)),
            ("🍂 Automne", (255, 150, 50)),
            ("❄️ Hiver", (150, 200, 255))
        ]
        
        # Get current season info
        season_name, color = seasons[self.current_season]
        
        # Bar dimensions
        bar_width = 400
        bar_height = 60
        bar_x = (self.screen.get_width() - bar_width) // 2
        bar_y = 15
        
        # Draw background with transparency
        season_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        s = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        s.fill((*color, 120))
        self.screen.blit(s, (bar_x, bar_y))
        
        # Draw border
        pygame.draw.rect(self.screen, color, season_rect, 3)
        
        # Draw season name centered
        text_surf = font.render(season_name, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=(bar_x + bar_width // 2, bar_y + bar_height // 2))
        self.screen.blit(text_surf, text_rect)

    def _draw_ui(self):
        """Draw user interface elements."""
        font_big = get_emoji_font(48)
        font = get_emoji_font(32)
        font_small = get_emoji_font(24)
        
        # Season colors for other UI elements
        season_colors = [
            (100, 220, 100),   # Spring green
            (255, 200, 50),    # Summer yellow
            (255, 150, 50),    # Autumn orange
            (150, 200, 255)    # Winter blue
        ]
        
        # Draw objective box with visual goal
        self._draw_objective_box(font_small)
        
        # Season navigation bar (NEW)
        self._draw_season_bar()
        
        # Breath warning (Spring and Winter)
        if self.breath_warning and (self.current_season == self.SPRING or self.current_season == self.WINTER):
            warning_font = get_emoji_font(36)
            warning_text = "⚠️ ATTENTION ! Souffle trop fort ! Les feuilles cassent ! ⚠️"
            warning_surface = warning_font.render(warning_text, True, (255, 255, 255))
            warning_rect = warning_surface.get_rect(center=(self.screen_width // 2, 150))
            
            # Red pulsing background
            pulse = abs(math.sin(pygame.time.get_ticks() / 200)) * 0.5 + 0.5
            bg_rect = warning_rect.inflate(30, 20)
            pygame.draw.rect(self.screen, (255, int(50 * pulse), int(50 * pulse)), bg_rect, border_radius=15)
            pygame.draw.rect(self.screen, (255, 255, 255), bg_rect, 3, border_radius=15)
            self.screen.blit(warning_surface, warning_rect)
        
        # Season progress bar (bigger and more colorful)
        bar_width = 400
        bar_height = 30
        bar_x = self.screen_width // 2 - bar_width // 2
        bar_y = 85
        
        # Background with stars pattern
        pygame.draw.rect(self.screen, (250, 250, 250), 
                        (bar_x, bar_y, bar_width, bar_height), border_radius=15)
        
        # Progress fill with gradient effect
        fill_width = int(bar_width * self.season_progress)
        if fill_width > 0:
            colors = [(100, 220, 100), (255, 200, 50), (255, 150, 50), (150, 200, 255)]
            color = colors[self.current_season]
            pygame.draw.rect(self.screen, color,
                           (bar_x, bar_y, fill_width, bar_height), border_radius=15)
            # Add sparkle on progress
            if self.season_progress < 1.0:
                sparkle_x = bar_x + fill_width
                pygame.draw.circle(self.screen, (255, 255, 255), (sparkle_x, bar_y + bar_height // 2), 8)
                pygame.draw.circle(self.screen, (255, 255, 200), (sparkle_x, bar_y + bar_height // 2), 4)
        
        # Border (thicker and colorful)
        pygame.draw.rect(self.screen, season_colors[self.current_season],
                        (bar_x, bar_y, bar_width, bar_height), 4, border_radius=15)
        
        # Progress percentage text
        progress_text = f"{int(self.season_progress * 100)}%"
        progress_surface = font_small.render(progress_text, True, (80, 80, 80))
        progress_rect = progress_surface.get_rect(center=(self.screen_width // 2, bar_y + bar_height // 2))
        self.screen.blit(progress_surface, progress_rect)
        
        # Instructions at bottom in colorful bubble
        if not self.game_completed:
            if self.current_season == self.SPRING:
                instruction = "🌱 ETAPE 1: Souffle doucement et régulièrement ! Attention : trop fort casse les feuilles ! 🌱"
            elif self.current_season == self.SUMMER:
                instruction = "☀️ ETAPE 2: Clique sur les gouttes 💧 puis déplace le soleil vers la plante ! ☀️"
            elif self.current_season == self.AUTUMN:
                instruction = "🍂 ETAPE 3: Clique vite sur les rochers magiques qui tombent du ciel ! 🪨"
            else:
                instruction = "❄️ ETAPE 4: Grand souffle final pour la floraison ! Souffle bien équilibré ! ✨"
        else:
            instruction = "🎉 FELICITATIONS ! Clique n'importe où pour voir ta récompense ! 🎉"
        
        text_surface = font.render(instruction, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(self.screen_width // 2, 
                                                   self.screen_height - 40))
        bg_rect = text_rect.inflate(40, 20)
        
        # Colorful background bubble
        if not self.game_completed:
            bubble_color = season_colors[self.current_season]
        else:
            bubble_color = (255, 100, 200)  # Pink for completion
        
        pygame.draw.rect(self.screen, bubble_color, bg_rect, border_radius=20)
        pygame.draw.rect(self.screen, (255, 255, 255), bg_rect, 4, border_radius=20)
        self.screen.blit(text_surface, text_rect)
    
    def _draw_celebration_screen(self):
        """Draw an interactive celebration screen when game is completed."""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill((50, 20, 80))  # Dark purple
        self.screen.blit(overlay, (0, 0))
        
        # Animated confetti particles
        time = pygame.time.get_ticks() / 1000.0
        for i in range(30):
            x = (self.screen_width // 2 + math.sin(time * 2 + i) * 300) % self.screen_width
            y = (time * 150 + i * 50) % self.screen_height
            size = 8 + (i % 3) * 4
            colors = [(255, 100, 150), (100, 200, 255), (255, 220, 100), (150, 255, 150), (255, 150, 255)]
            color = colors[i % len(colors)]
            pygame.draw.circle(self.screen, color, (int(x), int(y)), size)
        
        # Main celebration box
        box_width = 700
        box_height = 400
        box_x = self.screen_width // 2 - box_width // 2
        box_y = self.screen_height // 2 - box_height // 2
        
        # Rainbow border (animated)
        for i in range(8):
            border_colors = [
                (255, 100, 150), (255, 150, 100), (255, 220, 100),
                (150, 255, 150), (100, 200, 255), (150, 100, 255),
                (255, 100, 255), (255, 150, 200)
            ]
            offset = int(math.sin(time * 3 + i * 0.5) * 3)
            color_idx = (i + int(time * 2)) % len(border_colors)
            pygame.draw.rect(self.screen, border_colors[color_idx],
                           (box_x - i*2 + offset, box_y - i*2 + offset, 
                            box_width + i*4, box_height + i*4), 3, border_radius=30)
        
        # White background
        pygame.draw.rect(self.screen, (255, 255, 255), 
                        (box_x, box_y, box_width, box_height), border_radius=25)
        
        # Title with rainbow effect
        font_huge = get_emoji_font(80)
        title_text = "FELICITATIONS !"
        for i, char in enumerate(title_text):
            colors = [(255, 100, 150), (255, 200, 100), (100, 255, 150), 
                     (100, 200, 255), (200, 100, 255), (255, 100, 200)]
            color = colors[(i + int(time * 5)) % len(colors)]
            y_offset = math.sin(time * 4 + i * 0.3) * 10
            char_surface = font_huge.render(char, True, color)
            char_x = box_x + 50 + i * 45
            char_y = box_y + 40 + y_offset
            self.screen.blit(char_surface, (char_x, char_y))
        
        # Stars around title
        for i in range(12):
            angle = (i / 12) * math.pi * 2 + time * 2
            star_x = self.screen_width // 2 + math.cos(angle) * 250
            star_y = box_y + 80 + math.sin(angle) * 40
            star_size = 15 + math.sin(time * 3 + i) * 5
            # Draw star
            points = []
            for j in range(5):
                outer_angle = (j / 5) * math.pi * 2 - math.pi / 2 + time
                outer_x = star_x + math.cos(outer_angle) * star_size
                outer_y = star_y + math.sin(outer_angle) * star_size
                points.append((int(outer_x), int(outer_y)))
                inner_angle = ((j + 0.5) / 5) * math.pi * 2 - math.pi / 2 + time
                inner_x = star_x + math.cos(inner_angle) * (star_size * 0.4)
                inner_y = star_y + math.sin(inner_angle) * (star_size * 0.4)
                points.append((int(inner_x), int(inner_y)))
            pygame.draw.polygon(self.screen, (255, 230, 100), points)
        
        # Success message
        font_large = get_emoji_font(40)
        messages = [
            "Tu as complete les 4 saisons !",
            "Ta fleur magique est magnifique !",
            "Tu es un vrai champion de la respiration !"
        ]
        for i, msg in enumerate(messages):
            msg_surface = font_large.render(msg, True, (80, 50, 120))
            msg_rect = msg_surface.get_rect(center=(self.screen_width // 2, box_y + 160 + i * 50))
            self.screen.blit(msg_surface, msg_rect)
        
        # Pulsing instruction
        pulse = abs(math.sin(time * 3)) * 0.3 + 0.7
        font_medium = get_emoji_font(35)
        instruction = "Clique n'importe ou pour continuer..."
        inst_color = (int(255 * pulse), int(150 * pulse), int(200 * pulse))
        inst_surface = font_medium.render(instruction, True, inst_color)
        inst_rect = inst_surface.get_rect(center=(self.screen_width // 2, box_y + box_height - 60))
        self.screen.blit(inst_surface, inst_rect)
        
        # Draw flower icon in center
        flower_y = box_y + 320
        flower_x = self.screen_width // 2
        # Animated rotating flower
        rotation = time * 1.5
        petal_colors = [(255, 150, 200), (255, 200, 150), (255, 255, 150), 
                       (150, 255, 150), (150, 200, 255), (200, 150, 255),
                       (255, 150, 255), (255, 180, 180)]
        for i in range(8):
            angle = (i / 8) * math.pi * 2 + rotation
            scale = 1 + math.sin(time * 2 + i) * 0.2
            petal_x = flower_x + math.cos(angle) * 40 * scale
            petal_y = flower_y + math.sin(angle) * 40 * scale
            pygame.draw.circle(self.screen, petal_colors[i], (int(petal_x), int(petal_y)), 18)
            pygame.draw.circle(self.screen, (255, 255, 255), (int(petal_x), int(petal_y)), 18, 2)
        # Center with happy face
        pygame.draw.circle(self.screen, (255, 220, 100), (flower_x, flower_y), 25)
        pygame.draw.circle(self.screen, (255, 255, 255), (flower_x, flower_y), 25, 3)
        # Eyes
        pygame.draw.circle(self.screen, (100, 50, 50), (flower_x - 8, flower_y - 5), 4)
        pygame.draw.circle(self.screen, (100, 50, 50), (flower_x + 8, flower_y - 5), 4)
        # Big smile
        pygame.draw.arc(self.screen, (255, 100, 150),
                       pygame.Rect(flower_x - 12, flower_y - 2, 24, 18),
                       3.5, 5.9, 4)
    
    def cleanup(self):
        """Clean up resources."""
        print("\n🌸 Merci d'avoir joué ! 🌸")
        pygame.quit()


def main():
    """Entry point."""
    try:
        game = SeasonalFlowerGame()
        game.run()
    except KeyboardInterrupt:
        print("\n\nJeu interrompu.")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
    finally:
        pygame.quit()
        sys.exit(0)


if __name__ == "__main__":
    main()
