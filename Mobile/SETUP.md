# Calm Crew Kids - Setup Guide

## Quick Start (5 Minutes)

### 1. Install Dependencies
```bash
flutter pub get
```

### 2. Create Asset Directories
The app references assets that need to be created:

```bash
# Create asset folders
mkdir -p assets/idols
mkdir -p assets/images
```

### 3. Add Placeholder Images (Optional)
For now, the app uses icon placeholders. To add real images:

**Idol Images** (`assets/idols/`):
- spiderman.png (200x200)
- barbie.png (200x200)
- spongebob.png (200x200)
- elsa.png (200x200)
- batman.png (200x200)
- minion.png (200x200)
- pikachu.png (200x200)

**Game Icons** (`assets/images/`):
- game_bubble.png
- game_stars.png
- game_colors.png

### 4. Run the App
```bash
flutter run
```

## Architecture Overview

### State Management (Riverpod)
The app uses Riverpod for clean state management:

```dart
// Example: Accessing idol selection
final idol = ref.watch(selectedIdolProvider);

// Example: Sending a chat message
ref.read(chatProvider.notifier).sendMessage("Hello!");
```

### Navigation (GoRouter)
Routes are defined in `app_router.dart`:

- `/` → Idol Selection
- `/home` → Home Dashboard
- `/chat` → Chat Screen
- `/game?url=X&name=Y` → Game Screen

### Theme System
All styling is centralized in `app_theme.dart`:

```dart
// Using theme colors
color: AppTheme.deepBlue
color: AppTheme.softPeach
color: AppTheme.brightYellow

// Using spacing
padding: EdgeInsets.all(AppTheme.spacingMedium)

// Using radius
borderRadius: BorderRadius.circular(AppTheme.radiusLarge)
```

## Testing the Flow

### 1. Idol Selection
- Swipe through characters
- Notice the center one scales up
- Tap "Select My Buddy!"
- Watch the hero animation

### 2. Home Screen
- See your level and XP bar
- View the animated starfield window
- Notice the pulsing call button
- Tap "Call [Idol Name]"

### 3. Chat Interface
- Type a message and send
- Watch the typing indicator
- See AI response (1.5s delay)
- Send 3 messages total
- Game overlay appears!

### 4. Game Screen
- Tap "Let's Go!"
- See the loading animation
- WebView loads (will error without real URL)
- Tap the red X to exit

## Customization Guide

### Adding New Idols

1. **Add to constants** (`app_constants.dart`):
```dart
IdolData(
  id: 'new_character',
  name: 'Character Name',
  description: 'Fun description!',
  avatarAsset: 'assets/idols/new_character.png',
  color: 0xFF123456,
)
```

2. **Add image**: Place `new_character.png` in `assets/idols/`

### Adding New Games

Update `GameUrls.all` in `app_constants.dart`:
```dart
GameData(
  id: 'new_game',
  name: 'New Game',
  description: 'Description',
  url: 'https://your-game-url.com',
  iconAsset: 'assets/images/game_icon.png',
)
```

### Changing AI Responses

Edit `ai_service.dart` methods:
- `_getNegativeReframingResponse()` - For sad/angry messages
- `_getPositiveResponse()` - For happy messages
- `_getNeutralResponse()` - For neutral messages

### Adjusting Game Trigger

Change in `app_constants.dart`:
```dart
static const int stressDetectionThreshold = 5; // Now triggers after 5 messages
```

## Code Structure

### Feature-First Architecture
```
features/
├── feature_name/
│   ├── presentation/    # UI (Screens, Widgets)
│   ├── providers/       # State Management
│   └── services/        # Business Logic
```

### Shared Components
Reusable widgets in `shared/widgets/`:
- `BouncyButton` - Animated button
- `PrimaryButton` - Main action button
- `SecondaryButton` - Secondary action
- `ChatBubble` - Message bubble
- `TypingIndicator` - AI typing animation
- `PulsingCallButton` - Animated call button

## Common Tasks

### Clear Chat History
In the chat screen, tap the three dots (⋮) → Clear Chat

### Change Selected Idol
Currently requires app restart. To implement:
1. Add a "Change Buddy" button on home screen
2. Navigate back to `Routes.idolSelection`

### Add XP to User
```dart
ref.read(userProfileProvider.notifier).addXp(50);
```

### Update User Mood
```dart
ref.read(userProfileProvider.notifier).updateMood('😊');
```

## Performance Tips

1. **Images**: Keep idol images under 200KB each
2. **WebView**: Only load games when needed
3. **Animations**: Use `flutter_animate` for smooth performance
4. **State**: Riverpod handles efficient rebuilds automatically

## Debugging

### Enable Flutter DevTools
```bash
flutter run --observatory-port=9090
```

### Check Provider State
Add this to any widget:
```dart
@override
Widget build(BuildContext context, WidgetRef ref) {
  ref.listen(chatProvider, (previous, next) {
    print('Chat state changed: ${next.messages.length} messages');
  });
  // ... rest of build
}
```

### View Routes
```bash
# In debug mode, routes are logged to console
```

## Troubleshooting

### Assets Not Found
1. Ensure directories exist: `assets/idols/`, `assets/images/`
2. Check `pubspec.yaml` has asset declarations
3. Run `flutter clean && flutter pub get`

### WebView Not Loading
- WebView shows error UI by design when URL is unreachable
- Replace mock URLs with real game URLs

### State Not Persisting
- Currently, state resets on app restart
- Implement persistence with shared_preferences or Firebase

### Animations Laggy
- Test on physical device (emulators are slower)
- Reduce animation duration in `app_theme.dart`

## Next Steps

1. **Add Real Assets**: Replace placeholder icons
2. **Integrate Backend**: Connect to Firebase/Supabase
3. **Implement STT**: Add speech-to-text for microphone button
4. **Add Persistence**: Save user progress
5. **Real AI**: Integrate actual NLP service
6. **Testing**: Write unit and widget tests

## Useful Commands

```bash
# Format code
flutter format .

# Analyze code
flutter analyze

# Run tests (when you add them)
flutter test

# Build APK
flutter build apk --release

# Build iOS
flutter build ios --release

# Clean build
flutter clean
```

## Resources

- [Flutter Documentation](https://flutter.dev/docs)
- [Riverpod Documentation](https://riverpod.dev)
- [GoRouter Documentation](https://pub.dev/packages/go_router)
- [Flutter Animate](https://pub.dev/packages/flutter_animate)

---

**Ready to build!** Start with `flutter run` and explore the app! 🚀
