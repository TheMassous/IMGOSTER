import 'dart:math';
import 'dart:convert';
import 'package:http/http.dart' as http;
import '../../../core/constants/app_constants.dart';

/// AI Service for generating supportive responses using reframing model
class AiService {
  // API endpoint (change to your server address)
  static const String _apiBaseUrl = 'http://localhost:5000';
  static const bool _useLocalModel = false; // Set to true when API is running
  
  // Simulated network delay
  static Future<void> _simulateDelay() async {
    await Future.delayed(AppConstants.aiResponseDelay);
  }

  /// Generate a supportive reframing response based on user message
  static Future<String> generateResponse(String userMessage) async {
    if (_useLocalModel) {
      return await _generateResponseFromAPI(userMessage);
    } else {
      // Fallback to mock responses if API is not available
      await _simulateDelay();
      final sentiment = _analyzeSentiment(userMessage);
      return _getReframingResponse(sentiment, userMessage);
    }
  }
  
  /// Generate response using the reframing API
  static Future<String> _generateResponseFromAPI(String userMessage) async {
    try {
      final response = await http.post(
        Uri.parse('$_apiBaseUrl/chat'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'message': userMessage}),
      ).timeout(const Duration(seconds: 10));
      
      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        if (data['success'] == true && data['response'] != null) {
          return data['response'];
        }
      }
      
      // Fallback if API fails
      return await _generateFallbackResponse(userMessage);
    } catch (e) {
      print('API Error: $e');
      // Fallback if API is unreachable
      await _simulateDelay();
      final sentiment = _analyzeSentiment(userMessage);
      return _getReframingResponse(sentiment, userMessage);
    }
  }
  
  /// Generate fallback response
  static Future<String> _generateFallbackResponse(String userMessage) async {
    await _simulateDelay();
    final sentiment = _analyzeSentiment(userMessage);
    return _getReframingResponse(sentiment, userMessage);
  }

  /// Mock sentiment analysis
  static String _analyzeSentiment(String message) {
    final lowerMessage = message.toLowerCase();
    
    // Negative keywords
    if (lowerMessage.contains('sad') ||
        lowerMessage.contains('angry') ||
        lowerMessage.contains('mad') ||
        lowerMessage.contains('bad') ||
        lowerMessage.contains('hate') ||
        lowerMessage.contains('scared') ||
        lowerMessage.contains('worried')) {
      return 'negative';
    }
    
    // Positive keywords
    if (lowerMessage.contains('happy') ||
        lowerMessage.contains('good') ||
        lowerMessage.contains('great') ||
        lowerMessage.contains('love') ||
        lowerMessage.contains('excited')) {
      return 'positive';
    }
    
    return 'neutral';
  }

  /// Get reframing response based on sentiment
  static String _getReframingResponse(String sentiment, String userMessage) {
    switch (sentiment) {
      case 'negative':
        return _getNegativeReframingResponse();
      case 'positive':
        return _getPositiveResponse();
      default:
        return _getNeutralResponse();
    }
  }

  static String _getNegativeReframingResponse() {
    final responses = [
      "I hear you, and it's okay to feel this way. Sometimes when we're upset, it helps to take a deep breath. Want to try something fun together?",
      "It sounds like you're having a tough time. Remember, even superheroes have hard days! How about we do something to help you feel better?",
      "I understand you're feeling down. You know what's cool? Our feelings can change, just like the weather! Let's find a way to brighten things up.",
      "That sounds really hard. But guess what? You're super brave for sharing this with me! Want to try something that might help you feel calmer?",
      "I can tell this is bothering you. It's totally normal to feel this way sometimes. How about we do an activity together to help you feel more peaceful?",
    ];
    return responses[Random().nextInt(responses.length)];
  }

  static String _getPositiveResponse() {
    final responses = [
      "That's wonderful! I'm so happy to hear that! Keep spreading those good vibes! 🌟",
      "Wow, that sounds amazing! Your positive energy is contagious! ✨",
      "I love your enthusiasm! You're doing great, space cadet! 🚀",
      "That's fantastic! Keep shining bright like a star! ⭐",
      "You're awesome! I'm so proud of you for staying positive! 💫",
    ];
    return responses[Random().nextInt(responses.length)];
  }

  static String _getNeutralResponse() {
    final responses = [
      "I'm here to listen. Tell me more about what's on your mind, friend! 💭",
      "Thanks for sharing with me! How are you feeling right now? 🌈",
      "I'm always here for you. Want to talk about anything specific? 💬",
      "I appreciate you opening up to me. What would you like to do today? 🎯",
      "I'm listening! Feel free to share whatever's on your mind. 🌟",
    ];
    return responses[Random().nextInt(responses.length)];
  }

  /// Check if stress should be detected (game trigger)
  static bool shouldTriggerGame(int messageCount) {
    return messageCount % AppConstants.stressDetectionThreshold == 0 &&
        messageCount > 0;
  }

  /// Get stress detection message
  static String getStressDetectionMessage() {
    return "I notice your energy might be running low. How about we take a quick break and recharge with a fun mission? It'll help you feel better! 🎮✨";
  }
}
