"""
Système de feedback pour encourager la précision et la lenteur.
"""

import pygame
import math
import random


class FeedbackSystem:
    """
    Système de feedback visuel et textuel pour guider l'enfant.
    """
    
    def __init__(self):
        """Initialiser le système de feedback."""
        self.messages = []
        self.stars = []
        self.score = 0
        self.excellent_count = 0
        self.good_count = 0
        self.warning_count = 0
        
    def add_excellent_feedback(self):
        """Ajouter un feedback excellent (lent et précis)."""
        self.excellent_count += 1
        self.score += 10
        
        messages_pool = [
            "✨ Magnifique !",
            "🌟 Parfait !",
            "💫 Superbe !",
            "⭐ Excellent !",
            "✨ Incroyable !",
        ]
        
        if random.random() < 0.3:  # 30% de chance d'afficher un message
            message = random.choice(messages_pool)
            self.messages.append({
                'text': message,
                'lifetime': 2.0,
                'age': 0,
                'color': (255, 215, 0)
            })
        
        # Ajouter une étoile
        self.stars.append(Star())
    
    def add_good_feedback(self):
        """Ajouter un feedback bon (lent mais pas précis)."""
        self.good_count += 1
        self.score += 5
        
        if random.random() < 0.15:
            self.messages.append({
                'text': "🌸 Bien !",
                'lifetime': 1.5,
                'age': 0,
                'color': (150, 200, 255)
            })
    
    def add_warning_feedback(self, warning_text):
        """Ajouter un avertissement doux."""
        self.warning_count += 1
        
        # Ne pas spammer les avertissements
        if len([m for m in self.messages if '⚠️' in m['text']]) > 0:
            return
        
        self.messages.append({
            'text': f"⚠️ {warning_text}",
            'lifetime': 1.5,
            'age': 0,
            'color': (255, 150, 100)
        })
    
    def add_zone_complete_message(self, text):
        """Ajouter un message de célébration pour la complétion d'une zone."""
        self.messages.append({
            'text': text,
            'lifetime': 3.0,
            'age': 0,
            'color': (100, 255, 150)
        })
        
        # Ajouter plusieurs étoiles pour la célébration
        for _ in range(5):
            self.stars.append(Star())
    
    def update(self, dt):
        """Mettre à jour le système de feedback."""
        # Mettre à jour les messages
        self.messages = [
            {**m, 'age': m['age'] + dt}
            for m in self.messages
            if m['age'] < m['lifetime']
        ]
        
        # Mettre à jour les étoiles
        for star in self.stars:
            star.update(dt)
        self.stars = [s for s in self.stars if s.alive]
    
    def draw(self, screen, screen_width, screen_height):
        """Dessiner le feedback."""
        # Dessiner les messages
        font = pygame.font.Font(None, 48)
        y_offset = screen_height // 2 - 100
        
        for message in self.messages:
            alpha = 1 - (message['age'] / message['lifetime'])
            
            # Effet de montée
            y_pos = y_offset - (message['age'] * 50)
            
            text_surface = font.render(message['text'], True, message['color'])
            text_rect = text_surface.get_rect(center=(screen_width // 2, y_pos))
            
            # Ombre
            shadow_surface = font.render(message['text'], True, (100, 100, 100))
            shadow_rect = text_rect.copy()
            shadow_rect.x += 2
            shadow_rect.y += 2
            
            # Appliquer l'alpha en utilisant set_alpha
            shadow_surface.set_alpha(int(alpha * 100))
            text_surface.set_alpha(int(alpha * 255))
            
            screen.blit(shadow_surface, shadow_rect)
            screen.blit(text_surface, text_rect)
        
        # Dessiner les étoiles
        for star in self.stars:
            star.draw(screen)
        
        # Afficher le score en haut à droite
        self._draw_score(screen, screen_width)
    
    def _draw_score(self, screen, screen_width):
        """Afficher le score et les statistiques."""
        # Cadre pour le score
        box_width = 200
        box_height = 120
        box_x = screen_width - box_width - 20
        box_y = 70
        
        # Fond
        pygame.draw.rect(screen, (255, 255, 255), 
                        (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200),
                        (box_x, box_y, box_width, box_height), 3, border_radius=15)
        
        # Texte du score
        font_title = pygame.font.Font(None, 28)
        font_value = pygame.font.Font(None, 36)
        
        # Titre
        title_surface = font_title.render("Etoiles", True, (100, 100, 150))
        title_rect = title_surface.get_rect(center=(box_x + box_width // 2, box_y + 25))
        screen.blit(title_surface, title_rect)
        
        # Score avec étoile
        score_text = f"⭐ {self.excellent_count}"
        score_surface = font_value.render(score_text, True, (255, 180, 0))
        score_rect = score_surface.get_rect(center=(box_x + box_width // 2, box_y + 60))
        screen.blit(score_surface, score_rect)
        
        # Statistiques supplémentaires
        font_small = pygame.font.Font(None, 22)
        stats_text = f"Bien: {self.good_count}"
        stats_surface = font_small.render(stats_text, True, (100, 150, 200))
        stats_rect = stats_surface.get_rect(center=(box_x + box_width // 2, box_y + 95))
        screen.blit(stats_surface, stats_rect)


class Star:
    """
    Étoile animée qui apparaît lors d'un excellent feedback.
    """
    
    def __init__(self):
        """Initialiser une étoile."""
        self.x = random.randint(100, 900)
        self.y = random.randint(100, 400)
        self.size = random.randint(15, 25)
        self.rotation = random.uniform(0, math.pi * 2)
        self.rotation_speed = random.uniform(-3, 3)
        self.lifetime = random.uniform(1.5, 2.5)
        self.age = 0
        self.alive = True
        
        # Couleur dorée avec variation
        self.color = random.choice([
            (255, 215, 0),
            (255, 230, 150),
            (255, 200, 100),
        ])
    
    def update(self, dt):
        """Mettre à jour l'étoile."""
        self.age += dt
        self.rotation += self.rotation_speed * dt
        self.y -= 30 * dt  # Monte doucement
        
        if self.age >= self.lifetime:
            self.alive = False
    
    def draw(self, screen):
        """Dessiner l'étoile."""
        alpha = 1 - (self.age / self.lifetime)
        size = self.size * alpha
        
        if size < 1:
            return
        
        # Dessiner une étoile à 5 branches
        points = []
        for i in range(5):
            # Point extérieur
            angle = (i / 5) * math.pi * 2 - math.pi / 2 + self.rotation
            outer_x = self.x + math.cos(angle) * size
            outer_y = self.y + math.sin(angle) * size
            points.append((int(outer_x), int(outer_y)))
            
            # Point intérieur
            angle = ((i + 0.5) / 5) * math.pi * 2 - math.pi / 2 + self.rotation
            inner_x = self.x + math.cos(angle) * (size * 0.4)
            inner_y = self.y + math.sin(angle) * (size * 0.4)
            points.append((int(inner_x), int(inner_y)))
        
        # Dessiner l'étoile
        pygame.draw.polygon(screen, self.color, points)
        pygame.draw.polygon(screen, (255, 255, 200), points, 2)
