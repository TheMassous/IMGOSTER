# Quick Reference - Calm Crew Kids

## 🚀 Quick Start
```bash
flutter pub get
flutter run
```

## 📂 Key Files Quick Access

| Need to... | Edit This File |
|------------|---------------|
| Add new idol | `lib/core/constants/app_constants.dart` → `Idols.all` |
| Add new game | `lib/core/constants/app_constants.dart` → `GameUrls.all` |
| Change colors | `lib/core/theme/app_theme.dart` |
| Modify AI responses | `lib/features/chat/services/ai_service.dart` |
| Change routes | `lib/core/router/app_router.dart` |
| Adjust game trigger | `app_constants.dart` → `stressDetectionThreshold` |

## 🎨 Theme Quick Reference

### Colors
```dart
AppTheme.deepBlue          // #1A237E - Primary
AppTheme.softPeach         // #FFCCBC - Accent
AppTheme.brightYellow      // #FDD835 - Highlights
AppTheme.userBubbleBlue    // #5C6BC0 - User messages
AppTheme.aiBubbleGray      // #ECEFF1 - AI messages
```

### Spacing
```dart
AppTheme.spacingXSmall     // 4px
AppTheme.spacingSmall      // 8px
AppTheme.spacingMedium     // 16px
AppTheme.spacingLarge      // 24px
AppTheme.spacingXLarge     // 32px
```

### Border Radius
```dart
AppTheme.radiusSmall       // 12px
AppTheme.radiusMedium      // 20px
AppTheme.radiusLarge       // 30px
AppTheme.radiusXLarge      // 40px
```

## 🔧 Common Code Snippets

### Navigate to Screen
```dart
import 'package:go_router/go_router.dart';
import '../../../core/router/app_router.dart';

// Navigate
context.go(Routes.home);
context.push(Routes.chat);
```

### Access State
```dart
// Read once
final idol = ref.read(selectedIdolProvider);

// Watch (rebuilds on change)
final idol = ref.watch(selectedIdolProvider);

// Update
ref.read(selectedIdolProvider.notifier).state = 'spiderman';
```

### Send Chat Message
```dart
ref.read(chatProvider.notifier).sendMessage("Hello!");
```

### Add XP
```dart
ref.read(userProfileProvider.notifier).addXp(50);
```

### Clear Chat
```dart
ref.read(chatProvider.notifier).clearChat();
```

## 🎭 Widget Templates

### Bouncy Button
```dart
BouncyButton(
  onTap: () => print('Tapped!'),
  child: Text('Click Me'),
)
```

### Primary Button
```dart
PrimaryButton(
  text: 'Action',
  icon: Icons.rocket_launch,
  onPressed: () => doSomething(),
)
```

### Chat Bubble
```dart
ChatBubble(
  message: 'Hello!',
  isUser: true,
  timestamp: DateTime.now(),
)
```

## 📱 Screen Routes

| Screen | Route | Parameters |
|--------|-------|------------|
| Idol Selection | `/` | None |
| Home | `/home` | None |
| Chat | `/chat` | None |
| Game | `/game` | `?url=...&name=...` |

## 🎯 State Providers

```dart
// Idol
ref.watch(selectedIdolProvider)           // String?
ref.watch(selectedIdolDataProvider)       // IdolData?

// User
ref.watch(userProfileProvider)            // UserProfile

// Chat
ref.watch(chatProvider)                   // ChatState
```

## 🔧 Configuration Values

```dart
AppConstants.aiResponseDelay              // 1.5 seconds
AppConstants.stressDetectionThreshold     // 3 messages
AppConstants.xpPerMessage                 // 5 points
AppConstants.xpPerGameComplete            // 50 points
AppConstants.xpPerLevel                   // 100 points
```

## 📦 Asset Paths

```dart
// Idols
'assets/idols/spiderman.png'
'assets/idols/barbie.png'
'assets/idols/spongebob.png'
// ... etc

// Games
'assets/images/game_bubble.png'
'assets/images/game_stars.png'
'assets/images/game_colors.png'
```

## 🐛 Debug Commands

```bash
# Hot reload
r

# Hot restart
R

# Clear and restart
flutter clean && flutter run

# Check for issues
flutter analyze

# Format code
flutter format .
```

## 🎨 Custom Animations

### Scale Animation
```dart
widget
  .animate()
  .scale(
    begin: Offset(1.0, 1.0),
    end: Offset(1.2, 1.2),
    duration: 300.ms,
  )
```

### Fade In
```dart
widget
  .animate()
  .fadeIn(duration: 300.ms)
```

### Slide Up
```dart
widget
  .animate()
  .slideY(begin: 0.3, end: 0, duration: 300.ms)
```

### Repeat Animation
```dart
widget
  .animate(onPlay: (controller) => controller.repeat())
  .rotate(duration: 2.seconds)
```

## 📊 Data Models

### IdolData
```dart
IdolData(
  id: 'unique_id',
  name: 'Name',
  description: 'Description',
  avatarAsset: 'path/to/image.png',
  color: 0xFF123456,
)
```

### GameData
```dart
GameData(
  id: 'game_id',
  name: 'Game Name',
  description: 'Description',
  url: 'https://game-url.com',
  iconAsset: 'path/to/icon.png',
)
```

### ChatMessage
```dart
ChatMessage(
  id: 'unique_id',
  text: 'Message text',
  isUser: true,
  timestamp: DateTime.now(),
)
```

## 🔍 Finding Things

### Where is...?
- **AI Logic**: `lib/features/chat/services/ai_service.dart`
- **Chat UI**: `lib/features/chat/presentation/chat_screen.dart`
- **Game Screen**: `lib/features/games/presentation/game_screen.dart`
- **Home Screen**: `lib/features/home/presentation/home_screen.dart`
- **Theme**: `lib/core/theme/app_theme.dart`
- **Routes**: `lib/core/router/app_router.dart`
- **Constants**: `lib/core/constants/app_constants.dart`

## 💡 Tips

### Performance
- Use `const` constructors
- Avoid nested providers
- Keep widgets small
- Use `ListView.builder` for lists

### State
- Read once: `ref.read()`
- Watch for rebuilds: `ref.watch()`
- Listen without rebuild: `ref.listen()`

### Navigation
- Push: Adds to stack
- Go: Replaces current
- Pop: Goes back

### Testing Flow
1. Select idol
2. Tap "Call"
3. Send 3 messages
4. Game overlay appears
5. Tap "Let's Go!"
6. Exit game
7. See completion message

## 🎯 Feature Checklist

- [ ] Add real idol images
- [ ] Replace game URLs
- [ ] Integrate backend
- [ ] Add persistence
- [ ] Implement STT
- [ ] Write tests
- [ ] Add analytics
- [ ] Parental dashboard

## 📞 Common Issues

**Assets not found?**
→ Run `flutter clean && flutter pub get`

**State not updating?**
→ Use `ref.watch()` not `ref.read()` in build

**WebView error?**
→ Expected - replace with real game URLs

**Navigation not working?**
→ Check route names in `app_router.dart`

---

**Need more?** Check the full docs:
- [README.md](README.md) - Overview
- [SETUP.md](SETUP.md) - Setup guide
- [STRUCTURE.md](STRUCTURE.md) - Architecture
- [ANALYSIS.md](ANALYSIS.md) - Deep dive
