"""
Plant Module
Defines the magical plant that grows with breathing.
Features progressive growth stages and smooth animations.
"""

import pygame
import random
import math


class Plant:
    """
    A magical plant that grows through breathing.
    Progresses through stages: sprout → small plant → bud → flower.
    """
    
    # Growth stages
    STAGE_SPROUT = 0
    STAGE_SMALL = 1
    STAGE_BUD = 2
    STAGE_FLOWER = 3
    
    def __init__(self, x, y):
        """
        Initialize the plant.
        
        Args:
            x: X position (base of plant)
            y: Y position (ground level)
        """
        self.x = x
        self.y = y
        
        # Growth state
        self.growth_progress = 0.0  # 0.0 to 1.0
        self.current_stage = self.STAGE_SPROUT
        self.height = 10  # Current visual height
        self.max_height = 300  # Maximum height when fully grown
        
        # Colors (soft, natural palette)
        self.stem_color = (100, 180, 100)  # Soft green
        self.leaf_color = (120, 200, 120)  # Light green
        self.bud_color = (255, 200, 220)   # Soft pink
        self.flower_colors = [
            (255, 150, 180),  # Pink
            (255, 200, 100),  # Yellow
            (200, 150, 255),  # Purple
        ]
        self.flower_color = random.choice(self.flower_colors)
        
        # Animation
        self.sway_offset = random.uniform(0, math.pi * 2)
        self.is_trembling = False
        self.tremble_intensity = 0.0
        
        # Leaves (position offsets from stem)
        self.leaves = []
        
    def update(self, breath_strength, dt, is_calm):
        """
        Update plant growth based on breathing input.
        
        Args:
            breath_strength: Float 0.0-1.0 indicating breath strength
            dt: Delta time for smooth animation
            is_calm: Boolean, whether breathing is calm and steady
        """
        # Grow the plant based on breath strength
        if breath_strength > 0:
            # Growth rate: faster with stronger breath, but maxes out at 1.0
            growth_rate = 0.15 * breath_strength  # Can complete in ~7 seconds
            self.growth_progress += growth_rate * dt
            self.growth_progress = min(1.0, self.growth_progress)
        
        # Update current stage based on growth progress
        if self.growth_progress < 0.25:
            self.current_stage = self.STAGE_SPROUT
        elif self.growth_progress < 0.5:
            self.current_stage = self.STAGE_SMALL
        elif self.growth_progress < 0.75:
            self.current_stage = self.STAGE_BUD
        else:
            self.current_stage = self.STAGE_FLOWER
        
        # Update visual height smoothly
        target_height = self.growth_progress * self.max_height
        self.height += (target_height - self.height) * 3.0 * dt
        
        # Update leaves based on stage
        self._update_leaves()
        
        # Handle trembling if breathing is not calm
        if not is_calm and breath_strength > 0:
            self.is_trembling = True
            self.tremble_intensity = 0.3
        else:
            self.is_trembling = False
            self.tremble_intensity *= 0.9  # Fade out trembling
    
    def _update_leaves(self):
        """
        Update leaf positions based on growth stage.
        """
        # Generate leaves at specific growth points
        if self.current_stage >= self.STAGE_SMALL and len(self.leaves) < 2:
            self.leaves = [
                {'offset_y': 0.4, 'side': 'left', 'size': 20},
                {'offset_y': 0.5, 'side': 'right', 'size': 20},
            ]
        elif self.current_stage >= self.STAGE_BUD and len(self.leaves) < 4:
            self.leaves = [
                {'offset_y': 0.3, 'side': 'left', 'size': 25},
                {'offset_y': 0.4, 'side': 'right', 'size': 25},
                {'offset_y': 0.5, 'side': 'left', 'size': 22},
                {'offset_y': 0.6, 'side': 'right', 'size': 22},
            ]
    
    def draw(self, screen):
        """
        Draw the plant on screen.
        
        Args:
            screen: Pygame surface to draw on
        """
        if self.height < 1:
            return  # Nothing to draw yet
        
        # Calculate sway and tremble
        time_offset = pygame.time.get_ticks() / 1000.0 + self.sway_offset
        sway_x = math.sin(time_offset * 1.5) * 5  # Gentle sway
        
        if self.is_trembling:
            tremble_x = random.uniform(-self.tremble_intensity * 10, 
                                      self.tremble_intensity * 10)
            sway_x += tremble_x
        
        # Calculate top position
        top_x = int(self.x + sway_x)
        top_y = int(self.y - self.height)
        
        # Draw stem
        stem_width = 8 if self.current_stage >= self.STAGE_BUD else 5
        pygame.draw.line(screen, self.stem_color, 
                        (self.x, self.y), 
                        (top_x, top_y), 
                        stem_width)
        
        # Draw leaves
        for leaf in self.leaves:
            leaf_y = self.y - (self.height * leaf['offset_y'])
            leaf_x_offset = 30 if leaf['side'] == 'right' else -30
            leaf_x = self.x + leaf_x_offset + sway_x * 0.5
            
            self._draw_leaf(screen, leaf_x, leaf_y, leaf['size'], 
                          leaf['side'] == 'right')
        
        # Draw top (bud or flower)
        if self.current_stage == self.STAGE_SPROUT:
            # Just a small tip
            pygame.draw.circle(screen, (150, 220, 150), 
                             (top_x, top_y), 6)
        
        elif self.current_stage == self.STAGE_SMALL:
            # Small leaves at top
            pygame.draw.circle(screen, self.leaf_color, 
                             (top_x, top_y), 10)
        
        elif self.current_stage == self.STAGE_BUD:
            # Closed bud
            self._draw_bud(screen, top_x, top_y)
        
        elif self.current_stage == self.STAGE_FLOWER:
            # Blooming flower
            self._draw_flower(screen, top_x, top_y)
    
    def _draw_leaf(self, screen, x, y, size, flip):
        """
        Draw a single leaf.
        
        Args:
            screen: Pygame surface
            x, y: Position
            size: Leaf size
            flip: Whether to flip horizontally
        """
        # Draw leaf as an ellipse
        direction = 1 if flip else -1
        leaf_rect = pygame.Rect(x - size, y - size//2, size * 2, size)
        
        # Draw leaf with slight tilt
        pygame.draw.ellipse(screen, self.leaf_color, leaf_rect)
        pygame.draw.ellipse(screen, (80, 160, 80), leaf_rect, 2)  # Outline
    
    def _draw_bud(self, screen, x, y):
        """
        Draw a closed flower bud.
        
        Args:
            screen: Pygame surface
            x, y: Position
        """
        # Bud as an oval
        bud_size = 20
        bud_rect = pygame.Rect(x - bud_size//2, y - bud_size, 
                              bud_size, bud_size * 1.5)
        pygame.draw.ellipse(screen, self.bud_color, bud_rect)
        
        # Add some detail lines
        pygame.draw.line(screen, (255, 180, 200), 
                        (x, y - bud_size * 1.5), 
                        (x, y - bud_size * 0.5), 2)
    
    def _draw_flower(self, screen, x, y):
        """
        Draw a blooming flower with magical rainbow petals.
        
        Args:
            screen: Pygame surface
            x, y: Position (center of flower)
        """
        # Draw magical rainbow petals (more colorful for children!)
        petal_count = 8
        petal_size = 30
        petal_colors = [
            (255, 100, 150),  # Pink
            (255, 150, 100),  # Orange
            (255, 200, 100),  # Yellow
            (150, 255, 150),  # Green
            (150, 200, 255),  # Blue
            (200, 150, 255),  # Purple
            (255, 150, 200),  # Light pink
            (255, 200, 150),  # Peach
        ]
        
        for i in range(petal_count):
            angle = (i / petal_count) * math.pi * 2
            # Add animation
            time_offset = pygame.time.get_ticks() / 2000.0
            angle += math.sin(time_offset + i) * 0.15
            
            petal_x = x + math.cos(angle) * petal_size
            petal_y = y + math.sin(angle) * petal_size
            
            # Draw petal as a heart-like shape
            color = petal_colors[i % len(petal_colors)]
            pygame.draw.circle(screen, color, 
                             (int(petal_x), int(petal_y)), petal_size // 2)
            
            # White shine on petal
            pygame.draw.circle(screen, (255, 255, 255), 
                             (int(petal_x - 5), int(petal_y - 5)), 
                             petal_size // 5)
            
            # Sparkle on petal
            if int(time_offset * 5) % petal_count == i:
                pygame.draw.circle(screen, (255, 255, 200),
                                 (int(petal_x), int(petal_y)), 4)
        
        # Draw center (big smiley face!)
        center_color = (255, 220, 100)  # Yellow center
        pygame.draw.circle(screen, center_color, (int(x), int(y)), 20)
        pygame.draw.circle(screen, (220, 180, 50), (int(x), int(y)), 20, 2)
        
        # Cute face on flower
        face_color = (150, 100, 50)
        # Happy eyes
        pygame.draw.circle(screen, face_color, (int(x - 7), int(y - 5)), 3)
        pygame.draw.circle(screen, face_color, (int(x + 7), int(y - 5)), 3)
        # Big smile
        smile_rect = pygame.Rect(x - 12, y - 2, 24, 18)
        pygame.draw.arc(screen, face_color, smile_rect, 3.5, 5.9, 3)
    
    def is_fully_grown(self):
        """
        Check if plant is fully grown.
        
        Returns:
            bool: True if plant has reached flower stage
        """
        return self.current_stage == self.STAGE_FLOWER
    
    def reset(self):
        """
        Reset plant to initial state.
        """
        self.growth_progress = 0.0
        self.current_stage = self.STAGE_SPROUT
        self.height = 10
        self.leaves = []
        self.is_trembling = False
        self.tremble_intensity = 0.0


class Sparkle:
    """
    A magical sparkle effect that appears when plant grows.
    """
    
    def __init__(self, x, y):
        """
        Initialize a sparkle at a position.
        
        Args:
            x: X position
            y: Y position
        """
        self.x = x + random.randint(-40, 40)
        self.y = y + random.randint(-40, 40)
        self.lifetime = 1.2  # Seconds
        self.age = 0.0
        
        # Random sparkle color (magical, bright colors)
        sparkle_colors = [
            (255, 255, 150),  # Light yellow
            (255, 200, 255),  # Light pink
            (200, 255, 255),  # Light cyan
            (255, 255, 255),  # White
            (150, 255, 150),  # Light green
        ]
        self.color = random.choice(sparkle_colors)
        
        # Movement
        self.vx = random.uniform(-30, 30)
        self.vy = random.uniform(-50, -20)  # Float upward
        
    def update(self, dt):
        """
        Update sparkle animation.
        
        Args:
            dt: Delta time since last frame
        
        Returns:
            bool: True if sparkle is still alive, False if expired
        """
        self.age += dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # Slow down over time
        self.vx *= 0.98
        self.vy *= 0.98
        
        # Sparkles fade out as they age
        return self.age < self.lifetime
    
    def draw(self, screen):
        """
        Draw the sparkle with fade-out effect.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Calculate alpha (transparency) based on age
        alpha = 1.0 - (self.age / self.lifetime)
        alpha = max(0, min(1, alpha))
        
        # Draw sparkle as a star shape
        size = int(10 * alpha)
        if size > 0:
            # Draw a simple cross/star shape
            color = self.color
            # Horizontal line
            pygame.draw.line(screen, color, 
                           (self.x - size, self.y), 
                           (self.x + size, self.y), 3)
            # Vertical line
            pygame.draw.line(screen, color, 
                           (self.x, self.y - size), 
                           (self.x, self.y + size), 3)
            # Diagonal lines
            pygame.draw.line(screen, color,
                           (self.x - size*0.7, self.y - size*0.7),
                           (self.x + size*0.7, self.y + size*0.7), 2)
            pygame.draw.line(screen, color,
                           (self.x - size*0.7, self.y + size*0.7),
                           (self.x + size*0.7, self.y - size*0.7), 2)
            # Center dot
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 3)


class WaterDrop:
    """
    Interactive water drop that children can click to nourish the plant (Summer phase).
    """
    
    def __init__(self, screen_width, screen_height):
        """Initialize a water drop at a random position."""
        self.x = random.randint(100, screen_width - 100)
        self.y = random.randint(100, 300)
        self.radius = 15
        self.lifetime = 5.0  # Disappears after 5 seconds if not clicked
        self.age = 0.0
        self.collected = False
        
        # Animation
        self.bob_offset = random.uniform(0, math.pi * 2)
        
    def update(self, dt):
        """Update drop animation and lifetime."""
        self.age += dt
        
        # Gentle bobbing motion
        time_offset = pygame.time.get_ticks() / 1000.0 + self.bob_offset
        self.y += math.sin(time_offset * 3) * 0.5
        
        return self.age < self.lifetime and not self.collected
    
    def draw(self, screen):
        """Draw the water drop."""
        # Drop body (teardrop shape approximated with circles)
        drop_color = (100, 200, 255)
        pygame.draw.circle(screen, drop_color, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, drop_color, (int(self.x), int(self.y - 8)), self.radius - 5)
        
        # Shine effect
        shine_color = (200, 240, 255)
        pygame.draw.circle(screen, shine_color, 
                         (int(self.x - 5), int(self.y - 5)), 5)
        
        # Outline
        pygame.draw.circle(screen, (80, 180, 230), 
                         (int(self.x), int(self.y)), self.radius, 2)
    
    def is_clicked(self, mouse_pos):
        """Check if the drop was clicked."""
        dx = mouse_pos[0] - self.x
        dy = mouse_pos[1] - self.y
        distance = math.sqrt(dx*dx + dy*dy)
        return distance <= self.radius


class Sun:
    """
    Draggable sun that children can move over the plant (Summer phase).
    """
    
    def __init__(self, x, y):
        """Initialize the sun."""
        self.x = x
        self.y = y
        self.radius = 40
        self.is_dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        self.glow_phase = 0
        
    def update(self, dt, mouse_pos, mouse_pressed):
        """Update sun position if being dragged."""
        # Glow animation
        self.glow_phase += dt * 2
        
        # Handle dragging
        if mouse_pressed:
            if not self.is_dragging:
                # Check if click started on sun
                dx = mouse_pos[0] - self.x
                dy = mouse_pos[1] - self.y
                distance = math.sqrt(dx*dx + dy*dy)
                if distance <= self.radius:
                    self.is_dragging = True
                    self.drag_offset_x = self.x - mouse_pos[0]
                    self.drag_offset_y = self.y - mouse_pos[1]
            
            if self.is_dragging:
                self.x = mouse_pos[0] + self.drag_offset_x
                self.y = mouse_pos[1] + self.drag_offset_y
        else:
            self.is_dragging = False
    
    def draw(self, screen):
        """Draw the sun with rays."""
        sun_color = (255, 220, 100)
        glow_color = (255, 240, 150)
        
        # Glow effect (pulsing)
        glow_size = int(self.radius + 10 + math.sin(self.glow_phase) * 5)
        pygame.draw.circle(screen, glow_color, (int(self.x), int(self.y)), glow_size)
        
        # Sun body
        pygame.draw.circle(screen, sun_color, (int(self.x), int(self.y)), self.radius)
        
        # Sun rays
        ray_length = 20
        for i in range(8):
            angle = (i / 8) * math.pi * 2 + self.glow_phase * 0.5
            start_x = self.x + math.cos(angle) * (self.radius + 5)
            start_y = self.y + math.sin(angle) * (self.radius + 5)
            end_x = self.x + math.cos(angle) * (self.radius + ray_length)
            end_y = self.y + math.sin(angle) * (self.radius + ray_length)
            pygame.draw.line(screen, sun_color, 
                           (int(start_x), int(start_y)), 
                           (int(end_x), int(end_y)), 4)
        
        # Face
        face_color = (200, 150, 50)
        # Eyes
        pygame.draw.circle(screen, face_color, (int(self.x - 10), int(self.y - 5)), 4)
        pygame.draw.circle(screen, face_color, (int(self.x + 10), int(self.y - 5)), 4)
        # Smile
        smile_rect = pygame.Rect(self.x - 15, self.y, 30, 15)
        pygame.draw.arc(screen, face_color, smile_rect, 3.5, 5.9, 3)
    
    def is_over_plant(self, plant_x, plant_y):
        """Check if sun is positioned over the plant."""
        dx = self.x - plant_x
        dy = self.y - plant_y
        distance = math.sqrt(dx*dx + dy*dy)
        return distance < 150  # Within 150 pixels


class FallingRock:
    """
    Falling rock that children must catch (Autumn phase).
    """
    
    def __init__(self, screen_width):
        """Initialize a falling rock."""
        self.x = random.randint(50, screen_width - 50)
        self.y = -20
        self.size = random.randint(15, 22)
        self.fall_speed = random.uniform(80, 120)
        self.collected = False
        self.rotation = 0
        
        # Rock colors (brown, gray, magical sparkle)
        rock_colors = [
            (120, 90, 70),   # Dark brown
            (140, 110, 90),  # Light brown
            (100, 100, 100), # Gray
            (90, 70, 60),    # Dark gray-brown
        ]
        self.color = random.choice(rock_colors)
        # Add magical sparkle color
        self.sparkle_color = random.choice([(255, 215, 0), (255, 150, 200), (150, 255, 200)])
    
    def update(self, dt, screen_height):
        """Update rock falling."""
        self.y += self.fall_speed * dt
        self.rotation += dt * 2
        
        # Remove if off screen
        return self.y < screen_height + 20 and not self.collected
    
    def draw(self, screen):
        """Draw the rock."""
        # Draw irregular rock shape (hexagon with variations)
        points = []
        num_sides = 6
        for i in range(num_sides):
            angle = (i / num_sides) * math.pi * 2 + self.rotation
            # Vary the radius for irregular shape
            radius = self.size * (0.8 + 0.4 * ((i % 2) * 0.5 + 0.5))
            rock_x = self.x + math.cos(angle) * radius
            rock_y = self.y + math.sin(angle) * radius
            points.append((int(rock_x), int(rock_y)))
        
        # Draw rock body
        pygame.draw.polygon(screen, self.color, points)
        # Dark outline
        pygame.draw.polygon(screen, (50, 40, 30), points, 2)
        
        # Add magical sparkles on the rock
        sparkle_x = int(self.x + math.cos(self.rotation * 2) * (self.size * 0.4))
        sparkle_y = int(self.y + math.sin(self.rotation * 2) * (self.size * 0.4))
        pygame.draw.circle(screen, self.sparkle_color, (sparkle_x, sparkle_y), 3)
        pygame.draw.circle(screen, (255, 255, 255), (sparkle_x, sparkle_y), 1)
    
    def is_clicked(self, mouse_pos):
        """Check if rock was clicked."""
        dx = mouse_pos[0] - self.x
        dy = mouse_pos[1] - self.y
        distance = math.sqrt(dx*dx + dy*dy)
        return distance <= self.size * 1.5


# Simple test if running this file directly
if __name__ == "__main__":
    print("Plant class defined successfully!")
    print("This module is meant to be imported by main.py")
    print("Run main.py to see the plant grow!")
