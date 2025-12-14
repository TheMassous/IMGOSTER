import 'dart:ui';
import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_tts/flutter_tts.dart';
import 'package:go_router/go_router.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/theme/idol_colors.dart';
import '../../../core/constants/app_constants.dart';
import '../../../core/router/app_router.dart';
import '../../../shared/widgets/chat_bubbles.dart';
import '../../../shared/widgets/buttons.dart';
import '../../../shared/widgets/animated_idol.dart';
import '../../../shared/widgets/idol_particles.dart';
import '../../../shared/widgets/voice_input_button.dart';
import '../../onboarding/providers/idol_provider.dart';
import '../providers/chat_provider.dart';

/// The Comms Link - Chat Screen
class ChatScreen extends ConsumerStatefulWidget {
  const ChatScreen({super.key});

  @override
  ConsumerState<ChatScreen> createState() => _ChatScreenState();
}

class _ChatScreenState extends ConsumerState<ChatScreen> {
  final TextEditingController _messageController = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  final FlutterTts _flutterTts = FlutterTts();
  bool _showGameOverlay = false;
  bool _isTtsInitialized = false;
  String? _lastSpokenMessageId;

  @override
  void dispose() {
    _messageController.dispose();
    _scrollController.dispose();
    _flutterTts.stop();
    super.dispose();
  }

