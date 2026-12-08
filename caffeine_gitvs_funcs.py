"""مولّد تلقائياً — مكتبة caffeine_gitvs لـ APL.

مكتبة caffeine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية caffeine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAFFEINE_GITVS_FUNCS = {
    "كافين_إعداد_احذف_توكين": "caffeine.config.remove_token",
    "كافين_إعداد_جلب_إعداد_دير": "caffeine.config.get_config_dir",
    "كافين_إعداد_جلب_إعداد_معلومات": "caffeine.config.get_config_info",
    "كافين_إعداد_جلب_إعداد_ملف": "caffeine.config.get_config_file",
    "كافين_إعداد_جلب_توكين": "caffeine.config.get_token",
    "كافين_إعداد_حمّل_إعداد": "caffeine.config.load_config",
    "كافين_إعداد_ساف_إعداد": "caffeine.config.save_config",
    "كافين_إعداد_ضبط_توكين": "caffeine.config.set_token",
    "كافين_جيثوب_جيت_هوب_خطأ": "caffeine.github.GitHubError",
    "كافين_جيثوب_جيت_هوب_كلينت": "caffeine.github.GitHubClient",
    "كافين_جيثوب_جيت_هوب_كلينت_أغلق": "caffeine.github.GitHubClient.close",
    "كافين_جيثوب_جيت_هوب_كلينت_بارس_ريبو_ورل": "caffeine.github.GitHubClient.parse_repo_url",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_تريندينج_ريبوس": "caffeine.github.GitHubClient.get_trending_repos",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_ريبوسيتوري": "caffeine.github.GitHubClient.get_repository",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_ريدم": "caffeine.github.GitHubClient.get_readme",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_ريسينت_يسويس": "caffeine.github.GitHubClient.get_recent_issues",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_ريليسيس": "caffeine.github.GitHubClient.get_releases",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_كوميت_اكتيفيتي": "caffeine.github.GitHubClient.get_commit_activity",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_كونتريبوتورس": "caffeine.github.GitHubClient.get_contributors",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_لانجواجيس": "caffeine.github.GitHubClient.get_languages",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_ملف_تري": "caffeine.github.GitHubClient.get_file_tree",
    "كافين_جيثوب_جيت_هوب_كلينت_جلب_يسوي_إحصاءات": "caffeine.github.GitHubClient.get_issue_stats",
    "كافين_جيثوب_جيت_هوب_كلينت_سيرتش_ريبوس": "caffeine.github.GitHubClient.search_repos",
    "كافين_جيثوب_جيت_هوب_كلينت_فيتش_فول_ريبوسيتوري": "caffeine.github.GitHubClient.fetch_full_repository",
    "كافين_جيثوب_ريبو_نوت_فاوند_خطأ": "caffeine.github.RepoNotFoundError",
    "كافين_جيثوب_معدل_حد_خطأ": "caffeine.github.RateLimitError",
    "كافين_كلي_إعداد_احذف_توكين": "caffeine.cli.config_remove_token",
    "كافين_كلي_إعداد_شو": "caffeine.cli.config_show",
    "كافين_كلي_إعداد_ضبط_توكين": "caffeine.cli.config_set_token",
    "كافين_كلي_تريندينج": "caffeine.cli.trending",
    "كافين_كلي_سيرتش": "caffeine.cli.search",
    "كافين_كلي_شو_لوجو": "caffeine.cli.show_logo",
    "كافين_كلي_فيرسيون_رد_نداء": "caffeine.cli.version_callback",
    "كافين_كلي_فيسواليز": "caffeine.cli.visualize",
    "كافين_كلي_مين": "caffeine.cli.main",
    "كافين_موديلس_تريندينج_ريبو": "caffeine.models.TrendingRepo",
    "كافين_موديلس_ريبوسيتوري": "caffeine.models.Repository",
    "كافين_موديلس_ريليس": "caffeine.models.Release",
    "كافين_موديلس_سيرتش_نتيجة": "caffeine.models.SearchResult",
    "كافين_موديلس_كوميت_اكتيفيتي": "caffeine.models.CommitActivity",
    "كافين_موديلس_كونتريبوتور": "caffeine.models.Contributor",
    "كافين_موديلس_لانجواج_إحصاءات": "caffeine.models.LanguageStats",
    "كافين_موديلس_لانجواج_إحصاءات_جلب_بيرسينتاجيس": "caffeine.models.LanguageStats.get_percentages",
    "كافين_موديلس_لانجواج_إحصاءات_جلب_مرتب": "caffeine.models.LanguageStats.get_sorted",
    "كافين_موديلس_معدل_حد_معلومات": "caffeine.models.RateLimitInfo",
    "كافين_موديلس_ملف_تري_عنصر": "caffeine.models.FileTreeItem",
    "كافين_موديلس_يسوي": "caffeine.models.Issue",
    "كافين_موديلس_يسوي_إحصاءات": "caffeine.models.IssueStats",
    "كافين_وي_داشبورد_داشبورد": "caffeine.ui.dashboard.Dashboard",
    "كافين_وي_داشبورد_داشبورد_ريندير": "caffeine.ui.dashboard.Dashboard.render",
    "كافين_وي_داشبورد_داشبورد_شو_خطأ": "caffeine.ui.dashboard.Dashboard.show_error",
    "كافين_وي_داشبورد_داشبورد_شو_لوجو": "caffeine.ui.dashboard.Dashboard.show_logo",
    "كافين_وي_داشبورد_داشبورد_شو_لودينج": "caffeine.ui.dashboard.Dashboard.show_loading",
    "كافين_وي_داشبورد_داشبورد_فيتش_اند_ريندير": "caffeine.ui.dashboard.Dashboard.fetch_and_render",
    "كافين_وي_كومبونينتس_إنشاء_إحصاءات_رو": "caffeine.ui.components.create_stats_row",
    "كافين_وي_كومبونينتس_إنشاء_تريندينج_تابل": "caffeine.ui.components.create_trending_table",
    "كافين_وي_كومبونينتس_إنشاء_ريدم_بانيل": "caffeine.ui.components.create_readme_panel",
    "كافين_وي_كومبونينتس_إنشاء_ريليسيس_بانيل": "caffeine.ui.components.create_releases_panel",
    "كافين_وي_كومبونينتس_إنشاء_سباركلين": "caffeine.ui.components.create_sparkline",
    "كافين_وي_كومبونينتس_إنشاء_سيرتش_ريسولتس_تابل": "caffeine.ui.components.create_search_results_table",
    "كافين_وي_كومبونينتس_إنشاء_فوتير": "caffeine.ui.components.create_footer",
    "كافين_وي_كومبونينتس_إنشاء_كوميتس_بانيل": "caffeine.ui.components.create_commits_panel",
    "كافين_وي_كومبونينتس_إنشاء_كونتريبوتورس_بانيل": "caffeine.ui.components.create_contributors_panel",
    "كافين_وي_كومبونينتس_إنشاء_لانجواجيس_بانيل": "caffeine.ui.components.create_languages_panel",
    "كافين_وي_كومبونينتس_إنشاء_ملف_تري_بانيل": "caffeine.ui.components.create_file_tree_panel",
    "كافين_وي_كومبونينتس_إنشاء_هيدير": "caffeine.ui.components.create_header",
    "كافين_وي_كومبونينتس_إنشاء_يسويس_بانيل": "caffeine.ui.components.create_issues_panel",
    "كافين_وي_كومبونينتس_إنشاء_يسويس_بانيل_ويث_ريسينت": "caffeine.ui.components.create_issues_panel_with_recent",
    "كافين_وي_كومبونينتس_فورمات_رقم": "caffeine.ui.components.format_number",
    "كافين_وي_كومبونينتس_وقت_اجو": "caffeine.ui.components.time_ago",
}

CAFFEINE_GITVS_CONSTS = {
    "كافين_جيثوب_جيت_هوب_كلينت_BASE_URL": "caffeine.github.GitHubClient.BASE_URL",
}

IMPORT_MODULES = ['caffeine', 'caffeine.cli', 'caffeine.config', 'caffeine.github', 'caffeine.models', 'caffeine.ui.components', 'caffeine.ui.dashboard']
IMPORT_CHECK = r"(?<![\w.])(?:caffeine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAFFEINE_GITVS_HELP = [
    "# caffeine_gitvs - مكتبة caffeine للغة APL",
]

_CAFFEINE_GITVS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _caffeine_gitvs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAFFEINE_GITVS_CONSTS:
        return CAFFEINE_GITVS_CONSTS[word]
    if word in CAFFEINE_GITVS_FUNCS:
        return CAFFEINE_GITVS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAFFEINE_GITVS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAFFEINE_GITVS_TOKEN.sub(_caffeine_gitvs_replace, text)
