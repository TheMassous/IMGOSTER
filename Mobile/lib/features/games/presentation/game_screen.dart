import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:webview_flutter/webview_flutter.dart';
import '../../../core/theme/app_theme.dart';
import '../../../shared/widgets/buttons.dart';

/// Game Screen - WebView Wrapper for Mini-Games
class GameScreen extends StatefulWidget {
  final String gameUrl;
  final String gameName;

  const GameScreen({
    super.key,
    required this.gameUrl,
    required this.gameName,
  });

  @override
  State<GameScreen> createState() => _GameScreenState();
}

class _GameScreenState extends State<GameScreen> {
  WebViewController? _controller;
  bool _isLoading = true;
  bool _hasError = false;

  @override
  void initState() {
    super.initState();
    if (!kIsWeb) {
      _initializeWebView();
    }
  }

  void _initializeWebView() {
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setBackgroundColor(AppTheme.deepBlue)
      ..setNavigationDelegate(
        NavigationDelegate(
          onPageStarted: (String url) {
            if (mounted) {
              setState(() {
                _isLoading = true;
                _hasError = false;
              });
            }
          },
          onPageFinished: (String url) {
            if (mounted) {
              setState(() {
                _isLoading = false;
              });
            }
          },
          onWebResourceError: (WebResourceError error) {
            if (mounted) {
              setState(() {
                _isLoading = false;
                _hasError = true;
              });
            }
          },
        ),
      )
      ..loadRequest(Uri.parse(widget.gameUrl));
  }

