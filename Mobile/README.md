# Calm Crew Kids 🚀

A gamified mental health app for children that combines AI-driven emotional support with interactive mini-games.

## 🌟 Features

### Core Loop
**Select Idol → Chat (AI Reframing) → Detect Stress → Play Mini-Game → Return to Chat**

- **The Hangar (Idol Selection)**: Choose from 7 unique space buddies
- **The Cockpit (Home Dashboard)**: View your progress and start missions
- **The Comms Link (Chat)**: AI-powered conversations with emotional support
- **The Mission (Games)**: Interactive mini-games to reduce stress

## 🎨 Tech Stack

- **Framework**: Flutter (Latest stable)
- **State Management**: Riverpod
- **Navigation**: GoRouter
- **Animations**: flutter_animate + Hero widgets
- **UI**: Custom theme with kid-friendly design
- **Backend**: Mock services (ready for Firebase/REST API)

## 📁 Project Structure

```
lib/
├── core/
│   ├── constants/
│   │   └── app_constants.dart          # App-wide constants and idol data
│   ├── router/
│   │   └── app_router.dart             # GoRouter configuration
│   └── theme/
│       └── app_theme.dart              # Custom theme and design system
│
├── features/
│   ├── onboarding/
│   │   ├── presentation/
│   │   │   └── idol_selection_screen.dart  # Character selection carousel
│   │   └── providers/
│   │       └── idol_provider.dart          # Idol state management
│   │
│   ├── home/
│   │   ├── presentation/
│   │   │   └── home_screen.dart        # Dashboard with space window
│   │   └── providers/
│   │       └── user_provider.dart      # User profile and XP system
│   │
│   ├── chat/
│   │   ├── presentation/
│   │   │   └── chat_screen.dart        # Chat interface with overlay
│   │   ├── providers/
│   │   │   └── chat_provider.dart      # Chat state and logic
│   │   └── services/
│   │       └── ai_service.dart         # Mock AI response generator
│   │
│   └── games/
│       └── presentation/
│           └── game_screen.dart        # WebView wrapper for games
│
├── shared/
│   └── widgets/
│       ├── buttons.dart                # Reusable bouncy buttons
│       └── chat_bubbles.dart           # Message bubbles and UI components
│
└── main.dart                           # App entry point
```

## 🚀 Getting Started

### Prerequisites

- Flutter SDK (3.2.0 or higher)
- Dart SDK (3.2.0 or higher)

### Installation

1. **Clone the repository**
   ```bash
   cd imgoster
   ```

2. **Install dependencies**
   ```bash
   flutter pub get
   ```

3. **Run the app**
   ```bash
   flutter run
   ```

## 🎮 Key Features Explained

### 1. Idol Selection (The Hangar)
- **PageView Carousel**: Swipe through 7 characters
- **Hero Animation**: Selected idol flies to next screen
- **Characters**: Spiderman, Barbie, Spongebob, Elsa, Batman, Minion, Pikachu
- **Interactive Scaling**: Center character scales up

### 2. Home Screen (The Cockpit)
- **User Stats**: Level, XP bar, and current mood
- **Space Window**: Animated starfield view
- **Pulsing Call Button**: Breathes to draw attention
- **Mission Log**: Track achievements (placeholder)

### 3. Chat Screen (The Comms Link)
- **AI Responses**: Mock sentiment analysis and reframing
- **Stress Detection**: Every 3rd message triggers game
- **Breathing Avatar**: Idol avatar with gentle animation
- **Voice Input**: Microphone button (UI ready)
- **Blur Overlay**: Dramatic game trigger transition

### 4. Game Screen (The Mission)
- **WebView Integration**: Load external games
- **Loading State**: Animated spinner with message
- **Error Handling**: Graceful fallback UI
- **Exit Button**: Floating close button
- **Completion Feedback**: Return score to chat

## 🎨 Design System

### Color Palette (Space/Adventure)
- **Deep Blue**: `#1A237E` - Backgrounds
- **Soft Peach**: `#FFCCBC` - Accents
- **Bright Yellow**: `#FDD835` - Highlights
- **User Bubble**: `#5C6BC0` - User messages
- **AI Bubble**: `#ECEFF1` - AI messages

