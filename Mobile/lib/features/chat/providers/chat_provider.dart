import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../core/constants/app_constants.dart';
import '../services/ai_service.dart';

/// Chat message model
class ChatMessage {
  final String id;
  final String text;
  final bool isUser;
  final DateTime timestamp;

  ChatMessage({
    required this.id,
    required this.text,
    required this.isUser,
    required this.timestamp,
  });
}

/// Chat state
class ChatState {
  final List<ChatMessage> messages;
  final bool isTyping;
  final bool shouldTriggerGame;
  final int userMessageCount;

  ChatState({
    required this.messages,
    required this.isTyping,
    required this.shouldTriggerGame,
    required this.userMessageCount,
  });

  ChatState copyWith({
    List<ChatMessage>? messages,
    bool? isTyping,
    bool? shouldTriggerGame,
    int? userMessageCount,
  }) {
    return ChatState(
      messages: messages ?? this.messages,
      isTyping: isTyping ?? this.isTyping,
      shouldTriggerGame: shouldTriggerGame ?? this.shouldTriggerGame,
      userMessageCount: userMessageCount ?? this.userMessageCount,
    );
  }
}

/// Chat provider with AI logic
class ChatNotifier extends StateNotifier<ChatState> {
  ChatNotifier()
      : super(ChatState(
          messages: [],
          isTyping: false,
          shouldTriggerGame: false,
          userMessageCount: 0,
        )) {
    _sendInitialGreeting();
  }

  void _sendInitialGreeting() {
    final greeting = ChatMessage(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      text: "Hey there, space cadet! 🚀 I'm so glad you called! How are you feeling today?",
      isUser: false,
      timestamp: DateTime.now(),
    );
    
    state = state.copyWith(
      messages: [greeting],
    );
  }

  /// Send user message and get AI response
  Future<void> sendMessage(String text) async {
    if (text.trim().isEmpty) return;

    // Add user message
    final userMessage = ChatMessage(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      text: text.trim(),
      isUser: true,
      timestamp: DateTime.now(),
    );

    final newUserMessageCount = state.userMessageCount + 1;

    state = state.copyWith(
      messages: [...state.messages, userMessage],
      isTyping: true,
      userMessageCount: newUserMessageCount,
    );

    // Check if we should trigger game
    if (AiService.shouldTriggerGame(newUserMessageCount)) {
      await _handleStressDetection();
    } else {
      await _getAiResponse(text);
    }
  }

  /// Get AI response
  Future<void> _getAiResponse(String userText) async {
    try {
      final response = await AiService.generateResponse(userText);
      
      final aiMessage = ChatMessage(
        id: DateTime.now().millisecondsSinceEpoch.toString(),
        text: response,
        isUser: false,
        timestamp: DateTime.now(),
      );

      state = state.copyWith(
        messages: [...state.messages, aiMessage],
        isTyping: false,
      );
    } catch (e) {
      state = state.copyWith(
        isTyping: false,
      );
    }
  }

  /// Handle stress detection and game trigger
  Future<void> _handleStressDetection() async {
    // Wait a bit to simulate processing
    await Future.delayed(const Duration(milliseconds: 1000));

    final stressMessage = ChatMessage(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      text: AiService.getStressDetectionMessage(),
      isUser: false,
      timestamp: DateTime.now(),
    );

    state = state.copyWith(
      messages: [...state.messages, stressMessage],
      isTyping: false,
      shouldTriggerGame: true,
    );
  }

  /// Reset game trigger flag
  void resetGameTrigger() {
    state = state.copyWith(shouldTriggerGame: false);
  }

  /// Add message after game completion
  void addGameCompletionMessage(bool completed) {
    final message = ChatMessage(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      text: completed
          ? "Amazing work, space cadet! 🌟 You crushed that mission! I bet you're feeling much better now. Ready to keep talking?"
          : "No problem! We can try a mission another time. What would you like to talk about? 💭",
      isUser: false,
      timestamp: DateTime.now(),
    );

    state = state.copyWith(
      messages: [...state.messages, message],
    );
  }

  /// Clear chat history
  void clearChat() {
    state = ChatState(
      messages: [],
      isTyping: false,
      shouldTriggerGame: false,
      userMessageCount: 0,
    );
    _sendInitialGreeting();
  }
}

final chatProvider = StateNotifierProvider<ChatNotifier, ChatState>((ref) {
  return ChatNotifier();
});
