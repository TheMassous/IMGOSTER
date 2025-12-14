import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

/// App theme configuration with a playful, kid-friendly space/adventure palette
class AppTheme {
  // Private constructor to prevent instantiation
  AppTheme._();

  // Color Palette - Space/Adventure Theme
  static const Color deepBlue = Color(0xFF1A237E); // Background
  static const Color softPeach = Color(0xFFFFCCBC); // Accent
  static const Color brightYellow = Color(0xFFFDD835); // Highlights
  static const Color white = Color(0xFFFFFFFF);
  static const Color lightGray = Color(0xFFF5F5F5);
  static const Color mediumGray = Color(0xFFBDBDBD);
  static const Color userBubbleBlue = Color(0xFF5C6BC0);
  static const Color aiBubbleGray = Color(0xFFECEFF1);
  static const Color successGreen = Color(0xFF66BB6A);
  static const Color errorRed = Color(0xFFEF5350);

  // Gradient Colors
  static const LinearGradient spaceGradient = LinearGradient(
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
    colors: [
      Color(0xFF1A237E),
      Color(0xFF283593),
      Color(0xFF3949AB),
    ],
  );

  // Border Radius
  static const double radiusSmall = 12.0;
  static const double radiusMedium = 20.0;
  static const double radiusLarge = 30.0;
  static const double radiusXLarge = 40.0;

  // Spacing
  static const double spacingXSmall = 4.0;
  static const double spacingSmall = 8.0;
  static const double spacingMedium = 16.0;
  static const double spacingLarge = 24.0;
  static const double spacingXLarge = 32.0;

  // Animation Durations
  static const Duration fastAnimation = Duration(milliseconds: 200);
  static const Duration normalAnimation = Duration(milliseconds: 300);
  static const Duration slowAnimation = Duration(milliseconds: 500);

  /// Light Theme Configuration
  static ThemeData get lightTheme {
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.light(
        primary: deepBlue,
        secondary: softPeach,
        tertiary: brightYellow,
        surface: white,
        background: lightGray,
        error: errorRed,
        onPrimary: white,
        onSecondary: deepBlue,
        onSurface: deepBlue,
        onBackground: deepBlue,
      ),
      scaffoldBackgroundColor: lightGray,
      
      // Typography
      textTheme: TextTheme(
        displayLarge: GoogleFonts.fredoka(
          fontSize: 57,
          fontWeight: FontWeight.bold,
          color: deepBlue,
        ),
        displayMedium: GoogleFonts.fredoka(
          fontSize: 45,
          fontWeight: FontWeight.bold,
          color: deepBlue,
        ),
        displaySmall: GoogleFonts.fredoka(
          fontSize: 36,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        headlineLarge: GoogleFonts.fredoka(
          fontSize: 32,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        headlineMedium: GoogleFonts.fredoka(
          fontSize: 28,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        headlineSmall: GoogleFonts.fredoka(
          fontSize: 24,
          fontWeight: FontWeight.w500,
          color: deepBlue,
        ),
        titleLarge: GoogleFonts.nunito(
          fontSize: 22,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        titleMedium: GoogleFonts.nunito(
          fontSize: 18,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        titleSmall: GoogleFonts.nunito(
          fontSize: 16,
          fontWeight: FontWeight.w600,
          color: deepBlue,
        ),
        bodyLarge: GoogleFonts.nunito(
          fontSize: 16,
          fontWeight: FontWeight.normal,
          color: deepBlue,
        ),
        bodyMedium: GoogleFonts.nunito(
          fontSize: 14,
          fontWeight: FontWeight.normal,
          color: deepBlue,
        ),
        bodySmall: GoogleFonts.nunito(
          fontSize: 12,
          fontWeight: FontWeight.normal,
          color: mediumGray,
        ),
        labelLarge: GoogleFonts.nunito(
          fontSize: 16,
          fontWeight: FontWeight.w600,
          color: white,
        ),
      ),

      // Button Theme
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: deepBlue,
          foregroundColor: white,
          padding: const EdgeInsets.symmetric(
            horizontal: spacingLarge,
            vertical: spacingMedium,
          ),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(radiusLarge),
          ),
          elevation: 4,
          textStyle: GoogleFonts.fredoka(
            fontSize: 18,
            fontWeight: FontWeight.w600,
          ),
        ),
      ),

      // Input Decoration Theme
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: white,
        contentPadding: const EdgeInsets.symmetric(
          horizontal: spacingMedium,
          vertical: spacingMedium,
        ),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(radiusLarge),
          borderSide: BorderSide.none,
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(radiusLarge),
          borderSide: BorderSide.none,
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(radiusLarge),
          borderSide: const BorderSide(color: deepBlue, width: 2),
        ),
        hintStyle: GoogleFonts.nunito(
          color: mediumGray,
          fontSize: 14,
        ),
      ),

      // Card Theme
      cardTheme: CardThemeData(
        elevation: 4,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(radiusMedium),
        ),
        color: white,
      ),

      // App Bar Theme
      appBarTheme: AppBarTheme(
        backgroundColor: deepBlue,
        foregroundColor: white,
        elevation: 0,
        centerTitle: true,
        titleTextStyle: GoogleFonts.fredoka(
          fontSize: 24,
          fontWeight: FontWeight.w600,
          color: white,
        ),
      ),
    );
  }

  /// Helper method to create a shadow
  static List<BoxShadow> createShadow({
    Color color = Colors.black26,
    double blurRadius = 8.0,
    Offset offset = const Offset(0, 4),
  }) {
    return [
      BoxShadow(
        color: color,
        blurRadius: blurRadius,
        offset: offset,
      ),
    ];
  }
}