### Typography
- **Display**: Fredoka (Bold, rounded)
- **Body**: Nunito (Clean, readable)

### Components
- **Buttons**: 30px border-radius, drop shadows, scale animations
- **Bubbles**: Rounded corners, fade-in animations
- **Cards**: Elevated with soft shadows

## 📊 State Management

### Providers (Riverpod)

1. **selectedIdolProvider**: Current selected character
2. **userProfileProvider**: User level, XP, mood
3. **chatProvider**: Messages, typing state, game triggers
4. **routerProvider**: Navigation configuration

### Key Logic

```dart
// Stress Detection
if (messageCount % 3 == 0) {
  triggerGame();
}

// XP System
newXp = currentXp + xpGained;
if (newXp >= xpForNextLevel) {
  levelUp();
}
```

## 🎯 Navigation Flow

```
IdolSelection → Home → Chat ⇄ Game
      ↓         ↓       ↓      ↓
   (Select)  (Call)  (Auto) (Complete)
```

## 🔧 Configuration

### Constants (app_constants.dart)
- `stressDetectionThreshold`: 3 messages
- `aiResponseDelay`: 1.5 seconds
- `xpPerMessage`: 5 points
- `xpPerGameComplete`: 50 points

### Game URLs
Update in `GameUrls.all` to add new games:
```dart
GameData(
  id: 'new_game',
  name: 'New Game',
  url: 'https://example.com/game',
  iconAsset: 'assets/images/game_icon.png',
)
```

## 🎭 Animations

- **Hero Transitions**: Idol avatar flows between screens
- **Scale Animations**: Buttons bounce on press
- **Fade Transitions**: Smooth screen changes
- **Pulse Effects**: Call button breathing
- **Rotate Loops**: Loading spinners
- **Slide Transitions**: Game screen enters from bottom

## 📱 Screens Overview

| Screen | Route | Purpose |
|--------|-------|---------|
| Idol Selection | `/` | Choose character buddy |
| Home | `/home` | Dashboard and mission start |
| Chat | `/chat` | AI conversation interface |
| Game | `/game?url=...&name=...` | Mini-game WebView |

## 🔮 Future Enhancements

### Backend Integration
- Replace mock `AiService` with real API
- Implement Firebase/Supabase for data persistence
- Add user authentication
- Store chat history

### Features
- Speech-to-text for voice input
- Real sentiment analysis
- More mini-games
- Parental dashboard
- Progress tracking
- Rewards system

### Assets
- Replace placeholder icons with actual character images
- Add sound effects
- Background music
- Game preview thumbnails

## 🐛 Known Limitations

1. **Assets**: Currently using placeholder icons (need actual images in `assets/idols/`)
2. **WebView**: Game URLs are examples (need real game URLs)
3. **AI**: Responses are rule-based (not real AI)
4. **Speech**: Microphone button shows snackbar (needs STT implementation)
5. **Persistence**: No data storage (state resets on app restart)

## 📦 Dependencies

```yaml
dependencies:
  flutter_riverpod: ^2.4.9      # State management
  go_router: ^13.0.0            # Navigation
  flutter_animate: ^4.3.0       # Animations
  webview_flutter: ^4.4.2       # Game loading
  google_fonts: ^6.1.0          # Typography
  uuid: ^4.2.2                  # Unique IDs
```

## 🏗️ Building for Production

1. **Add Assets**: Place idol images in `assets/idols/`
2. **Update pubspec.yaml**: Ensure all assets are declared
3. **Configure Backend**: Replace mock services
4. **Add Real Games**: Update game URLs
5. **Test**: Run on physical devices
6. **Build**: 
   ```bash
   flutter build apk --release
   flutter build ios --release
   ```

## 📄 License

This project is a demonstration app. Adjust licensing as needed.

## 👥 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push and create a Pull Request

## 🎉 Credits

Built with Flutter and love for children's mental health ❤️

---

**Need Help?** Check the inline code comments or open an issue!
