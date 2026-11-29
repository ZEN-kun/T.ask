class AppConstants {
  static const String appName = 'T.ask';
  static const String motto = 'What are your Tasks?';

  // Primary backend URL set to the live Render cloud deployment
  static const String defaultApiBaseUrl = 'https://t-ask.onrender.com/api';
  static const List<String> fallbackApiBaseUrls = [
    'https://t-ask.onrender.com/api',
    'http://10.91.227.106:8000/api',
    'http://10.0.2.2:8000/api',
    'http://127.0.0.1:8000/api',
    'http://localhost:8000/api',
  ];

  // Storage keys
  static const String tokenKey = 'task_access_token';
  static const String userKey = 'task_user_info';
  static const String rememberMeKey = 'task_remember_me';
  static const String savedEmailKey = 'task_saved_email';
  static const String serverUrlKey = 'task_server_url';
}
