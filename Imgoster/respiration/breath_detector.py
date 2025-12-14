"""
Breath Detector Module
Simulates breathing by detecting spacebar or mouse button holds.
Analyzes input duration and steadiness for smooth plant growth.
"""

import time
import pygame


class BreathDetector:
    """
    Detects breathing patterns from keyboard/mouse input.
    Simulates calm breathing through steady, sustained input.
    """
    
    def __init__(self):
        """
        Initialize breath detector for keyboard/mouse input.
        """
        # Input state tracking
        self.is_breathing = False
        self.breath_start_time = None
        self.breath_duration = 0.0
        self.breath_strength = 0.0
        
        # Calm breathing detection (for smooth growth)
        self.is_calm_breathing = False
        
        # Track input steadiness
        self.last_input_times = []
        self.max_history = 10
        
    def update(self, is_input_held):
        """
        Update breath detection with keyboard/mouse input state.
        
        Args:
            is_input_held: bool, whether spacebar or mouse is being held
        
        Returns:
            dict: Breath information with keys:
                - is_breathing: bool, whether child is currently breathing
                - strength: float, normalized breath strength (0.0 to 1.0)
                - duration: float, how long current breath has lasted
                - is_calm: bool, whether breathing is slow and steady
        """
        current_time = time.time()
        
        if is_input_held:
            if not self.is_breathing:
                # Start of new breath
                self.is_breathing = True
                self.breath_start_time = current_time
                self.last_input_times.append(current_time)
            
            # Calculate breath duration
            self.breath_duration = current_time - self.breath_start_time
            
            # Calculate breath strength based on duration
            # Grows stronger over time (0 to 1 over ~2 seconds)
            self.breath_strength = min(1.0, self.breath_duration / 2.0)
            
            # Detect calm breathing (sustained for at least 0.5 seconds)
            if self.breath_duration >= 0.5:
                self.is_calm_breathing = True
            else:
                self.is_calm_breathing = False
                
        else:
            # Not breathing
            self.is_breathing = False
            self.breath_start_time = None
            self.breath_strength = 0.0
            self.breath_duration = 0.0
            self.is_calm_breathing = False
            self.last_input_times.clear()
        
        # Return breath information
        return {
            'is_breathing': self.is_breathing,
            'strength': self.breath_strength,
            'duration': self.breath_duration,
            'is_calm': self.is_calm_breathing
        }
    
    def get_breath_quality(self):
        """
        Get a simple quality rating of current breathing.
        Used for visual feedback.
        
        Returns:
            str: 'none', 'starting', 'good', or 'calm'
        """
        if not self.is_breathing:
            return 'none'
        
        if self.is_calm_breathing:
            return 'calm'  # Best quality - smooth growth
        
        if self.breath_strength < 0.3:
            return 'starting'
        else:
            return 'good'
    
    def reset(self):
        """
        Reset detector state (for new session or game restart).
        """
        self.is_breathing = False
        self.breath_start_time = None
        self.breath_strength = 0.0
        self.breath_duration = 0.0
        self.is_calm_breathing = False
        self.last_input_times.clear()


# Simple test if running this file directly
if __name__ == "__main__":
    print("Testing breath detector (keyboard/mouse input)...")
    print("This test simulates input patterns.")
    
    detector = BreathDetector()
    
    # Simulate different input patterns
    test_patterns = [
        ("No input", [False, False, False]),
        ("Quick tap", [True, True, False]),
        ("Sustained hold", [True, True, True, True, True, True]),
    ]
    
    for pattern_name, inputs in test_patterns:
        print(f"\n--- {pattern_name} ---")
        detector.reset()
        
        for is_held in inputs:
            result = detector.update(is_held)
            quality = detector.get_breath_quality()
            print(f"  Held: {is_held} | Breathing: {result['is_breathing']} | "
                  f"Strength: {result['strength']:.2f} | Quality: {quality} | "
                  f"Calm: {result['is_calm']}")
            time.sleep(0.2)  # Simulate time passing
