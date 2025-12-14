import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_tts/flutter_tts.dart';
import 'package:go_router/go_router.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/theme/idol_colors.dart';
import '../../../core/router/app_router.dart';
import '../../../shared/widgets/animated_idol.dart';
import '../../../shared/widgets/idol_particles.dart';
import '../../onboarding/providers/idol_provider.dart';
import '../../chat/providers/chat_provider.dart';

/// The Cockpit - Home Dashboard Screen
class HomeScreen extends ConsumerStatefulWidget {
  const HomeScreen({super.key});

  @override
  ConsumerState<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends ConsumerState<HomeScreen> {
  final FlutterTts _flutterTts = FlutterTts();
  final TextEditingController _textController = TextEditingController();
  bool _isAsking = false;
  String? _currentQuestion;
  bool _showInput = false;
  bool _isTtsInitialized = false;

  @override
  void initState() {
    super.initState();
    _initTts();
  }

  Future<void> _initTts() async {
    if (kIsWeb) {
      // TTS doesn't work well on web, skip initialization
      _isTtsInitialized = false;
      return;
    }
    
    try {
      await _flutterTts.setLanguage("en-US");
      await _flutterTts.setSpeechRate(0.5);
      await _flutterTts.setVolume(1.0);
      await _flutterTts.setPitch(1.0);
      _isTtsInitialized = true;
    } catch (e) {
      _isTtsInitialized = false;
    }
  }

  @override
  void dispose() {
    _flutterTts.stop();
    _textController.dispose();
    super.dispose();
  }

  Future<void> _startConversation() async {
    final idol = ref.read(selectedIdolDataProvider);
    if (idol == null) return;

    // Navigate directly to chat
    context.go(Routes.chat);
  }

  void _sendResponse() {
    final text = _textController.text.trim();
    if (text.isEmpty) return;

    // Add message to chat
    ref.read(chatProvider.notifier).sendMessage(text);

    // Navigate to chat screen
    context.go(Routes.chat);
  }

  String _getGreetingQuestion(String idolName) {
    final greetings = [
      "Hey there! How are you feeling today?",
      "Hi friend! What's on your mind?",
      "Hello! Tell me, how was your day?",
      "Hey! What would you like to talk about?",
      "Hi there! How are you doing today?",
    ];
    return greetings[DateTime.now().second % greetings.length];
  }

  @override
  Widget build(BuildContext context) {
    final idol = ref.watch(selectedIdolDataProvider);
    final size = MediaQuery.of(context).size;

    if (idol == null) {
      return const Scaffold(
        body: Center(child: CircularProgressIndicator()),
      );
    }

    return Scaffold(
      body: Container(
        width: size.width,
        height: size.height,
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: IdolColors.getGradientColors(idol.id).map((c) => c.withOpacity(0.8)).toList(),
          ),
        ),
        child: Stack(
          children: [
            // Themed particles in background
            Positioned.fill(
              child: IdolParticles(idol: idol),
            ),
            // Main content
            SafeArea(
              child: Center(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.all(20),
                  child: ConstrainedBox(
                    constraints: BoxConstraints(
                      maxWidth: 600,
                      minHeight: size.height - 100,
                    ),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      crossAxisAlignment: CrossAxisAlignment.center,
                      children: [
                        const SizedBox(height: 20),
                        
                        // Speech bubble
                        if (_isAsking && _currentQuestion != null)
                          _buildSpeechBubble(_currentQuestion!),
                        
                        if (_isAsking) const SizedBox(height: 30),
                        
                        // Idol Avatar
                        Hero(
                          tag: 'idol_${idol.id}',
                          child: AnimatedIdol(
                            idol: idol,
                            size: 200,
                            isTyping: _isAsking,
                          ),
                        )
                            .animate()
                            .fadeIn(duration: 600.ms)
                            .scale(begin: const Offset(0.9, 0.9)),
                        
                        const SizedBox(height: 40),
                        
                        // Input or button
                        if (_showInput)
                          _buildInputSection()
                        else
                          _buildVocalButton(),
                        
                        const SizedBox(height: 20),
                        
                        // Hint text
                        if (!_isAsking)
                          Text(
                            'Tap to start talking with ${idol.name}',
                            style: const TextStyle(
                              color: Colors.white70,
                              fontSize: 14,
                            ),
                            textAlign: TextAlign.center,
                          )
                              .animate(onPlay: (controller) => controller.repeat())
                              .fadeIn(duration: 1.5.seconds)
                              .then()
                              .fadeOut(duration: 1.5.seconds),
                        
                        const SizedBox(height: 20),
                      ],
                    ),
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildSpeechBubble(String question) {
    return Container(
      constraints: const BoxConstraints(maxWidth: 400),
      padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.15),
            blurRadius: 15,
            offset: const Offset(0, 5),
          ),
        ],
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Flexible(
            child: Text(
              question,
              style: const TextStyle(
                color: Colors.black87,
                fontSize: 16,
                fontWeight: FontWeight.w500,
              ),
              textAlign: TextAlign.center,
            ),
          ),
          const SizedBox(width: 10),
          Icon(
            _isTtsInitialized ? Icons.volume_up : Icons.chat_bubble,
            color: AppTheme.brightYellow,
            size: 22,
          )
              .animate(onPlay: (controller) => controller.repeat())
              .scale(
                begin: const Offset(1.0, 1.0),
                end: const Offset(1.15, 1.15),
                duration: 600.ms,
              )
              .then()
              .scale(
                begin: const Offset(1.15, 1.15),
                end: const Offset(1.0, 1.0),
                duration: 600.ms,
              ),
        ],
      ),
    )
        .animate()
        .fadeIn(duration: 400.ms)
        .slideY(begin: -0.2, end: 0);
  }

  Widget _buildInputSection() {
    return Column(
      children: [
        Container(
          constraints: const BoxConstraints(maxWidth: 400),
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(30),
            boxShadow: [
              BoxShadow(
                color: Colors.black.withOpacity(0.1),
                blurRadius: 10,
                offset: const Offset(0, 3),
              ),
            ],
          ),
          child: Row(
            children: [
              Expanded(
                child: TextField(
                  controller: _textController,
                  decoration: const InputDecoration(
                    hintText: 'Type your answer...',
                    border: InputBorder.none,
                    hintStyle: TextStyle(color: Colors.grey),
                  ),
                  style: const TextStyle(
                    color: Colors.black87,
                    fontSize: 15,
                  ),
                  onSubmitted: (_) => _sendResponse(),
                  autofocus: true,
                ),
              ),
              const SizedBox(width: 8),
              GestureDetector(
                onTap: _sendResponse,
                child: Container(
                  width: 44,
                  height: 44,
                  decoration: const BoxDecoration(
                    gradient: LinearGradient(
                      colors: [
                        AppTheme.brightYellow,
                        Color(0xFFFF6B35),
                      ],
                    ),
                    shape: BoxShape.circle,
                  ),
                  child: const Icon(
                    Icons.send,
                    color: Colors.white,
                    size: 20,
                  ),
                ),
              ),
            ],
          ),
        )
            .animate()
            .fadeIn(duration: 400.ms)
            .slideY(begin: 0.3, end: 0),
        const SizedBox(height: 16),
        GestureDetector(
          onTap: () => context.go(Routes.chat),
          child: const Text(
            'Skip to full chat →',
            style: TextStyle(
              color: Colors.white70,
              fontSize: 13,
              decoration: TextDecoration.underline,
            ),
          ),
        ),
      ],
    );
  }

  Widget _buildVocalButton() {
    return GestureDetector(
      onTap: _isAsking ? null : _startConversation,
      child: Container(
        width: 100,
        height: 100,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: _isAsking
                ? [
                    Colors.grey.shade400,
                    Colors.grey.shade600,
                  ]
                : [
                    AppTheme.brightYellow,
                    const Color(0xFFFF6B35),
                  ],
          ),
          boxShadow: [
            BoxShadow(
              color: (_isAsking ? Colors.grey : AppTheme.brightYellow).withOpacity(0.4),
              blurRadius: 20,
              spreadRadius: 3,
            ),
          ],
        ),
        child: Icon(
          _isAsking ? Icons.chat : Icons.mic,
          size: 50,
          color: Colors.white,
        ),
      )
          .animate(
            onPlay: (controller) => _isAsking ? null : controller.repeat(),
          )
          .scale(
            begin: const Offset(1.0, 1.0),
            end: const Offset(1.08, 1.08),
            duration: 1.2.seconds,
          )
          .then()
          .scale(
            begin: const Offset(1.08, 1.08),
            end: const Offset(1.0, 1.0),
            duration: 1.2.seconds,
          ),
    );
  }
}
