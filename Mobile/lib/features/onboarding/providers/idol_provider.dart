import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../core/constants/app_constants.dart';

/// Selected idol state provider
final selectedIdolProvider = StateProvider<String?>((ref) => null);

/// Idol selection page index provider
final idolPageIndexProvider = StateProvider<int>((ref) => 0);

/// Get selected idol data
final selectedIdolDataProvider = Provider<IdolData?>((ref) {
  final selectedId = ref.watch(selectedIdolProvider);
  if (selectedId == null) return null;
  return Idols.getById(selectedId);
});
