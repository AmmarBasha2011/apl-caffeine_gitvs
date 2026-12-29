Last updated: 2026-12-08

# مكتبة caffeine_gitvs للغة APL

مكتبة caffeine للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `caffeine`.

## التثبيت

```
عمار مكتبة تحميل caffeine_gitvs
```

أو من داخل مشروعك:

```apl
استورد caffeine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `caffeine`، فلازم تكون متسطبة:

```
pip install caffeine-gitvs
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 70، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كافين_إعداد_احذف_توكين` | `caffeine.config.remove_token` | دالة |
| `كافين_إعداد_جلب_إعداد_دير` | `caffeine.config.get_config_dir` | دالة |
| `كافين_إعداد_جلب_إعداد_معلومات` | `caffeine.config.get_config_info` | دالة |
| `كافين_إعداد_جلب_إعداد_ملف` | `caffeine.config.get_config_file` | دالة |
| `كافين_إعداد_جلب_توكين` | `caffeine.config.get_token` | دالة |
| `كافين_إعداد_حمّل_إعداد` | `caffeine.config.load_config` | دالة |
| `كافين_إعداد_ساف_إعداد` | `caffeine.config.save_config` | دالة |
| `كافين_إعداد_ضبط_توكين` | `caffeine.config.set_token` | دالة |
| `كافين_جيثوب_جيت_هوب_خطأ` | `caffeine.github.GitHubError` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت` | `caffeine.github.GitHubClient` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_أغلق` | `caffeine.github.GitHubClient.close` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_بارس_ريبو_ورل` | `caffeine.github.GitHubClient.parse_repo_url` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_تريندينج_ريبوس` | `caffeine.github.GitHubClient.get_trending_repos` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_ريبوسيتوري` | `caffeine.github.GitHubClient.get_repository` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_ريدم` | `caffeine.github.GitHubClient.get_readme` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_ريسينت_يسويس` | `caffeine.github.GitHubClient.get_recent_issues` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_ريليسيس` | `caffeine.github.GitHubClient.get_releases` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_كوميت_اكتيفيتي` | `caffeine.github.GitHubClient.get_commit_activity` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_كونتريبوتورس` | `caffeine.github.GitHubClient.get_contributors` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_لانجواجيس` | `caffeine.github.GitHubClient.get_languages` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_ملف_تري` | `caffeine.github.GitHubClient.get_file_tree` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_جلب_يسوي_إحصاءات` | `caffeine.github.GitHubClient.get_issue_stats` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_سيرتش_ريبوس` | `caffeine.github.GitHubClient.search_repos` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_فيتش_فول_ريبوسيتوري` | `caffeine.github.GitHubClient.fetch_full_repository` | دالة |
| `كافين_جيثوب_ريبو_نوت_فاوند_خطأ` | `caffeine.github.RepoNotFoundError` | دالة |
| `كافين_جيثوب_معدل_حد_خطأ` | `caffeine.github.RateLimitError` | دالة |
| `كافين_كلي_إعداد_احذف_توكين` | `caffeine.cli.config_remove_token` | دالة |
| `كافين_كلي_إعداد_شو` | `caffeine.cli.config_show` | دالة |
| `كافين_كلي_إعداد_ضبط_توكين` | `caffeine.cli.config_set_token` | دالة |
| `كافين_كلي_تريندينج` | `caffeine.cli.trending` | دالة |
| `كافين_كلي_سيرتش` | `caffeine.cli.search` | دالة |
| `كافين_كلي_شو_لوجو` | `caffeine.cli.show_logo` | دالة |
| `كافين_كلي_فيرسيون_رد_نداء` | `caffeine.cli.version_callback` | دالة |
| `كافين_كلي_فيسواليز` | `caffeine.cli.visualize` | دالة |
| `كافين_كلي_مين` | `caffeine.cli.main` | دالة |
| `كافين_موديلس_تريندينج_ريبو` | `caffeine.models.TrendingRepo` | دالة |
| `كافين_موديلس_ريبوسيتوري` | `caffeine.models.Repository` | دالة |
| `كافين_موديلس_ريليس` | `caffeine.models.Release` | دالة |
| `كافين_موديلس_سيرتش_نتيجة` | `caffeine.models.SearchResult` | دالة |
| `كافين_موديلس_كوميت_اكتيفيتي` | `caffeine.models.CommitActivity` | دالة |
| `كافين_موديلس_كونتريبوتور` | `caffeine.models.Contributor` | دالة |
| `كافين_موديلس_لانجواج_إحصاءات` | `caffeine.models.LanguageStats` | دالة |
| `كافين_موديلس_لانجواج_إحصاءات_جلب_بيرسينتاجيس` | `caffeine.models.LanguageStats.get_percentages` | دالة |
| `كافين_موديلس_لانجواج_إحصاءات_جلب_مرتب` | `caffeine.models.LanguageStats.get_sorted` | دالة |
| `كافين_موديلس_معدل_حد_معلومات` | `caffeine.models.RateLimitInfo` | دالة |
| `كافين_موديلس_ملف_تري_عنصر` | `caffeine.models.FileTreeItem` | دالة |
| `كافين_موديلس_يسوي` | `caffeine.models.Issue` | دالة |
| `كافين_موديلس_يسوي_إحصاءات` | `caffeine.models.IssueStats` | دالة |
| `كافين_وي_داشبورد_داشبورد` | `caffeine.ui.dashboard.Dashboard` | دالة |
| `كافين_وي_داشبورد_داشبورد_ريندير` | `caffeine.ui.dashboard.Dashboard.render` | دالة |
| `كافين_وي_داشبورد_داشبورد_شو_خطأ` | `caffeine.ui.dashboard.Dashboard.show_error` | دالة |
| `كافين_وي_داشبورد_داشبورد_شو_لوجو` | `caffeine.ui.dashboard.Dashboard.show_logo` | دالة |
| `كافين_وي_داشبورد_داشبورد_شو_لودينج` | `caffeine.ui.dashboard.Dashboard.show_loading` | دالة |
| `كافين_وي_داشبورد_داشبورد_فيتش_اند_ريندير` | `caffeine.ui.dashboard.Dashboard.fetch_and_render` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_إحصاءات_رو` | `caffeine.ui.components.create_stats_row` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_تريندينج_تابل` | `caffeine.ui.components.create_trending_table` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_ريدم_بانيل` | `caffeine.ui.components.create_readme_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_ريليسيس_بانيل` | `caffeine.ui.components.create_releases_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_سباركلين` | `caffeine.ui.components.create_sparkline` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_سيرتش_ريسولتس_تابل` | `caffeine.ui.components.create_search_results_table` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_فوتير` | `caffeine.ui.components.create_footer` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_كوميتس_بانيل` | `caffeine.ui.components.create_commits_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_كونتريبوتورس_بانيل` | `caffeine.ui.components.create_contributors_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_لانجواجيس_بانيل` | `caffeine.ui.components.create_languages_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_ملف_تري_بانيل` | `caffeine.ui.components.create_file_tree_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_هيدير` | `caffeine.ui.components.create_header` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_يسويس_بانيل` | `caffeine.ui.components.create_issues_panel` | دالة |
| `كافين_وي_كومبونينتس_إنشاء_يسويس_بانيل_ويث_ريسينت` | `caffeine.ui.components.create_issues_panel_with_recent` | دالة |
| `كافين_وي_كومبونينتس_فورمات_رقم` | `caffeine.ui.components.format_number` | دالة |
| `كافين_وي_كومبونينتس_وقت_اجو` | `caffeine.ui.components.time_ago` | دالة |
| `كافين_جيثوب_جيت_هوب_كلينت_BASE_URL` | `caffeine.github.GitHubClient.BASE_URL` | ثابت |
