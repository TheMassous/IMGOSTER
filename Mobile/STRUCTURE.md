# Project Structure - Calm Crew Kids

## Complete Folder Tree

```
imgoster/
│
├── lib/
│   ├── core/
│   │   ├── constants/
│   │   │   └── app_constants.dart              # App configuration and data models
│   │   ├── router/
│   │   │   └── app_router.dart                 # Navigation and routing
│   │   └── theme/
│   │       └── app_theme.dart                  # Design system and styling
│   │
│   ├── features/
│   │   ├── chat/
│   │   │   ├── presentation/
│   │   │   │   └── chat_screen.dart            # Chat UI with message list
│   │   │   ├── providers/
│   │   │   │   └── chat_provider.dart          # Chat state management
│   │   │   └── services/
│   │   │       └── ai_service.dart             # Mock AI response generator
│   │   │
│   │   ├── games/
│   │   │   └── presentation/
│   │   │       └── game_screen.dart            # WebView game wrapper
│   │   │
│   │   ├── home/
│   │   │   ├── presentation/
│   │   │   │   └── home_screen.dart            # Dashboard with stats
│   │   │   └── providers/
│   │   │       └── user_provider.dart          # User profile and XP
│   │   │
│   │   └── onboarding/
│   │       ├── presentation/
│   │       │   └── idol_selection_screen.dart  # Character selection
│   │       └── providers/
│   │           └── idol_provider.dart          # Selected idol state
│   │
│   ├── shared/
│   │   └── widgets/
│   │       ├── buttons.dart                    # Reusable button components
│   │       └── chat_bubbles.dart               # Message and UI components
│   │
│   └── main.dart                               # App entry point
│
├── assets/
│   ├── idols/                                  # Character images (to be added)
│   │   ├── spiderman.png
│   │   ├── barbie.png
│   │   ├── spongebob.png
│   │   ├── elsa.png
│   │   ├── batman.png
│   │   ├── minion.png
│   │   └── pikachu.png
│   │
│   └── images/                                 # Game icons and UI assets
│       ├── game_bubble.png
│       ├── game_stars.png
│       └── game_colors.png
│
├── pubspec.yaml                                # Dependencies and config
├── README.md                                   # Project overview
├── SETUP.md                                    # Setup instructions
└── STRUCTURE.md                                # This file
```

## File Descriptions

### Core Layer

#### app_constants.dart (95 lines)
**Purpose**: Central configuration and static data
**Contains**:
- App configuration (delays, thresholds, XP values)
- Idol data (7 characters with colors and descriptions)
- Game data (3 mini-games with URLs)
- Animation durations

**Key Classes**:
- `AppConstants` - Configuration values
- `Idols` - Character definitions
- `IdolData` - Character model
- `GameUrls` - Game definitions
- `GameData` - Game model

#### app_router.dart (82 lines)
**Purpose**: Navigation configuration using GoRouter
**Contains**:
- Route definitions (`/`, `/home`, `/chat`, `/game`)
- Custom page transitions (fade, slide)
- Navigation logic

**Key Features**:
- Hero animation support
- Query parameter handling for game screen
- Error page handling

#### app_theme.dart (217 lines)
**Purpose**: Complete design system
**Contains**:
- Color palette (Space/Adventure theme)
- Typography (Fredoka + Nunito)
- Button styles
- Input decoration
- Card themes
- Spacing constants
- Border radius constants
- Animation durations

**Design Tokens**:
- Colors: Deep Blue, Soft Peach, Bright Yellow
- Spacing: XSmall (4), Small (8), Medium (16), Large (24), XLarge (32)
- Radius: Small (12), Medium (20), Large (30), XLarge (40)

### Features Layer

#### Onboarding Feature

**idol_selection_screen.dart (243 lines)**
- PageView carousel with 7 characters
- Scale animation for center item
- Hero animation on selection
- Page indicator dots
- Responsive layout

**idol_provider.dart (20 lines)**
- Selected idol state
- Current page index
- Computed idol data

#### Home Feature

**home_screen.dart (277 lines)**
- Top bar with user stats (level, XP, mood)
- Animated XP progress bar
- Space window with animated stars
- Pulsing call button
- Mission log with checkboxes

