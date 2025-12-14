import 'package:flutter/material.dart';

/// Get unique gradient colors for each idol
class IdolColors {
  static List<Color> getGradientColors(String idolId) {
    switch (idolId) {
      case 'spiderman':
        return [
          const Color(0xFF0D1B2A), // Dark blue
          const Color(0xFFdc2626), // Red
          const Color(0xFF2563eb), // Blue
          const Color(0xFF0D1B2A), // Dark blue
        ];
      
      case 'barbie':
        return [
          const Color(0xFF831843), // Dark pink
          const Color(0xFFec4899), // Hot pink
          const Color(0xFFfbbf24), // Gold
          const Color(0xFF831843), // Dark pink
        ];
      
      case 'spongebob':
        return [
          const Color(0xFF0369a1), // Ocean blue
          const Color(0xFFfbbf24), // Yellow
          const Color(0xFF92400e), // Brown
          const Color(0xFF0369a1), // Ocean blue
        ];
      
      case 'elsa':
        return [
          const Color(0xFF1e3a8a), // Deep blue
          const Color(0xFF60a5fa), // Light blue
          const Color(0xFFe0f2fe), // Ice white
          const Color(0xFF1e3a8a), // Deep blue
        ];
      
      case 'batman':
        return [
          const Color(0xFF000000), // Black
          const Color(0xFF1f2937), // Dark gray
          const Color(0xFFfbbf24), // Gold accent
          const Color(0xFF000000), // Black
        ];
      
      case 'minion':
        return [
          const Color(0xFF1e3a8a), // Blue
          const Color(0xFFfde047), // Bright yellow
          const Color(0xFF3b82f6), // Blue
          const Color(0xFF1e3a8a), // Blue
        ];
      
      case 'pikachu':
        return [
          const Color(0xFF713f12), // Brown
          const Color(0xFFfde047), // Yellow
          const Color(0xFFf59e0b), // Orange
          const Color(0xFF713f12), // Brown
        ];
      
      default:
        return [
          const Color(0xFF0D1B2A),
          const Color(0xFF1B263B),
          const Color(0xFF415A77),
          const Color(0xFF0D1B2A),
        ];
    }
  }
}
