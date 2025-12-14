/// App-wide constants
class AppConstants {
  AppConstants._();

  // App Info
  static const String appName = 'Calm Crew Kids';
  static const String appVersion = '1.0.0';

  // AI Configuration
  static const Duration aiResponseDelay = Duration(milliseconds: 1500);
  static const int stressDetectionThreshold = 3; // Trigger game after 3 messages
  
  // Animation Durations
  static const Duration heroAnimationDuration = Duration(milliseconds: 600);
  static const Duration pulseAnimationDuration = Duration(seconds: 2);
  
  // Game Configuration
  static const Duration gameLoadingTimeout = Duration(seconds: 30);
  
  // XP and Leveling
  static const int xpPerMessage = 5;
  static const int xpPerGameComplete = 50;
  static const int xpPerLevel = 100;
}

/// Available Idols/Characters
class Idols {
  Idols._();

  static const List<IdolData> all = [
    IdolData(
      id: 'spiderman',
      name: 'Spiderman',
      description: 'Your friendly neighborhood hero!',
      avatarAsset: 'assets/idols/spiderman.png',
      color: 0xFFE3242B,
    ),
    IdolData(
      id: 'barbie',
      name: 'Barbie',
      description: 'Dream big and shine bright!',
      avatarAsset: 'assets/idols/barbie.png',
      color: 0xFFFF69B4,
    ),
    IdolData(
      id: 'spongebob',
      name: 'Spongebob',
      description: 'Always ready for fun!',
      avatarAsset: 'assets/idols/spongebob.png',
      color: 0xFFFFD700,
    ),
    IdolData(
      id: 'elsa',
      name: 'Elsa',
      description: 'Let it go, let it flow!',
      avatarAsset: 'assets/idols/elsa.png',
      color: 0xFF87CEEB,
    ),
    IdolData(
      id: 'batman',
      name: 'Batman',
      description: 'The brave protector!',
      avatarAsset: 'assets/idols/batman.png',
      color: 0xFF2C3E50,
    ),
    IdolData(
      id: 'minion',
      name: 'Minion',
      description: 'Banana and giggles!',
      avatarAsset: 'assets/idols/minion.png',
      color: 0xFFFFFF00,
    ),
    IdolData(
      id: 'pikachu',
      name: 'Pikachu',
      description: 'Electric and energetic!',
      avatarAsset: 'assets/idols/pikachu.png',
      color: 0xFFFFD700,
    ),
  ];

  static IdolData getById(String id) {
    return all.firstWhere(
      (idol) => idol.id == id,
      orElse: () => all.first,
    );
  }
}

/// Idol Data Model
class IdolData {
  final String id;
  final String name;
  final String description;
  final String avatarAsset;
  final int color;

  const IdolData({
    required this.id,
    required this.name,
    required this.description,
    required this.avatarAsset,
    required this.color,
  });
}

/// Available Mini-Games
class GameUrls {
  GameUrls._();

  static const List<GameData> all = [
    GameData(
      id: 'bubble_pop',
      name: 'Bubble Pop',
      description: 'Pop bubbles to calm down!',
      url: 'https://example.com/games/bubble-pop',
      iconAsset: 'assets/images/game_bubble.png',
    ),
    GameData(
      id: 'breathing_stars',
      name: 'Breathing Stars',
      description: 'Follow the stars and breathe!',
      url: 'https://example.com/games/breathing-stars',
      iconAsset: 'assets/images/game_stars.png',
    ),
    GameData(
      id: 'color_match',
      name: 'Color Match',
      description: 'Match colors and relax!',
      url: 'https://example.com/games/color-match',
      iconAsset: 'assets/images/game_colors.png',
    ),
  ];

  static GameData getRandomGame() {
    return all[DateTime.now().millisecondsSinceEpoch % all.length];
  }
}

/// Game Data Model
class GameData {
  final String id;
  final String name;
  final String description;
  final String url;
  final String iconAsset;

  const GameData({
    required this.id,
    required this.name,
    required this.description,
    required this.url,
    required this.iconAsset,
  });
}
