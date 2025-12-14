# App Flow Diagram - Calm Crew Kids

## 🎬 User Journey Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     APP LAUNCH                                   │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │          SCREEN 1: IDOL SELECTION (The Hangar)        │     │
│  │  ┌─────────────────────────────────────────────────┐ │     │
│  │  │  "Welcome to The Hangar!"                       │ │     │
│  │  │  "Choose Your Space Buddy"                      │ │     │
│  │  │                                                  │ │     │
│  │  │  ◄ [Spiderman] [Barbie] [Spongebob] ►          │ │     │
│  │  │         ╱╲ PageView Carousel ╱╲                │ │     │
│  │  │        Scale animation on center                │ │     │
│  │  │                                                  │ │     │
│  │  │  ● ● ● ○ ○ ○ ○  (Page indicators)             │ │     │
│  │  │                                                  │ │     │
│  │  │     [🚀 Select My Buddy!]  (Button)            │ │     │
│  │  └─────────────────────────────────────────────────┘ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│                    Hero Animation                                │
│                   (Idol flies to corner)                         │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │           SCREEN 2: HOME (The Cockpit)                │     │
│  │  ┌─────────────────────────────────────────────────┐ │     │
│  │  │  [👤] Level 1 Space Cadet     [😊] Mood        │ │     │
│  │  │  ▓▓▓▓▓░░░░░ 50/100 XP                          │ │     │
│  │  │                                                  │ │     │
│  │  │  ┌────────────────────────────────────────┐    │ │     │
│  │  │  │  🌟    Space Window View    🌟        │    │ │     │
│  │  │  │    (Animated stars twinkling)          │    │ │     │
│  │  │  │  ✨ Looking out at the stars ✨        │    │ │     │
│  │  │  └────────────────────────────────────────┘    │ │     │
│  │  │                                                  │ │     │
│  │  │  ┌────────────────────────────────────────┐    │ │     │
│  │  │  │    📞 Call Spiderman                   │    │ │     │
│  │  │  │    Start your mission!                 │    │ │     │
│  │  │  │  (Pulsing animation ● → ◉ → ● )        │    │ │     │
│  │  │  └────────────────────────────────────────┘    │ │     │
│  │  │                                                  │ │     │
│  │  │  📋 Mission Log:                                │ │     │
│  │  │  ○ First Contact - Talk to your buddy          │ │     │
│  │  │  ○ Mission Complete - Finish first game        │ │     │
│  │  │  ○ Level Up! - Reach Level 5                   │ │     │
│  │  └─────────────────────────────────────────────────┘ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│                    User taps "Call"                              │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │           SCREEN 3: CHAT (The Comms Link)             │     │
│  │  ┌─────────────────────────────────────────────────┐ │     │
│  │  │  [←] [👤 Spiderman] Online            [⋮]     │ │     │
│  │  │      (Breathing animation)                      │ │     │
│  │  ├─────────────────────────────────────────────────┤ │     │
│  │  │                                                  │ │     │
│  │  │  ┌──────────────────────────────┐               │ │     │
│  │  │  │ Hey space cadet! How are you?│ (AI)          │ │     │
│  │  │  │ 10:30                         │               │ │     │
│  │  │  └──────────────────────────────┘               │ │     │
│  │  │                                                  │ │     │
│  │  │               ┌────────────────────────┐        │ │     │
│  │  │               │ I'm feeling sad today  │ (User) │ │     │
│  │  │               │ 10:31                  │        │ │     │
│  │  │               └────────────────────────┘        │ │     │
│  │  │                                                  │ │     │
│  │  │  ● ● ●  (Typing indicator when AI responds)     │ │     │
│  │  │                                                  │ │     │
│  │  ├─────────────────────────────────────────────────┤ │     │
│  │  │  [🎤] [Text input.....................] [➤]    │ │     │
│  │  └─────────────────────────────────────────────────┘ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│              After 3rd user message                              │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │              GAME TRIGGER OVERLAY                      │     │
│  │  ╔═════════════════════════════════════════════════╗ │     │
│  │  ║   (Blurred chat background)                     ║ │     │
│  │  ║                                                  ║ │     │
│  │  ║        ⚡ Energy Low! ⚡                        ║ │     │
│  │  ║     (Rotating icon animation)                   ║ │     │
│  │  ║                                                  ║ │     │
│  │  ║   Let's Recharge with a Fun Mission!            ║ │     │
│  │  ║                                                  ║ │     │
│  │  ║     [Later]        [🚀 Let's Go!]               ║ │     │
│  │  ║   (Secondary)        (Primary)                  ║ │     │
│  │  ╚═════════════════════════════════════════════════╝ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│                User taps "Let's Go!"                             │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │          SCREEN 4: GAME (The Mission)                  │     │
│  │  ┌─────────────────────────────────────────────────┐ │     │
│  │  │  🎮 Mission Active                      [✕]     │ │     │
│  │  │  Bubble Pop                      (Exit button)  │ │     │
│  │  ├─────────────────────────────────────────────────┤ │     │
│  │  │                                                  │ │     │
│  │  │  ┌────────────────────────────────────────┐    │ │     │
│  │  │  │                                         │    │ │     │
│  │  │  │         WebView Game Area               │    │ │     │
│  │  │  │                                         │    │ │     │
│  │  │  │  OR                                     │    │ │     │
│  │  │  │                                         │    │ │     │
│  │  │  │  ⟳ Preparing Mission...                │    │ │     │
│  │  │  │  Loading Bubble Pop...                 │    │ │     │
│  │  │  │  (Animated spinner)                    │    │ │     │
│  │  │  │                                         │    │ │     │
│  │  │  └────────────────────────────────────────┘    │ │     │
│  │  │                                                  │ │     │
│  │  └─────────────────────────────────────────────────┘ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│               User completes or exits game                       │
│                          ↓                                       │
│  ┌───────────────────────────────────────────────────────┐     │
│  │        RETURN TO CHAT (Completion Message)             │     │
│  │  ┌─────────────────────────────────────────────────┐ │     │
│  │  │  ┌──────────────────────────────────────────┐    │ │     │
│  │  │  │ Amazing work, space cadet! 🌟           │    │ │     │
│  │  │  │ You crushed that mission! I bet you're   │    │ │     │
│  │  │  │ feeling much better now. Ready to keep   │    │ │     │
│  │  │  │ talking?                                 │    │ │     │
│  │  │  │ 10:35                                    │    │ │     │
│  │  │  └──────────────────────────────────────────┘    │ │     │
│  │  │                                                  │ │     │
│  │  │  (+50 XP awarded automatically)                  │ │     │
│  │  └─────────────────────────────────────────────────┘ │     │
│  └───────────────────────────────────────────────────────┘     │
│                          ↓                                       │
│                 Cycle continues...                               │
└─────────────────────────────────────────────────────────────────┘
```

## 📊 State Flow Diagram

```
┌────────────────────────────────────────────────────────────┐
│                    STATE MANAGEMENT                         │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  selectedIdolProvider                                       │
│  ├─ null (initial)                                          │
│  └─ "spiderman" (after selection)                           │
│                                                             │
│  userProfileProvider                                        │
│  ├─ level: 1                                                │
│  ├─ xp: 0 → 5 → 10 → 15 → 20 ... → 100 (level up!)        │
│  ├─ totalXp: 0 →累積                                       │
│  └─ mood: "😊"                                              │
│                                                             │
│  chatProvider                                               │
│  ├─ messages: []                                            │
│  │   └─ Add user message                                    │
│  │   └─ Add AI response                                     │
│  │   └─ Add stress detection message                        │
│  │   └─ Add game completion message                         │
│  ├─ isTyping: false / true                                  │
│  ├─ shouldTriggerGame: false / true                         │
│  └─ userMessageCount: 0 → 1 → 2 → 3 (trigger!)             │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

## 🔄 Chat Message Flow

```
User types message
    ↓
User presses send
    ↓
┌─────────────────────────────────────┐
│ chatProvider.sendMessage(text)      │
└─────────────────────────────────────┘
    ↓
Add user message to state
    ↓
Set isTyping = true
    ↓
Increment userMessageCount
    ↓
    ├─────────────────────┬─────────────────────┐
    ↓                     ↓                     ↓
messageCount % 3 == 0?   YES                   NO
    ↓                     ↓                     ↓
    NO              Trigger game           Get AI response
    ↓                     ↓                     ↓
Get AI response     Show overlay         Wait 1.5s
    ↓                     ↓                     ↓
Wait 1.5s          User accepts?         Analyze sentiment
    ↓                     ↓                     ↓
Analyze sentiment      YES / NO          Generate response
    ↓                     ↓                     ↓
Generate response   Navigate to game    Add AI message
    ↓                     ↓                     ↓
Add AI message      or                  Set isTyping = false
    ↓              Add decline message
Set isTyping = false     ↓
                  Set isTyping = false
```

## 🎮 Game Integration Flow

```
Game Trigger
    ↓
shouldTriggerGame = true
    ↓
Show blur overlay
    ↓
User decision?
    ├─────────────┬─────────────┐
    ↓             ↓             ↓
  Later       Let's Go!      (timeout)
    ↓             ↓             ↓
Reset flag   Navigate to    Reset flag
    ↓         game screen       ↓
Add decline      ↓          Add decline
message      Load WebView    message
                 ↓
            Show loading
                 ↓
            Game loads
                 ↓
            User plays
                 ↓
            User exits
                 ↓
          Return score
                 ↓
       Navigate back to chat
                 ↓
     Add completion message
                 ↓
          Award XP (+50)
                 ↓
        Continue chatting
```

## 🏗️ Architecture Layers

```
┌─────────────────────────────────────────────────────────┐
│                   PRESENTATION LAYER                     │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Screens (Stateless/Stateful Widgets)             │  │
│  │  - idol_selection_screen.dart                     │  │
│  │  - home_screen.dart                               │  │
│  │  - chat_screen.dart                               │  │
│  │  - game_screen.dart                               │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↕
┌─────────────────────────────────────────────────────────┐
│                 STATE MANAGEMENT LAYER                   │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Providers (Riverpod)                             │  │
│  │  - idol_provider.dart                             │  │
│  │  - user_provider.dart                             │  │
│  │  - chat_provider.dart                             │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↕
┌─────────────────────────────────────────────────────────┐
│                   BUSINESS LOGIC LAYER                   │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Services                                         │  │
│  │  - ai_service.dart                                │  │
│  │  - (future: auth_service, storage_service, etc)  │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↕
┌─────────────────────────────────────────────────────────┐
│                      DATA LAYER                          │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Models & Constants                               │  │
│  │  - app_constants.dart                             │  │
│  │  - (future: repositories, API clients)            │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↕
┌─────────────────────────────────────────────────────────┐
│                    INFRASTRUCTURE                        │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Core & Shared                                    │  │
│  │  - Theme, Router, Widgets                         │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## 🎯 Feature Dependencies

```
main.dart
    ↓
    ├─→ core/
    │   ├─→ theme/app_theme.dart
    │   ├─→ router/app_router.dart
    │   └─→ constants/app_constants.dart
    │
    ├─→ features/onboarding/
    │   ├─→ presentation/idol_selection_screen.dart
    │   └─→ providers/idol_provider.dart
    │
    ├─→ features/home/
    │   ├─→ presentation/home_screen.dart
    │   │   └─→ depends on idol_provider
    │   └─→ providers/user_provider.dart
    │
    ├─→ features/chat/
    │   ├─→ presentation/chat_screen.dart
    │   │   └─→ depends on idol_provider, chat_provider
    │   ├─→ providers/chat_provider.dart
    │   │   └─→ depends on ai_service
    │   └─→ services/ai_service.dart
    │
    ├─→ features/games/
    │   └─→ presentation/game_screen.dart
    │
    └─→ shared/
        └─→ widgets/
            ├─→ buttons.dart
            └─→ chat_bubbles.dart
```

---

**Visual Guide**: This diagram shows the complete user journey and technical architecture of Calm Crew Kids! 🚀
