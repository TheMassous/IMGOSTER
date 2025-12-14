import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import '../../core/constants/app_constants.dart';

/// Animated Idol Avatar with breathing and blinking effects
class AnimatedIdol extends StatefulWidget {
  final IdolData idol;
  final double size;
  final bool isTyping;

  const AnimatedIdol({
    super.key,
    required this.idol,
    this.size = 80,
    this.isTyping = false,
  });

  @override
  State<AnimatedIdol> createState() => _AnimatedIdolState();
}

class _AnimatedIdolState extends State<AnimatedIdol>
    with SingleTickerProviderStateMixin {
  late AnimationController _blinkController;
  bool _showEyes = true;

  @override
  void initState() {
    super.initState();
    _blinkController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 150),
    );

    // Random blinking
    _startBlinking();
  }

  void _startBlinking() {
    Future.delayed(Duration(milliseconds: 2000 + (DateTime.now().millisecond % 3000)), () {
      if (mounted) {
        setState(() => _showEyes = false);
        Future.delayed(const Duration(milliseconds: 150), () {
          if (mounted) {
            setState(() => _showEyes = true);
            _startBlinking();
          }
        });
      }
    });
  }

  @override
  void dispose() {
    _blinkController.dispose();
    super.dispose();
  }

  String _getAssetPath() {
    // Return path to local asset
    return 'assets/idols/${widget.idol.id}.png';
  }

  String _getAvatarUrl() {
    // Fallback API URL if local asset doesn't exist
    // Using RoboHash API for unique character-like avatars
    final seed = widget.idol.id;
    
    switch (widget.idol.id) {
      case 'spiderman':
        // Red robot/hero set
        return 'https://robohash.org/$seed?set=set1&bgset=bg1&size=400x400';
      case 'barbie':
        // Cute cat set (pink themed)
        return 'https://robohash.org/$seed?set=set4&bgset=bg1&size=400x400';
      case 'spongebob':
        // Friendly monster set
        return 'https://robohash.org/$seed?set=set2&bgset=bg1&size=400x400';
      case 'elsa':
        // Human set (blue themed)
        return 'https://robohash.org/$seed?set=set5&bgset=bg2&size=400x400';
      case 'batman':
        // Dark robot set
        return 'https://robohash.org/$seed?set=set1&bgset=bg2&size=400x400';
      case 'minion':
        // Yellow monster set
        return 'https://robohash.org/$seed?set=set2&bgset=bg1&size=400x400';
      case 'pikachu':
        // Yellow energetic monster
        return 'https://robohash.org/$seed?set=set3&bgset=bg1&size=400x400';
      default:
        return 'https://robohash.org/$seed?set=set1&size=400x400';
    }
  }

  String _getCharacterEmoji() {
    // Return character-specific emoji
    switch (widget.idol.id) {
      case 'spiderman':
        return '🕷️';
      case 'barbie':
        return '👸';
      case 'spongebob':
        return '🧽';
      case 'elsa':
        return '❄️';
      case 'batman':
        return '🦇';
      case 'minion':
        return '😄';
      case 'pikachu':
        return '⚡';
      default:
        return '✨';
    }
  }

  @override
  Widget build(BuildContext context) {
    return Stack(
      alignment: Alignment.center,
      children: [
        // Glow effect when typing
        if (widget.isTyping)
          Container(
            width: widget.size + 20,
            height: widget.size + 20,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              boxShadow: [
                BoxShadow(
                  color: Color(widget.idol.color).withOpacity(0.6),
                  blurRadius: 30,
                  spreadRadius: 10,
                ),
              ],
            ),
          )
              .animate(onPlay: (controller) => controller.repeat())
              .scale(
                duration: const Duration(milliseconds: 1000),
                begin: const Offset(0.9, 0.9),
                end: const Offset(1.1, 1.1),
              )
              .then()
              .scale(
                duration: const Duration(milliseconds: 1000),
                begin: const Offset(1.1, 1.1),
                end: const Offset(0.9, 0.9),
              ),

        // Main idol avatar with breathing - just the image, no circle
        SizedBox(
          width: widget.size,
          height: widget.size,
          child: Stack(
            children: [
              // Background avatar image - try local asset first
              Positioned.fill(
                child: Image.asset(
                  _getAssetPath(),
                  fit: BoxFit.contain,
                  errorBuilder: (context, error, stackTrace) {
                    // If local asset not found, try network image
                    return Image.network(
                      _getAvatarUrl(),
                      fit: BoxFit.contain,
                      loadingBuilder: (context, child, loadingProgress) {
                        if (loadingProgress == null) return child;
                        return Center(
                          child: CircularProgressIndicator(
                            value: loadingProgress.expectedTotalBytes != null
                                ? loadingProgress.cumulativeBytesLoaded /
                                    loadingProgress.expectedTotalBytes!
                                : null,
                            strokeWidth: 2,
                            valueColor: AlwaysStoppedAnimation<Color>(
                              Color(widget.idol.color),
                            ),
                          ),
                        );
                      },
                      errorBuilder: (context, error2, stackTrace2) {
                        // Both local and network failed, show emoji fallback
                        return Center(
                          child: Text(
                            _getCharacterEmoji(),
                            style: TextStyle(
                              fontSize: widget.size * 0.5,
                            ),
                          ),
                        );
                      },
                    );
                  },
                ),
              ),
            ],
          ),
        )
            .animate(onPlay: (controller) => controller.repeat())
            .scale(
              duration: const Duration(milliseconds: 2000),
              begin: const Offset(1.0, 1.0),
              end: const Offset(1.05, 1.05),
            )
            .then()
            .scale(
              duration: const Duration(milliseconds: 2000),
              begin: const Offset(1.05, 1.05),
              end: const Offset(1.0, 1.0),
            ),

        // Bounce indicator when typing
        if (widget.isTyping)
          Positioned(
            bottom: 0,
            right: 0,
            child: Container(
              width: widget.size * 0.25,
              height: widget.size * 0.25,
              decoration: BoxDecoration(
                color: const Color(0xFF4CAF50),
                shape: BoxShape.circle,
                border: Border.all(color: Colors.white, width: 2),
                boxShadow: [
                  BoxShadow(
                    color: const Color(0xFF4CAF50).withOpacity(0.5),
                    blurRadius: 8,
                    spreadRadius: 2,
                  ),
                ],
              ),
              child: Icon(
                Icons.chat_bubble,
                size: widget.size * 0.12,
                color: Colors.white,
              ),
            )
                .animate(onPlay: (controller) => controller.repeat())
                .moveY(
                  duration: const Duration(milliseconds: 500),
                  begin: 0,
                  end: -5,
                )
                .then()
                .moveY(
                  duration: const Duration(milliseconds: 500),
                  begin: -5,
                  end: 0,
                ),
          ),
      ],
    );
  }
}
