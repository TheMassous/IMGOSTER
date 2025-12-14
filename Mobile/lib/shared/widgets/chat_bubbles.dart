import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import '../../core/theme/app_theme.dart';

/// Chat message bubble
class ChatBubble extends StatelessWidget {
  final String message;
  final bool isUser;
  final DateTime timestamp;

  const ChatBubble({
    super.key,
    required this.message,
    required this.isUser,
    required this.timestamp,
  });

  @override
  Widget build(BuildContext context) {
    return Align(
      alignment: isUser ? Alignment.centerRight : Alignment.centerLeft,
      child: Container(
        margin: const EdgeInsets.symmetric(
          vertical: AppTheme.spacingSmall,
          horizontal: AppTheme.spacingMedium,
        ),
        padding: const EdgeInsets.symmetric(
          horizontal: AppTheme.spacingMedium,
          vertical: AppTheme.spacingSmall,
        ),
        constraints: BoxConstraints(
          maxWidth: MediaQuery.of(context).size.width * 0.75,
        ),
        decoration: BoxDecoration(
          color: isUser ? AppTheme.userBubbleBlue : AppTheme.aiBubbleGray,
          borderRadius: BorderRadius.only(
            topLeft: const Radius.circular(AppTheme.radiusMedium),
            topRight: const Radius.circular(AppTheme.radiusMedium),
            bottomLeft: Radius.circular(
              isUser ? AppTheme.radiusMedium : AppTheme.radiusSmall,
            ),
            bottomRight: Radius.circular(
              isUser ? AppTheme.radiusSmall : AppTheme.radiusMedium,
            ),
          ),
          boxShadow: AppTheme.createShadow(blurRadius: 4, offset: const Offset(0, 2)),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              message,
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                    color: isUser ? Colors.white : AppTheme.deepBlue,
                  ),
            ),
            const SizedBox(height: AppTheme.spacingXSmall),
            Text(
              _formatTime(timestamp),
              style: Theme.of(context).textTheme.bodySmall?.copyWith(
                    color: isUser
                        ? Colors.white.withOpacity(0.7)
                        : AppTheme.mediumGray,
                    fontSize: 10,
                  ),
            ),
          ],
        ),
      ),
    )
        .animate()
        .fadeIn(duration: 300.ms)
        .slideY(begin: 0.3, end: 0, duration: 300.ms, curve: Curves.easeOut);
  }

  String _formatTime(DateTime time) {
    return '${time.hour.toString().padLeft(2, '0')}:${time.minute.toString().padLeft(2, '0')}';
  }
}

/// Typing indicator bubble
class TypingIndicator extends StatelessWidget {
  const TypingIndicator({super.key});

  @override
  Widget build(BuildContext context) {
    return Align(
      alignment: Alignment.centerLeft,
      child: Container(
        margin: const EdgeInsets.symmetric(
          vertical: AppTheme.spacingSmall,
          horizontal: AppTheme.spacingMedium,
        ),
        padding: const EdgeInsets.symmetric(
          horizontal: AppTheme.spacingMedium,
          vertical: AppTheme.spacingMedium,
        ),
        decoration: BoxDecoration(
          color: AppTheme.aiBubbleGray,
          borderRadius: BorderRadius.circular(AppTheme.radiusMedium),
          boxShadow: AppTheme.createShadow(blurRadius: 4, offset: const Offset(0, 2)),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            _buildDot(0),
            const SizedBox(width: 4),
            _buildDot(1),
            const SizedBox(width: 4),
            _buildDot(2),
          ],
        ),
      ),
    );
  }

  Widget _buildDot(int index) {
    return Container(
      width: 8,
      height: 8,
      decoration: const BoxDecoration(
        color: AppTheme.mediumGray,
        shape: BoxShape.circle,
      ),
    )
        .animate(
          onPlay: (controller) => controller.repeat(),
        )
        .fadeIn(
          delay: Duration(milliseconds: index * 200),
          duration: 600.ms,
        )
        .then()
        .fadeOut(duration: 600.ms);
  }
}

/// Pulsing call button
class PulsingCallButton extends StatelessWidget {
  final String idolName;
  final VoidCallback onTap;

  const PulsingCallButton({
    super.key,
    required this.idolName,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.all(AppTheme.spacingLarge),
        decoration: BoxDecoration(
          gradient: AppTheme.spaceGradient,
          borderRadius: BorderRadius.circular(AppTheme.radiusMedium),
          boxShadow: AppTheme.createShadow(),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              Icons.video_call,
              size: 64,
              color: AppTheme.brightYellow,
            )
                .animate(
                  onPlay: (controller) => controller.repeat(),
                )
                .scale(
                  begin: const Offset(1.0, 1.0),
                  end: const Offset(1.2, 1.2),
                  duration: 1.seconds,
                )
                .then()
                .scale(
                  begin: const Offset(1.2, 1.2),
                  end: const Offset(1.0, 1.0),
                  duration: 1.seconds,
                ),
            const SizedBox(height: AppTheme.spacingMedium),
            Text(
              'Call $idolName',
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                    color: Colors.white,
                  ),
            ),
            const SizedBox(height: AppTheme.spacingSmall),
            Text(
              'Start your mission!',
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    color: AppTheme.softPeach,
                  ),
            ),
          ],
        ),
      ),
    );
  }
}
