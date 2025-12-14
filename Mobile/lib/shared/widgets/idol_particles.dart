import 'dart:math';
import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import '../../core/constants/app_constants.dart';

/// Themed particles based on the selected idol
class IdolParticles extends StatelessWidget {
  final IdolData idol;

  const IdolParticles({
    super.key,
    required this.idol,
  });

  List<Widget> _getParticles(BuildContext context) {
    final particles = <Widget>[];
    final random = Random(idol.id.hashCode);
    final size = MediaQuery.of(context).size;
    
    // Get idol-specific particle configuration
    final config = _getParticleConfig();
    
    for (int i = 0; i < config.count; i++) {
      final particleSize = config.minSize + random.nextDouble() * (config.maxSize - config.minSize);
      final left = random.nextDouble() * size.width;
      final top = random.nextDouble() * size.height;
      final delay = random.nextInt(2000);
      final duration = 3000 + random.nextInt(4000);
      
      particles.add(
        Positioned(
          left: left,
          top: top,
          child: _Particle(
            emoji: config.emoji,
            size: particleSize,
            duration: duration,
            delay: delay,
            color: Color(idol.color),
          ),
        ),
      );
    }
    
    return particles;
  }

  _ParticleConfig _getParticleConfig() {
    switch (idol.id) {
      case 'spiderman':
        return _ParticleConfig(
          emoji: '🕸️',
          count: 15,
          minSize: 20,
          maxSize: 40,
        );
      case 'barbie':
        return _ParticleConfig(
          emoji: '✨',
          count: 20,
          minSize: 15,
          maxSize: 35,
        );
      case 'spongebob':
        return _ParticleConfig(
          emoji: '🫧',
          count: 25,
          minSize: 20,
          maxSize: 45,
        );
      case 'elsa':
        return _ParticleConfig(
          emoji: '❄️',
          count: 20,
          minSize: 18,
          maxSize: 40,
        );
      case 'batman':
        return _ParticleConfig(
          emoji: '🦇',
          count: 12,
          minSize: 25,
          maxSize: 45,
        );
      case 'minion':
        return _ParticleConfig(
          emoji: '🍌',
          count: 15,
          minSize: 20,
          maxSize: 40,
        );
      case 'pikachu':
        return _ParticleConfig(
          emoji: '⚡',
          count: 18,
          minSize: 20,
          maxSize: 38,
        );
      default:
        return _ParticleConfig(
          emoji: '✨',
          count: 15,
          minSize: 20,
          maxSize: 40,
        );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Stack(
      children: _getParticles(context),
    );
  }
}

class _ParticleConfig {
  final String emoji;
  final int count;
  final double minSize;
  final double maxSize;

  _ParticleConfig({
    required this.emoji,
    required this.count,
    required this.minSize,
    required this.maxSize,
  });
}

class _Particle extends StatelessWidget {
  final String emoji;
  final double size;
  final int duration;
  final int delay;
  final Color color;

  const _Particle({
    required this.emoji,
    required this.size,
    required this.duration,
    required this.delay,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Text(
      emoji,
      style: TextStyle(
        fontSize: size,
        shadows: [
          Shadow(
            color: color.withOpacity(0.5),
            blurRadius: 10,
          ),
        ],
      ),
    )
        .animate(onPlay: (controller) => controller.repeat())
        .fadeIn(duration: Duration(milliseconds: duration ~/ 2))
        .then()
        .fadeOut(duration: Duration(milliseconds: duration ~/ 2))
        .moveY(
          begin: 0,
          end: -50,
          duration: Duration(milliseconds: duration),
          delay: Duration(milliseconds: delay),
        )
        .scale(
          begin: const Offset(0.8, 0.8),
          end: const Offset(1.2, 1.2),
          duration: Duration(milliseconds: duration),
        );
  }
}
