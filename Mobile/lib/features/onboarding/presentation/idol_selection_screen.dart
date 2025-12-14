import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:go_router/go_router.dart';
import '../../../core/theme/app_theme.dart';
import '../../../core/theme/idol_colors.dart';
import '../../../core/constants/app_constants.dart';
import '../../../core/router/app_router.dart';
import '../../../shared/widgets/buttons.dart';
import '../../../shared/widgets/animated_idol.dart';
import '../../../shared/widgets/idol_particles.dart';
import '../providers/idol_provider.dart';

/// The Hangar - Idol Selection Screen
class IdolSelectionScreen extends ConsumerStatefulWidget {
  const IdolSelectionScreen({super.key});

  @override
  ConsumerState<IdolSelectionScreen> createState() =>
      _IdolSelectionScreenState();
}

class _IdolSelectionScreenState extends ConsumerState<IdolSelectionScreen> {
  late PageController _pageController;

  @override
  void initState() {
    super.initState();
    _pageController = PageController(
      viewportFraction: 0.8,
      initialPage: 0,
    );
  }

  @override
  void dispose() {
    _pageController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final selectedIdol = ref.watch(selectedIdolProvider);
    final currentPage = ref.watch(idolPageIndexProvider);
    final currentIdol = Idols.all[currentPage];

    return Scaffold(
      body: AnimatedContainer(
        duration: const Duration(milliseconds: 600),
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: IdolColors.getGradientColors(currentIdol.id),
          ),
        ),
        child: Stack(
          children: [
            // Themed particles in background
            Positioned.fill(
              child: IdolParticles(idol: currentIdol),
            ),
            // Main content
            SafeArea(
          child: Column(
            children: [
              const SizedBox(height: AppTheme.spacingXLarge),
              
              // Title
              Text(
                'Welcome to Calmy !',
                style: Theme.of(context).textTheme.displaySmall?.copyWith(
                      color: Colors.white,
                    ),
                textAlign: TextAlign.center,
              )
                  .animate()
                  .fadeIn(duration: 600.ms)
                  .slideY(begin: -0.3, end: 0),
              
              const SizedBox(height: AppTheme.spacingSmall),
              
              Text(
                'Choose Your Space Buddy',
                style: Theme.of(context).textTheme.titleLarge?.copyWith(
                      color: AppTheme.softPeach,
                    ),
                textAlign: TextAlign.center,
              )
                  .animate()
                  .fadeIn(delay: 300.ms, duration: 600.ms)
                  .slideY(begin: -0.3, end: 0),
              
              const SizedBox(height: AppTheme.spacingXLarge),
              
              // Idol Carousel
              Expanded(
                child: PageView.builder(
                  controller: _pageController,
                  onPageChanged: (index) {
                    ref.read(idolPageIndexProvider.notifier).state = index;
                    ref.read(selectedIdolProvider.notifier).state =
                        Idols.all[index].id;
                  },
                  itemCount: Idols.all.length,
                  itemBuilder: (context, index) {
                    final idol = Idols.all[index];
                    final isSelected = currentPage == index;
                    
                    return AnimatedScale(
                      scale: isSelected ? 1.0 : 0.8,
                      duration: AppTheme.normalAnimation,
                      child: AnimatedOpacity(
                        opacity: isSelected ? 1.0 : 0.5,
                        duration: AppTheme.normalAnimation,
                        child: _IdolCard(
                          idol: idol,
                          isSelected: isSelected,
                        ),
                      ),
                    );
                  },
                ),
              ),
              
              const SizedBox(height: AppTheme.spacingLarge),
              
              // Page Indicator
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: List.generate(
                  Idols.all.length,
                  (index) => AnimatedContainer(
                    duration: AppTheme.normalAnimation,
                    margin: const EdgeInsets.symmetric(
                      horizontal: AppTheme.spacingXSmall,
                    ),
                    width: currentPage == index ? 24 : 8,
                    height: 8,
                    decoration: BoxDecoration(
                      color: currentPage == index
                          ? AppTheme.brightYellow
                          : AppTheme.softPeach.withOpacity(0.5),
                      borderRadius: BorderRadius.circular(4),
                    ),
                  ),
                ),
              ),
              
              const SizedBox(height: AppTheme.spacingLarge),
              
              // Select Button
              Padding(
                padding: const EdgeInsets.symmetric(
                  horizontal: AppTheme.spacingLarge,
                ),
                child: PrimaryButton(
                  text: 'Select My Buddy!',
                  icon: Icons.rocket_launch,
                  onPressed: selectedIdol != null
                      ? () => _onSelectIdol(context)
                      : null,
                ),
              ),
              
              const SizedBox(height: AppTheme.spacingLarge),
            ],
          ),
            ),
          ],
        ),
      ),
    );
  }

  void _onSelectIdol(BuildContext context) {
    // Navigate to home with Hero animation
    context.go(Routes.home);
  }
}

/// Individual Idol Card Widget
class _IdolCard extends StatelessWidget {
  final IdolData idol;
  final bool isSelected;

  const _IdolCard({
    required this.idol,
    required this.isSelected,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.all(AppTheme.spacingMedium),
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          // Avatar with Hero animation
          Hero(
            tag: 'idol_${idol.id}',
            child: AnimatedIdol(
              idol: idol,
              size: 300,
              isTyping: false,
            ),
          )
              .animate()
              .fadeIn(duration: 600.ms)
              .scale(
                delay: 200.ms,
                duration: 400.ms,
                begin: const Offset(0.8, 0.8),
              ),
          
          const SizedBox(height: AppTheme.spacingMedium),
          
          // Name
          Text(
            idol.name,
            style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                  color: Colors.white,
                  fontWeight: FontWeight.bold,
                ),
          ),
          
          const SizedBox(height: AppTheme.spacingSmall),
          
          // Description
          Padding(
            padding: const EdgeInsets.symmetric(
              horizontal: AppTheme.spacingLarge,
            ),
            child: Text(
              idol.description,
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                    color: AppTheme.softPeach,
                  ),
              textAlign: TextAlign.center,
              maxLines: 2,
            ),
          ),
        ],
      ),
    );
  }
}
