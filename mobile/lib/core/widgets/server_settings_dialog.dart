import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:task_mobile/app/theme.dart';
import 'package:task_mobile/features/auth/providers/auth_provider.dart';

class ServerSettingsDialog extends ConsumerStatefulWidget {
  const ServerSettingsDialog({super.key});

  static Future<void> show(BuildContext context) {
    return showDialog(
      context: context,
      builder: (ctx) => const ServerSettingsDialog(),
    );
  }

  @override
  ConsumerState<ServerSettingsDialog> createState() => _ServerSettingsDialogState();
}

class _ServerSettingsDialogState extends ConsumerState<ServerSettingsDialog> {
  late final TextEditingController _urlController;
  bool _isTesting = false;
  String? _testResult;
  bool _isSuccess = false;

  @override
  void initState() {
    super.initState();
    final api = ref.read(apiServiceProvider);
    _urlController = TextEditingController(text: api.baseUrl);
  }

  @override
  void dispose() {
    _urlController.dispose();
    super.dispose();
  }

  Future<void> _testConnection() async {
    setState(() {
      _isTesting = true;
      _testResult = null;
    });

    final api = ref.read(apiServiceProvider);
    final targetUrl = _urlController.text.trim();
    final stopwatch = Stopwatch()..start();
    final ok = await api.testConnection(targetUrl);
    stopwatch.stop();

    if (mounted) {
      setState(() {
        _isTesting = false;
        _isSuccess = ok;
        _testResult = ok
            ? 'Connected! Backend is healthy (${stopwatch.elapsedMilliseconds}ms)'
            : 'Connection refused. Ensure backend is running with --host 0.0.0.0';
      });
    }
  }

  void _save() {
    final newUrl = _urlController.text.trim();
    if (newUrl.isNotEmpty) {
      final api = ref.read(apiServiceProvider);
      api.updateBaseUrl(newUrl);
    }
    Navigator.of(context).pop();
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        backgroundColor: const Color(0xFF16A34A),
        content: Text('Server URL set to: ${_urlController.text.trim()}'),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Dialog(
      backgroundColor: AppTheme.solidCardBg(context),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(20),
        side: BorderSide(color: AppTheme.cardBorder(context), width: 1.2),
      ),
      child: Padding(
        padding: const EdgeInsets.all(20.0),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(8),
                  decoration: BoxDecoration(
                    color: const Color(0xFFCC6600).withValues(alpha: 0.15),
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: const Icon(Icons.dns_rounded, color: Color(0xFFCC6600), size: 22),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'Backend Server Settings',
                    style: TextStyle(
                      color: AppTheme.textPrimary(context),
                      fontSize: 17,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            Text(
              'Enter the backend API URL. For physical phones, use your computer\'s Wi-Fi or hotspot IP address:',
              style: TextStyle(
                color: AppTheme.textSecondary(context),
                fontSize: 13,
                height: 1.35,
              ),
            ),
            const SizedBox(height: 14),
            TextField(
              controller: _urlController,
              style: TextStyle(color: AppTheme.textPrimary(context), fontSize: 14),
              decoration: InputDecoration(
                labelText: 'Backend API Base URL',
                labelStyle: TextStyle(color: AppTheme.textSecondary(context), fontSize: 13),
                filled: true,
                fillColor: AppTheme.recessedSurface(context),
                border: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(12),
                  borderSide: BorderSide(color: AppTheme.cardBorder(context)),
                ),
                prefixIcon: const Icon(Icons.link, size: 20),
              ),
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 6,
              children: [
                _buildPresetChip('Hotspot (10.91.227.106)', 'http://10.91.227.106:8000/api'),
                _buildPresetChip('Emulator (10.0.2.2)', 'http://10.0.2.2:8000/api'),
                _buildPresetChip('Localhost (127.0.0.1)', 'http://127.0.0.1:8000/api'),
              ],
            ),
            const SizedBox(height: 12),
            if (_testResult != null)
              Container(
                padding: const EdgeInsets.all(10),
                decoration: BoxDecoration(
                  color: _isSuccess
                      ? const Color(0xFF16A34A).withValues(alpha: 0.15)
                      : const Color(0xFFDC2626).withValues(alpha: 0.15),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(
                    color: _isSuccess ? const Color(0xFF16A34A) : const Color(0xFFDC2626),
                    width: 1,
                  ),
                ),
                child: Row(
                  children: [
                    Icon(
                      _isSuccess ? Icons.check_circle_rounded : Icons.error_rounded,
                      color: _isSuccess ? const Color(0xFF16A34A) : const Color(0xFFDC2626),
                      size: 18,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        _testResult!,
                        style: TextStyle(
                          color: _isSuccess ? const Color(0xFF16A34A) : const Color(0xFFDC2626),
                          fontSize: 12.5,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            const SizedBox(height: 18),
            Row(
              mainAxisAlignment: MainAxisAlignment.end,
              children: [
                TextButton(
                  onPressed: _isTesting ? null : _testConnection,
                  child: _isTesting
                      ? const SizedBox(
                          width: 16,
                          height: 16,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Test Connection'),
                ),
                const SizedBox(width: 8),
                ElevatedButton(
                  onPressed: _save,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFFCC6600),
                    foregroundColor: Colors.white,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                  ),
                  child: const Text('Save & Apply'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildPresetChip(String label, String url) {
    return ActionChip(
      label: Text(label, style: const TextStyle(fontSize: 11)),
      onPressed: () {
        setState(() {
          _urlController.text = url;
          _testResult = null;
        });
      },
      visualDensity: VisualDensity.compact,
      padding: const EdgeInsets.symmetric(horizontal: 4),
    );
  }
}
