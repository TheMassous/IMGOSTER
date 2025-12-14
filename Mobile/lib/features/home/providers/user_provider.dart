import 'package:flutter_riverpod/flutter_riverpod.dart';

/// User profile state
class UserProfile {
  final int level;
  final int xp;
  final int totalXp;
  final String currentMood;

  UserProfile({
    required this.level,
    required this.xp,
    required this.totalXp,
    required this.currentMood,
  });

  UserProfile copyWith({
    int? level,
    int? xp,
    int? totalXp,
    String? currentMood,
  }) {
    return UserProfile(
      level: level ?? this.level,
      xp: xp ?? this.xp,
      totalXp: totalXp ?? this.totalXp,
      currentMood: currentMood ?? this.currentMood,
    );
  }

  int get xpForNextLevel => level * 100;
  double get progressToNextLevel => xp / xpForNextLevel;
}

/// User profile provider
class UserProfileNotifier extends StateNotifier<UserProfile> {
  UserProfileNotifier()
      : super(UserProfile(
          level: 1,
          xp: 0,
          totalXp: 0,
          currentMood: '😊',
        ));

  void addXp(int amount) {
    final newXp = state.xp + amount;
    final newTotalXp = state.totalXp + amount;
    
    if (newXp >= state.xpForNextLevel) {
      // Level up!
      state = state.copyWith(
        level: state.level + 1,
        xp: newXp - state.xpForNextLevel,
        totalXp: newTotalXp,
      );
    } else {
      state = state.copyWith(
        xp: newXp,
        totalXp: newTotalXp,
      );
    }
  }

  void updateMood(String mood) {
    state = state.copyWith(currentMood: mood);
  }
}

final userProfileProvider =
    StateNotifierProvider<UserProfileNotifier, UserProfile>((ref) {
  return UserProfileNotifier();
});