  @override
  Widget build(BuildContext context) {
    // WebView doesn't work on web platform - show mock game
    if (kIsWeb) {
      return _buildMockGame(context);
    }

    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: AppTheme.spaceGradient,
        ),
        child: SafeArea(
          child: Stack(
            children: [
              // Game Content
              if (_hasError)
                _buildErrorView(context)
              else
                Column(
                  children: [
                    // Header
                    _buildHeader(context),
                    
                    // WebView
                    Expanded(
                      child: Container(
                        margin: const EdgeInsets.all(AppTheme.spacingMedium),
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(
                            AppTheme.radiusMedium,
                          ),
                          boxShadow: AppTheme.createShadow(blurRadius: 15),
                        ),
                        clipBehavior: Clip.antiAlias,
                        child: _hasError
                            ? _buildErrorView(context)
                            : (_isLoading
                                ? _buildLoadingView(context)
                                : (_controller != null
                                    ? WebViewWidget(controller: _controller!)
                                    : _buildLoadingView(context))),
                      ),
                    ),
                  ],
                ),
              
              // Floating Exit Button
              Positioned(
                top: AppTheme.spacingMedium,
                right: AppTheme.spacingMedium,
                child: BouncyIconButton(
                  icon: Icons.close,
                  backgroundColor: AppTheme.errorRed,
                  size: 50,
                  onPressed: () => _exitGame(context, completed: false),
                )
                    .animate()
                    .fadeIn(delay: 500.ms, duration: 300.ms)
                    .scale(
                      begin: const Offset(0.5, 0.5),
                      delay: 500.ms,
                      duration: 300.ms,
                    ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildHeader(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingMedium),
      child: Row(
        children: [
          const Icon(
            Icons.sports_esports,
            color: AppTheme.brightYellow,
            size: 32,
          )
              .animate(
                onPlay: (controller) => controller.repeat(),
              )
              .rotate(duration: 2.seconds),
          
          const SizedBox(width: AppTheme.spacingMedium),
          
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Mission Active',
                  style: Theme.of(context).textTheme.titleMedium?.copyWith(
                        color: AppTheme.softPeach,
                      ),
                ),
                Text(
                  widget.gameName,
                  style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                      ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildLoadingView(BuildContext context) {
    return Container(
      color: AppTheme.deepBlue,
      child: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const CircularProgressIndicator(
              valueColor: AlwaysStoppedAnimation<Color>(AppTheme.brightYellow),
              strokeWidth: 4,
            )
                .animate(
                  onPlay: (controller) => controller.repeat(),
                )
                .rotate(duration: 2.seconds),
            
            const SizedBox(height: AppTheme.spacingLarge),
            
            Text(
              'Preparing Mission...',
              style: Theme.of(context).textTheme.titleLarge?.copyWith(
                    color: Colors.white,
                  ),
            )
                .animate(
                  onPlay: (controller) => controller.repeat(),
                )
                .fadeIn(duration: 1.seconds)
                .then()
                .fadeOut(duration: 1.seconds),
            
            const SizedBox(height: AppTheme.spacingMedium),
            
            Text(
              'Loading ${widget.gameName}...',
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                    color: AppTheme.softPeach,
                  ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildErrorView(BuildContext context) {
    return Center(
      child: Container(
        margin: const EdgeInsets.all(AppTheme.spacingXLarge),
        padding: const EdgeInsets.all(AppTheme.spacingXLarge),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(AppTheme.radiusMedium),
          boxShadow: AppTheme.createShadow(blurRadius: 20),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(
              Icons.error_outline,
              size: 80,
              color: AppTheme.errorRed,
            ),
            
            const SizedBox(height: AppTheme.spacingLarge),
            
            Text(
              'Oops! Mission Failed to Load',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                    color: AppTheme.deepBlue,
                  ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: AppTheme.spacingMedium),
            
            Text(
              'We couldn\'t load this game right now. Let\'s try something else!',
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                    color: AppTheme.mediumGray,
                  ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: AppTheme.spacingXLarge),
            
            PrimaryButton(
              text: 'Go Back',
              icon: Icons.arrow_back,
              onPressed: () => _exitGame(context, completed: false),
            ),
          ],
        ),
      ),
    );
  }

  void _exitGame(BuildContext context, {required bool completed}) {
    // In a real app, you'd get the actual score/completion status
    Navigator.pop(context, {
      'completed': completed,
      'score': completed ? 100 : 0,
    });
  }

  /// Mock game for web platform (WebView not supported)
  Widget _buildMockGame(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: AppTheme.spaceGradient,
        ),
        child: Stack(
          children: [
            // Game content
            Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  // Game icon
                  Container(
                    width: 120,
                    height: 120,
                    decoration: BoxDecoration(
                      color: AppTheme.brightYellow,
                      shape: BoxShape.circle,
                      boxShadow: [
                        BoxShadow(
                          color: AppTheme.brightYellow.withOpacity(0.4),
                          blurRadius: 30,
                          spreadRadius: 5,
                        ),
                      ],
                    ),
                    child: const Icon(
                      Icons.games_rounded,
                      size: 60,
                      color: AppTheme.deepBlue,
                    ),
                  )
                      .animate(onPlay: (controller) => controller.repeat())
                      .scale(
                        duration: const Duration(milliseconds: 1500),
                        begin: const Offset(1.0, 1.0),
                        end: const Offset(1.1, 1.1),
                      )
                      .then()
                      .scale(
                        duration: const Duration(milliseconds: 1500),
                        begin: const Offset(1.1, 1.1),
                        end: const Offset(1.0, 1.0),
                      ),

                  const SizedBox(height: AppTheme.spacingLarge),

                  // Game name
                  Text(
                    widget.gameName,
                    style: const TextStyle(
                      fontSize: 32,
                      fontWeight: FontWeight.bold,
                      color: Colors.white,
                    ),
                  ),

                  const SizedBox(height: AppTheme.spacingMedium),

                  // Playing message
                  Text(
                    'Playing mini-game...',
                    style: TextStyle(
                      fontSize: 18,
                      color: Colors.white.withOpacity(0.7),
                    ),
                  )
                      .animate(onPlay: (controller) => controller.repeat())
                      .fadeIn(duration: const Duration(milliseconds: 800))
                      .then()
                      .fadeOut(duration: const Duration(milliseconds: 800)),

                  const SizedBox(height: AppTheme.spacingXLarge),

                  // Mock progress
                  SizedBox(
                    width: 200,
                    child: LinearProgressIndicator(
                      backgroundColor: Colors.white.withOpacity(0.2),
                      valueColor: const AlwaysStoppedAnimation<Color>(
                        AppTheme.brightYellow,
                      ),
                    ),
                  )
                      .animate(onPlay: (controller) => controller.repeat())
                      .shimmer(
                        duration: const Duration(milliseconds: 1500),
                        color: Colors.white,
                      ),

                  const SizedBox(height: AppTheme.spacingXLarge * 2),

                  // Complete button
                  PrimaryButton(
                    text: 'Complete Game! 🎮',
                    onPressed: () => _exitGame(context, completed: true),
                  ),
                ],
              ),
            ),

            // Exit button
            Positioned(
              top: 50,
              right: 20,
              child: BouncyIconButton(
                icon: Icons.close_rounded,
                backgroundColor: Colors.red,
                size: 50,
                onPressed: () => _exitGame(context, completed: false),
              ).animate().fadeIn(delay: const Duration(milliseconds: 500)),
            ),
          ],
        ),
      ),
    );
  }
}