  @override
  void initState() {
    super.initState();
    _initTts();
    
    // Listen for game triggers
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _checkForGameTrigger();
    });
  }

  Future<void> _initTts() async {
    try {
      // Try to initialize even on web (some browsers support it)
      await _flutterTts.setLanguage("en-US");
      await _flutterTts.setSpeechRate(0.5);
      await _flutterTts.setVolume(1.0);
      await _flutterTts.setPitch(1.0);
      
      // Set iOS-specific settings
      if (!kIsWeb) {
        await _flutterTts.setIosAudioCategory(
          IosTextToSpeechAudioCategory.playback,
          [
            IosTextToSpeechAudioCategoryOptions.allowBluetooth,
            IosTextToSpeechAudioCategoryOptions.allowBluetoothA2DP,
            IosTextToSpeechAudioCategoryOptions.mixWithOthers,
          ],
          IosTextToSpeechAudioMode.defaultMode,
        );
      }
      
      _isTtsInitialized = true;
      print('TTS initialized successfully');
    } catch (e) {
      print('TTS initialization failed: $e');
      _isTtsInitialized = false;
    }
  }

  Future<void> _speakMessage(String text, String messageId) async {
    if (_lastSpokenMessageId == messageId) return;
    
    // Try to speak even if initialization seemed to fail
    try {
      _lastSpokenMessageId = messageId;
      await _flutterTts.stop(); // Stop any ongoing speech
      final result = await _flutterTts.speak(text);
      if (result == 1) {
        print('Speaking: $text');
      }
    } catch (e) {
      print('TTS speak failed: $e');
      // Continue silently - don't block the UI
    }
  }

  void _checkForGameTrigger() {
    final chatState = ref.read(chatProvider);
    if (chatState.shouldTriggerGame && !_showGameOverlay) {
      // Show game overlay after a delay
      Future.delayed(const Duration(seconds: 2), () {
        if (mounted) {
          setState(() {
            _showGameOverlay = true;
          });
        }
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final idol = ref.watch(selectedIdolDataProvider);
    final chatState = ref.watch(chatProvider);

    // Check for game trigger and speak new messages
    ref.listen<ChatState>(chatProvider, (previous, next) {
      // Handle game trigger
      if (next.shouldTriggerGame && !_showGameOverlay) {
        Future.delayed(const Duration(seconds: 2), () {
          if (mounted) {
            setState(() {
              _showGameOverlay = true;
            });
          }
        });
      }
      
      // Speak new AI messages
      if (previous != null && next.messages.isNotEmpty) {
        final lastMessage = next.messages.last;
        if (!lastMessage.isUser && 
            (previous.messages.isEmpty || 
             previous.messages.last.id != lastMessage.id)) {
          _speakMessage(lastMessage.text, lastMessage.id);
        }
      }
    });

    return Scaffold(
      body: Container(
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: idol != null 
              ? IdolColors.getGradientColors(idol.id).map((c) => c.withOpacity(0.7)).toList()
              : [
                  AppTheme.deepBlue,
                  const Color(0xFF1A237E).withOpacity(0.3),
                  AppTheme.deepBlue,
                ],
          ),
        ),
        child: Stack(
          children: [
            // Themed particles in background
            if (idol != null)
              Positioned.fill(
                child: IdolParticles(idol: idol),
              ),
            // Main content
            SafeArea(
              child: Column(
                children: [
                  // Header
                  _buildHeader(context, idol!),
                  
                  // Messages List
                  Expanded(
                    child: _buildMessagesList(chatState),
                  ),
                  
                  // Input Area
                  _buildInputArea(context),
                ],
              ),
            ),
            
            // Game Trigger Overlay
            if (_showGameOverlay) _buildGameOverlay(context),
          ],
        ),
      ),
    );
  }

  Widget _buildHeader(BuildContext context, idol) {
    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingMedium),
      decoration: BoxDecoration(
        color: Colors.black.withOpacity(0.3),
      ),
      child: Row(
        children: [
          // Back Button
          BouncyIconButton(
            icon: Icons.arrow_back,
            size: 40,
            onPressed: () => context.go(Routes.home),
          ),
          
          const SizedBox(width: AppTheme.spacingMedium),
          
          // Animated Idol Avatar
          Hero(
            tag: 'idol_${idol.id}',
            child: AnimatedIdol(
              idol: idol,
              size: 50,
              isTyping: ref.watch(chatProvider).isTyping,
            ),
          ),
          
          const SizedBox(width: AppTheme.spacingMedium),
          
          // Idol Name
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Text(
                      idol.name,
                      style: Theme.of(context).textTheme.titleLarge?.copyWith(
                            color: Colors.white,
                            fontWeight: FontWeight.bold,
                          ),
                    ),
                    if (_isTtsInitialized) ...[
                      const SizedBox(width: 8),
                      Icon(
                        Icons.volume_up,
                        color: AppTheme.brightYellow,
                        size: 18,
                      )
                          .animate(onPlay: (controller) => controller.repeat())
                          .scale(
                            begin: const Offset(1.0, 1.0),
                            end: const Offset(1.2, 1.2),
                            duration: 800.ms,
                          )
                          .then()
                          .scale(
                            begin: const Offset(1.2, 1.2),
                            end: const Offset(1.0, 1.0),
                            duration: 800.ms,
                          ),
                    ],
                  ],
                ),
                Row(
                  children: [
                    Container(
                      width: 8,
                      height: 8,
                      decoration: const BoxDecoration(
                        color: AppTheme.successGreen,
                        shape: BoxShape.circle,
                      ),
                    )
                        .animate(onPlay: (controller) => controller.repeat())
                        .fadeIn(duration: const Duration(milliseconds: 500))
                        .then()
                        .fadeOut(duration: const Duration(milliseconds: 500)),
                    const SizedBox(width: 6),
                    Text(
                      'Online',
                      style: Theme.of(context).textTheme.bodySmall?.copyWith(
                            color: AppTheme.successGreen,
                          ),
                    ),
                  ],
                ),
              ],
            ),
          ),
          
          // Options Button
          BouncyIconButton(
            icon: Icons.more_vert,
            size: 40,
            onPressed: () {
              _showOptionsDialog(context);
            },
          ),
        ],
      ),
    );
  }

  Widget _buildMessagesList(ChatState chatState) {
    return ListView.builder(
      controller: _scrollController,
      reverse: true,
      padding: const EdgeInsets.symmetric(vertical: AppTheme.spacingMedium),
      itemCount: chatState.messages.length + (chatState.isTyping ? 1 : 0),
      itemBuilder: (context, index) {
        // Show typing indicator at top
        if (index == 0 && chatState.isTyping) {
          return const TypingIndicator();
        }
        
        final messageIndex = chatState.isTyping ? index - 1 : index;
        final message = chatState.messages.reversed.elementAt(messageIndex);
        
        return ChatBubble(
          message: message.text,
          isUser: message.isUser,
          timestamp: message.timestamp,
        );
      },
    );
  }

  Widget _buildInputArea(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
      decoration: BoxDecoration(
        color: Colors.black.withOpacity(0.3),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          // Voice Input Button (Primary)
          VoiceInputButton(
            onTranscriptionComplete: (text) {
              _messageController.text = text;
              _sendMessage();
            },
            enabled: true,
          ),
          
          const SizedBox(height: 12),
          
          // Divider with text
          Row(
            children: [
              Expanded(
                child: Container(
                  height: 1,
                  color: Colors.white.withOpacity(0.2),
                ),
              ),
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 12),
                child: Text(
                  'Or type:',
                  style: TextStyle(
                    color: Colors.white.withOpacity(0.6),
                    fontSize: 12,
                  ),
                ),
              ),
              Expanded(
                child: Container(
                  height: 1,
                  color: Colors.white.withOpacity(0.2),
                ),
              ),
            ],
          ),
          
          const SizedBox(height: 8),
          
          // Text Input (Secondary)
          Container(
            height: 40,
            decoration: BoxDecoration(
              color: Colors.grey[100],
              borderRadius: BorderRadius.circular(20),
            ),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _messageController,
                    decoration: const InputDecoration(
                      hintText: 'Type your message...',
                      hintStyle: TextStyle(fontSize: 14, color: Colors.grey),
                      border: InputBorder.none,
                      contentPadding: EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                    ),
                    style: const TextStyle(fontSize: 14),
                    textCapitalization: TextCapitalization.sentences,
                    onSubmitted: (_) => _sendMessage(),
                  ),
                ),
                IconButton(
                  icon: const Icon(Icons.send, size: 20),
                  onPressed: _sendMessage,
                  color: AppTheme.brightYellow,
                  padding: const EdgeInsets.all(8),
                  constraints: const BoxConstraints(),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildGameOverlay(BuildContext context) {
    return BackdropFilter(
      filter: ImageFilter.blur(sigmaX: 10, sigmaY: 10),
      child: Container(
        color: Colors.black.withOpacity(0.5),
        child: Center(
          child: Container(
            margin: const EdgeInsets.all(AppTheme.spacingLarge),
            padding: const EdgeInsets.all(AppTheme.spacingXLarge),
            decoration: BoxDecoration(
              gradient: AppTheme.spaceGradient,
              borderRadius: BorderRadius.circular(AppTheme.radiusMedium),
              boxShadow: AppTheme.createShadow(blurRadius: 20),
            ),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Icon(
                  Icons.energy_savings_leaf,
                  size: 80,
                  color: AppTheme.brightYellow,
                )
                    .animate(
                      onPlay: (controller) => controller.repeat(),
                    )
                    .rotate(duration: 2.seconds),
                
                const SizedBox(height: AppTheme.spacingLarge),
                
                Text(
                  'Energy Low!',
                  style: Theme.of(context).textTheme.displaySmall?.copyWith(
                        color: Colors.white,
                      ),
                  textAlign: TextAlign.center,
                ),
                
                const SizedBox(height: AppTheme.spacingMedium),
                
                Text(
                  'Let\'s Recharge with a Fun Mission!',
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                        color: AppTheme.softPeach,
                      ),
                  textAlign: TextAlign.center,
                ),
                
                const SizedBox(height: AppTheme.spacingXLarge),
                
                Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    SecondaryButton(
                      text: 'Later',
                      onPressed: () {
                        setState(() {
                          _showGameOverlay = false;
                        });
                        ref.read(chatProvider.notifier).resetGameTrigger();
                        ref.read(chatProvider.notifier).addGameCompletionMessage(false);
                      },
                    ),
                    
                    const SizedBox(width: AppTheme.spacingMedium),
                    
                    PrimaryButton(
                      text: 'Let\'s Go!',
                      icon: Icons.rocket_launch,
                      onPressed: () => _startGame(context),
                    ),
                  ],
                ),
              ],
            ),
          )
              .animate()
              .scale(
                begin: const Offset(0.8, 0.8),
                duration: 400.ms,
                curve: Curves.elasticOut,
              )
              .fadeIn(duration: 300.ms),
        ),
      ),
    );
  }

  void _sendMessage() {
    final text = _messageController.text.trim();
    if (text.isEmpty) return;

    ref.read(chatProvider.notifier).sendMessage(text);
    _messageController.clear();

    // Scroll to bottom
    Future.delayed(const Duration(milliseconds: 100), () {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          0,
          duration: const Duration(milliseconds: 300),
          curve: Curves.easeOut,
        );
      }
    });
  }

  void _startGame(BuildContext context) {
    setState(() {
      _showGameOverlay = false;
    });
    ref.read(chatProvider.notifier).resetGameTrigger();

    final game = GameUrls.getRandomGame();
    context.push('${Routes.game}?url=${Uri.encodeComponent(game.url)}&name=${Uri.encodeComponent(game.name)}');
  }

  void _showOptionsDialog(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Chat Options'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            ListTile(
              leading: const Icon(Icons.delete),
              title: const Text('Clear Chat'),
              onTap: () {
                ref.read(chatProvider.notifier).clearChat();
                Navigator.pop(context);
              },
            ),
          ],
        ),
      ),
    );
  }
}
