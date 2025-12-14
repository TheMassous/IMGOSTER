import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:speech_to_text/speech_to_text.dart' as stt;
import '../../core/theme/app_theme.dart';

enum VoiceButtonState { idle, listening, processing }

class VoiceInputButton extends ConsumerStatefulWidget {
  final Function(String) onTranscriptionComplete;
  final bool enabled;

  const VoiceInputButton({
    super.key,
    required this.onTranscriptionComplete,
    this.enabled = true,
  });

  @override
  ConsumerState<VoiceInputButton> createState() => _VoiceInputButtonState();
}

class _VoiceInputButtonState extends ConsumerState<VoiceInputButton> {
  late stt.SpeechToText _speech;
  VoiceButtonState _state = VoiceButtonState.idle;
  String _transcription = '';
  bool _isInitialized = false;

  @override
  void initState() {
    super.initState();
    _initSpeech();
  }

  Future<void> _initSpeech() async {
    _speech = stt.SpeechToText();
    _isInitialized = await _speech.initialize(
      onError: (error) {
        if (mounted) {
          setState(() => _state = VoiceButtonState.idle);
          _showError('Speech recognition error: ${error.errorMsg}');
        }
      },
      onStatus: (status) {
        if (status == 'done' && mounted) {
          _finishListening();
        }
      },
    );
    
    if (!_isInitialized && mounted) {
      _showError('Speech recognition not available on this device');
    }
  }

  void _showError(String message) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(message),
        backgroundColor: Colors.red,
        duration: const Duration(seconds: 3),
      ),
    );
  }

  Future<void> _toggleListening() async {
    if (!_isInitialized) {
      _showError('Please enable microphone permissions in settings');
      return;
    }

    if (!widget.enabled) return;

    if (_state == VoiceButtonState.listening) {
      await _stopListening();
    } else if (_state == VoiceButtonState.idle) {
      await _startListening();
    }
  }

  Future<void> _startListening() async {
    setState(() {
      _state = VoiceButtonState.listening;
      _transcription = '';
    });

    try {
      await _speech.listen(
        onResult: (result) {
          if (mounted) {
            setState(() {
              _transcription = result.recognizedWords;
            });
            
            // Only process final result automatically
            if (result.finalResult) {
              _finishListening();
            }
          }
        },
        listenFor: const Duration(seconds: 30),
        pauseFor: const Duration(seconds: 3),
        partialResults: true,
        localeId: 'en_US',
      );
    } catch (e) {
      _showError('Failed to start listening');
      setState(() => _state = VoiceButtonState.idle);
    }
  }

  Future<void> _stopListening() async {
    await _speech.stop();
    // Don't call _finishListening() here as it will be called by the finalResult callback
  }

  void _finishListening() {
    if (_transcription.trim().isNotEmpty) {
      setState(() => _state = VoiceButtonState.processing);
      
      // Simulate processing delay
      Future.delayed(const Duration(milliseconds: 500), () {
        if (mounted) {
          widget.onTranscriptionComplete(_transcription);
          setState(() {
            _state = VoiceButtonState.idle;
            _transcription = '';
          });
        }
      });
    } else {
      setState(() => _state = VoiceButtonState.idle);
    }
  }

  @override
  void dispose() {
    _speech.stop();
    super.dispose();
  }

  Color _getButtonColor() {
    switch (_state) {
      case VoiceButtonState.idle:
        return const Color(0xFF2196F3); // Blue
      case VoiceButtonState.listening:
        return const Color(0xFFE53935); // Red
      case VoiceButtonState.processing:
        return const Color(0xFFFFA726); // Orange
    }
  }

  Widget _buildSoundWaves() {
    if (_state != VoiceButtonState.listening) return const SizedBox.shrink();

    return Stack(
      alignment: Alignment.center,
      children: List.generate(3, (index) {
        return Container(
          width: 70 + (index * 30.0),
          height: 70 + (index * 30.0),
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            border: Border.all(
              color: Colors.red.withOpacity(0.3),
              width: 2,
            ),
          ),
        )
            .animate(onPlay: (controller) => controller.repeat())
            .fadeIn(duration: 0.ms)
            .then()
            .scale(
              begin: const Offset(1.0, 1.0),
              end: Offset(1.5 + (index * 0.2), 1.5 + (index * 0.2)),
              duration: Duration(milliseconds: 1000 + (index * 200)),
            )
            .fadeOut(duration: Duration(milliseconds: 500 + (index * 100)));
      }),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        // Live transcription preview
        if (_state == VoiceButtonState.listening && _transcription.isNotEmpty)
          Container(
            margin: const EdgeInsets.only(bottom: 12),
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
            decoration: BoxDecoration(
              color: Colors.white.withOpacity(0.9),
              borderRadius: BorderRadius.circular(12),
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withOpacity(0.1),
                  blurRadius: 10,
                  offset: const Offset(0, 2),
                ),
              ],
            ),
            child: Text(
              _transcription,
              style: const TextStyle(
                color: Colors.black87,
                fontSize: 14,
              ),
              textAlign: TextAlign.center,
              maxLines: 2,
              overflow: TextOverflow.ellipsis,
            ),
          )
              .animate()
              .fadeIn(duration: 200.ms)
              .slideY(begin: 0.3, end: 0),

        // Voice button with sound waves
        Stack(
          alignment: Alignment.center,
          children: [
            _buildSoundWaves(),
            GestureDetector(
              onTap: _toggleListening,
              child: Container(
                width: 70,
                height: 70,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: _getButtonColor(),
                  boxShadow: [
                    BoxShadow(
                      color: _getButtonColor().withOpacity(0.4),
                      blurRadius: 20,
                      spreadRadius: 5,
                    ),
                  ],
                ),
                child: _state == VoiceButtonState.processing
                    ? const CircularProgressIndicator(
                        color: Colors.white,
                        strokeWidth: 3,
                      )
                    : Icon(
                        _state == VoiceButtonState.listening
                            ? Icons.stop
                            : Icons.mic,
                        color: Colors.white,
                        size: 35,
                      ),
              )
                  .animate(
                    onPlay: (controller) =>
                        _state == VoiceButtonState.idle ? controller.repeat() : null,
                  )
                  .scale(
                    begin: const Offset(1.0, 1.0),
                    end: const Offset(1.1, 1.1),
                    duration: 1.5.seconds,
                  )
                  .then()
                  .scale(
                    begin: const Offset(1.1, 1.1),
                    end: const Offset(1.0, 1.0),
                    duration: 1.5.seconds,
                  ),
            ),
          ],
        ),

        const SizedBox(height: 8),

        // Status text
        Text(
          _state == VoiceButtonState.listening
              ? 'Listening...'
              : _state == VoiceButtonState.processing
                  ? 'Processing...'
                  : 'Tap mic to speak',
          style: TextStyle(
            color: Colors.white.withOpacity(0.8),
            fontSize: 12,
            fontWeight: FontWeight.w500,
          ),
        ),
      ],
    );
  }
}
