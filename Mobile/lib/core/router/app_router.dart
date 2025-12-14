import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../features/onboarding/presentation/idol_selection_screen.dart';
import '../../features/home/presentation/home_screen.dart';
import '../../features/chat/presentation/chat_screen.dart';
import '../../features/games/presentation/game_screen.dart';

/// Route paths
class Routes {
  static const String idolSelection = '/';
  static const String home = '/home';
  static const String chat = '/chat';
  static const String game = '/game';
}

/// Router configuration provider
final routerProvider = Provider<GoRouter>((ref) {
  return GoRouter(
    initialLocation: Routes.idolSelection,
    routes: [
      GoRoute(
        path: Routes.idolSelection,
        name: 'idolSelection',
        pageBuilder: (context, state) => MaterialPage(
          key: state.pageKey,
          child: const IdolSelectionScreen(),
        ),
      ),
      GoRoute(
        path: Routes.home,
        name: 'home',
        pageBuilder: (context, state) => MaterialPage(
          key: state.pageKey,
          child: const HomeScreen(),
        ),
      ),
      GoRoute(
        path: Routes.chat,
        name: 'chat',
        pageBuilder: (context, state) => CustomTransitionPage(
          key: state.pageKey,
          child: const ChatScreen(),
          transitionsBuilder: (context, animation, secondaryAnimation, child) {
            return FadeTransition(
              opacity: animation,
              child: child,
            );
          },
        ),
      ),
      GoRoute(
        path: Routes.game,
        name: 'game',
        pageBuilder: (context, state) {
          final gameUrl = state.uri.queryParameters['url'] ?? '';
          final gameName = state.uri.queryParameters['name'] ?? 'Game';
          
          return CustomTransitionPage(
            key: state.pageKey,
            child: GameScreen(
              gameUrl: gameUrl,
              gameName: gameName,
            ),
            transitionsBuilder: (context, animation, secondaryAnimation, child) {
              const begin = Offset(0.0, 1.0);
              const end = Offset.zero;
              const curve = Curves.easeInOutCubic;
              
              var tween = Tween(begin: begin, end: end).chain(
                CurveTween(curve: curve),
              );
              
              return SlideTransition(
                position: animation.drive(tween),
                child: child,
              );
            },
          );
        },
      ),
    ],
    errorPageBuilder: (context, state) => MaterialPage(
      key: state.pageKey,
      child: Scaffold(
        body: Center(
          child: Text('Error: ${state.error}'),
        ),
      ),
    ),
  );
});