**user_provider.dart (60 lines)**
- User profile model (level, XP, mood)
- XP system with auto-leveling
- Progress calculation
- Mood tracking

#### Chat Feature

**chat_screen.dart (387 lines)**
- Message list (reversed ListView)
- User/AI bubble distinction
- Typing indicator
- Text input with microphone button
- Blur overlay for game trigger
- Hero avatar with breathing animation

**chat_provider.dart (157 lines)**
- Message state management
- AI response handling
- Stress detection logic (every 3rd message)
- Game trigger flag
- Chat history management

**ai_service.dart (103 lines)**
- Mock sentiment analysis
- Reframing responses (negative, positive, neutral)
- Response generation with delay
- Stress detection logic

#### Games Feature

**game_screen.dart (245 lines)**
- WebView controller
- Loading state with animation
- Error handling with fallback UI
- Floating exit button
- Game completion tracking

### Shared Layer

#### buttons.dart (167 lines)
**Components**:
- `BouncyButton` - Base animated button
- `PrimaryButton` - Main action button
- `SecondaryButton` - Outlined button
- `BouncyIconButton` - Icon-only button

**Features**:
- Scale animation on press
- Loading state
- Icon support
- Customizable styling

#### chat_bubbles.dart (192 lines)
**Components**:
- `ChatBubble` - Message container
- `TypingIndicator` - AI typing animation
- `PulsingCallButton` - Home screen call button

**Features**:
- Timestamp formatting
- User/AI styling
- Fade-in animations
- Pulse effects

### Entry Point

#### main.dart (23 lines)
- ProviderScope wrapper
- MaterialApp.router configuration
- Theme injection
- Router injection

## Data Flow

```
User Action
    ↓
Widget (Presentation)
    ↓
Provider (State Management)
    ↓
Service (Business Logic)
    ↓
State Update
    ↓
UI Rebuild
```

## State Management Flow

```
Riverpod Providers:
├── selectedIdolProvider (StateProvider<String?>)
├── idolPageIndexProvider (StateProvider<int>)
├── selectedIdolDataProvider (Provider<IdolData?>)
├── userProfileProvider (StateNotifierProvider<UserProfile>)
├── chatProvider (StateNotifierProvider<ChatState>)
└── routerProvider (Provider<GoRouter>)
```

## Navigation Flow

```
[Idol Selection]
      ↓ (Select Buddy)
  [Home Screen]
      ↓ (Call Button)
  [Chat Screen] ←→ [Game Screen]
      ↑              ↓
      └──── (Complete) ────┘
```

## Key Dependencies

```yaml
State Management:
  - flutter_riverpod: ^2.4.9
  - riverpod_annotation: ^2.3.3

Navigation:
  - go_router: ^13.0.0

UI/Animation:
  - flutter_animate: ^4.3.0
  - google_fonts: ^6.1.0

Functionality:
  - webview_flutter: ^4.4.2
  - uuid: ^4.2.2
```

## Lines of Code Summary

| Category | Files | Lines |
|----------|-------|-------|
| Core | 3 | 394 |
| Features - Onboarding | 2 | 263 |
| Features - Home | 2 | 337 |
| Features - Chat | 3 | 647 |
| Features - Games | 1 | 245 |
| Shared | 2 | 359 |
| Main | 1 | 23 |
| **Total** | **14** | **~2,268** |

## Design Patterns Used

1. **Feature-First Architecture**: Features are self-contained
2. **Provider Pattern**: Riverpod for state management
3. **Repository Pattern**: Services layer for business logic
4. **Factory Pattern**: Theme and widget factories
5. **Observer Pattern**: Riverpod listeners
6. **Singleton Pattern**: Theme, Constants, Services

## Testing Strategy (To Be Implemented)

```
test/
├── unit/
│   ├── providers/
│   ├── services/
│   └── models/
├── widget/
│   ├── shared/
│   └── features/
└── integration/
    └── user_flows/
```

## Build Outputs

```
build/
├── app/
│   ├── outputs/
│   │   └── flutter-apk/
│   │       └── app-release.apk
│   └── intermediates/
└── ios/
    └── iphoneos/
        └── Runner.app
```

---

**Note**: This structure follows Flutter best practices with a feature-first approach, making it easy to scale and maintain.
