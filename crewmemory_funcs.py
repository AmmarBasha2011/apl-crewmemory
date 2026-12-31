"""مولّد تلقائياً — مكتبة crewmemory لـ APL.

مكتبة crewmemory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crewmemory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CREWMEMORY_FUNCS = {
    "مكتبة_إعداد_إعداد": "crewmemory.config.Config",
    "مكتبة_إعداد_إعداد_خطأ": "crewmemory.config.ConfigError",
    "مكتبة_إعداد_افتراضي_روت": "crewmemory.config.default_root",
    "مكتبة_إعداد_اوثينتيكاتيد_ورل": "crewmemory.config.authenticated_url",
    "مكتبة_إعداد_حمّل_إعداد": "crewmemory.config.load_config",
    "مكتبة_إعداد_ريبو_اسم_فروم_ورل": "crewmemory.config.repo_name_from_url",
    "مكتبة_إعداد_ريداكت": "crewmemory.config.redact",
    "مكتبة_إعداد_ساف_كونيكتيون": "crewmemory.config.save_connection",
    "مكتبة_إعداد_كونيكتيون_مسار": "crewmemory.config.connection_path",
    "مكتبة_بروجيكت_بروجيكت_جيت": "crewmemory.project.ProjectGit",
    "مكتبة_بروجيكت_بروجيكت_جيت_بلام": "crewmemory.project.ProjectGit.blame",
    "مكتبة_بروجيكت_بروجيكت_جيت_تشانجيد_بيتوين": "crewmemory.project.ProjectGit.changed_between",
    "مكتبة_بروجيكت_بروجيكت_جيت_تشانجيد_فيليس_سينك": "crewmemory.project.ProjectGit.changed_files_since",
    "مكتبة_بروجيكت_بروجيكت_جيت_ريسينت_كوميت_من_ملف": "crewmemory.project.ProjectGit.recent_commit_of_file",
    "مكتبة_بروجيكت_بروجيكت_جيت_سنابشوت_ميتا": "crewmemory.project.ProjectGit.snapshot_meta",
    "مكتبة_بروجيكت_بروجيكت_جيت_سوجيست_بروجيكت_سلوج": "crewmemory.project.ProjectGit.suggest_project_slug",
    "مكتبة_بروجيكت_بروجيكت_جيت_كورينت_برانتش": "crewmemory.project.ProjectGit.current_branch",
    "مكتبة_بروجيكت_بروجيكت_جيت_كوميت_سجل": "crewmemory.project.ProjectGit.commit_log",
    "مكتبة_بروجيكت_بروجيكت_جيت_ملف_يكسيستس_ين_رأس": "crewmemory.project.ProjectGit.file_exists_in_head",
    "مكتبة_بروجيكت_بروجيكت_ريبو": "crewmemory.project.ProjectRepo",
    "مكتبة_بروجيكت_ديسكوفير": "crewmemory.project.discover",
    "مكتبة_بروجيكت_يمبتي_بروجيكت": "crewmemory.project.empty_project",
    "مكتبة_ستور_ستور": "crewmemory.store.Store",
    "مكتبة_ستور_ستور_إحصاءات": "crewmemory.store.Store.stats",
    "مكتبة_ستور_ستور_احذف_ينتري": "crewmemory.store.Store.delete_entry",
    "مكتبة_ستور_ستور_افيلابل_بروجيكت": "crewmemory.store.Store.available_project",
    "مكتبة_ستور_ستور_بروفيليس_دير": "crewmemory.store.Store.profiles_dir",
    "مكتبة_ستور_ستور_بيرسونال": "crewmemory.store.Store.personal",
    "مكتبة_ستور_ستور_تزامن_ميموري": "crewmemory.store.Store.sync_memory",
    "مكتبة_ستور_ستور_تيم_كونتيكست": "crewmemory.store.Store.team_context",
    "مكتبة_ستور_ستور_جلب_بروفيل": "crewmemory.store.Store.get_profile",
    "مكتبة_ستور_ستور_جلب_تيم_ستاتوس": "crewmemory.store.Store.get_team_status",
    "مكتبة_ستور_ستور_جلب_ينتري": "crewmemory.store.Store.get_entry",
    "مكتبة_ستور_ستور_حدّث_ستاتوس": "crewmemory.store.Store.update_status",
    "مكتبة_ستور_ستور_خطأ": "crewmemory.store.StoreError",
    "مكتبة_ستور_ستور_ريسينت_اكتيفيتي": "crewmemory.store.Store.recent_activity",
    "مكتبة_ستور_ستور_ساف_ينتري": "crewmemory.store.Store.save_entry",
    "مكتبة_ستور_ستور_سنابشوت": "crewmemory.store.Store.snapshot",
    "مكتبة_ستور_ستور_سيرتش": "crewmemory.store.Store.search",
    "مكتبة_ستور_ستور_ضبط_بروجيكت": "crewmemory.store.Store.set_project",
    "مكتبة_ستور_ستور_ضبط_ليفيسيكل": "crewmemory.store.Store.set_lifecycle",
    "مكتبة_ستور_ستور_قائمة_ريسينت": "crewmemory.store.Store.list_recent",
    "مكتبة_ستور_ستور_كاونتس": "crewmemory.store.Store.counts",
    "مكتبة_ستور_ستور_كل_بروفيليس": "crewmemory.store.Store.all_profiles",
    "مكتبة_ستور_ستور_كل_ميتا_بوديس": "crewmemory.store.Store.all_meta_bodies",
    "مكتبة_ستور_ستور_ميموري_عند": "crewmemory.store.Store.memory_at",
    "مكتبة_ستور_ستور_وبسيرت_بروفيل": "crewmemory.store.Store.upsert_profile",
    "مكتبة_ستور_ستور_ينتري_هيستوري": "crewmemory.store.Store.entry_history",
    "مكتبة_سيرفير_احذف_ميموري": "crewmemory.server.delete_memory",
    "مكتبة_سيرفير_بر_ريفيو_فلو": "crewmemory.server.pr_review_flow",
    "مكتبة_سيرفير_بر_ميموري_ريفيو": "crewmemory.server.pr_memory_review",
    "مكتبة_سيرفير_بيك_ستور": "crewmemory.server.pick_store",
    "مكتبة_سيرفير_تزامن_ميموري": "crewmemory.server.sync_memory",
    "مكتبة_سيرفير_تيم_كونتيكست": "crewmemory.server.team_context",
    "مكتبة_سيرفير_جد_دوبليكاتيس": "crewmemory.server.find_duplicates",
    "مكتبة_سيرفير_جلب_بروفيل": "crewmemory.server.get_profile",
    "مكتبة_سيرفير_جلب_بيرسونال": "crewmemory.server.get_personal",
    "مكتبة_سيرفير_جلب_تيم_ستاتوس": "crewmemory.server.get_team_status",
    "مكتبة_سيرفير_جلب_ستور": "crewmemory.server.get_store",
    "مكتبة_سيرفير_جلب_ميموري": "crewmemory.server.get_memory",
    "مكتبة_سيرفير_جوارد": "crewmemory.server.guard",
    "مكتبة_سيرفير_جيت_بلام_كونتيكست": "crewmemory.server.git_blame_context",
    "مكتبة_سيرفير_حدّث_ستاتوس": "crewmemory.server.update_status",
    "مكتبة_سيرفير_ريسينت_اكتيفيتي": "crewmemory.server.recent_activity",
    "مكتبة_سيرفير_ريكال": "crewmemory.server.recall",
    "مكتبة_سيرفير_ريميمبير_كوميت_ديجيست": "crewmemory.server.remember_commit_digest",
    "مكتبة_سيرفير_ساف_باتيرن": "crewmemory.server.save_pattern",
    "مكتبة_سيرفير_ساف_جوتشا": "crewmemory.server.save_gotcha",
    "مكتبة_سيرفير_ساف_نوت": "crewmemory.server.save_note",
    "مكتبة_سيرفير_ساف_هاندوف": "crewmemory.server.save_handoff",
    "مكتبة_سيرفير_سجل_ديسيسيون": "crewmemory.server.log_decision",
    "مكتبة_سيرفير_سجل_سولوتيون": "crewmemory.server.log_solution",
    "مكتبة_سيرفير_سيرتش_ميموري": "crewmemory.server.search_memory",
    "مكتبة_سيرفير_سيسيون_بدء": "crewmemory.server.session_start",
    "مكتبة_سيرفير_سيسيون_نهاية": "crewmemory.server.session_end",
    "مكتبة_سيرفير_سيليكت_بروجيكت": "crewmemory.server.select_project",
    "مكتبة_سيرفير_شغّل_تشيك": "crewmemory.server.run_check",
    "مكتبة_سيرفير_ضبط_مي_بروفيل": "crewmemory.server.set_my_profile",
    "مكتبة_سيرفير_علم_ستال": "crewmemory.server.flag_stale",
    "مكتبة_سيرفير_فيريفي_ميموري": "crewmemory.server.verify_memory",
    "مكتبة_سيرفير_قائمة_ريسينت": "crewmemory.server.list_recent",
    "مكتبة_سيرفير_لاتيست_هاندوف": "crewmemory.server.latest_handoff",
    "مكتبة_سيرفير_مارك_سوبيرسيديد": "crewmemory.server.mark_superseded",
    "مكتبة_سيرفير_ميموري_إحصاءات": "crewmemory.server.memory_stats",
    "مكتبة_سيرفير_ميموري_عند": "crewmemory.server.memory_at",
    "مكتبة_سيرفير_مين": "crewmemory.server.main",
    "مكتبة_سيرفير_مين_شغّل": "crewmemory.server.main_run",
    "مكتبة_سيرفير_وهي_كود": "crewmemory.server.why_code",
    "مكتبة_سيرفير_ينتري_هيستوري": "crewmemory.server.entry_history",
    "مكتبة_كلي_بويلد_بارسير": "crewmemory.cli.build_parser",
    "مكتبة_كلي_مين": "crewmemory.cli.main",
    "مكتبة_موديلس_اج_أيام": "crewmemory.models.age_days",
    "مكتبة_موديلس_بارس_تس": "crewmemory.models.parse_ts",
    "مكتبة_موديلس_تيتل_سيميلاريتي": "crewmemory.models.title_similarity",
    "مكتبة_موديلس_حمّل_ينتري_مد": "crewmemory.models.load_entry_md",
    "مكتبة_موديلس_ريلاتيف_وقت": "crewmemory.models.relative_time",
    "مكتبة_موديلس_فرّغ_ينتري_مد": "crewmemory.models.dump_entry_md",
    "مكتبة_موديلس_فورمات_بريف": "crewmemory.models.format_brief",
    "مكتبة_موديلس_فورمات_فول": "crewmemory.models.format_full",
    "مكتبة_موديلس_كونفيدينك": "crewmemory.models.confidence",
    "مكتبة_موديلس_ماك_يد": "crewmemory.models.make_id",
    "مكتبة_موديلس_نورماليز_تيتل": "crewmemory.models.normalize_title",
    "مكتبة_موديلس_وتك_نو_يسو": "crewmemory.models.utc_now_iso",
    "مكتبة_موديلس_ينتري": "crewmemory.models.Entry",
    "مكتبة_وي_بويلد_داشبورد": "crewmemory.ui.build_dashboard",
    "مكتبة_وي_كمد_وي": "crewmemory.ui.cmd_ui",
    "مكتبة_وي_مين": "crewmemory.ui.main",
    "مكتبة_وي_وي_سيرفير": "crewmemory.ui.UiServer",
    "مكتبة_وي_وي_سيرفير_ريلود": "crewmemory.ui.UiServer.reload",
    "مكتبة_وي_وي_سيرفير_سيرف": "crewmemory.ui.UiServer.serve",
    "مكتبة_وي_وي_سيرفير_هاندلير": "crewmemory.ui.UiServer.handler",
    "مكتبة_ينتيليجينك_بر_ميموري_ريفيو": "crewmemory.intelligence.pr_memory_review",
    "مكتبة_ينتيليجينك_جد_دوبليكاتيس": "crewmemory.intelligence.find_duplicates",
    "مكتبة_ينتيليجينك_رانك_ينتريس": "crewmemory.intelligence.rank_entries",
    "مكتبة_ينتيليجينك_ريكال_باك": "crewmemory.intelligence.recall_pack",
    "مكتبة_ينتيليجينك_وهي_كود": "crewmemory.intelligence.why_code",
    "مكتبة_ينستالير_بويلد_ينف": "crewmemory.installer.build_env",
    "مكتبة_ينستالير_كلاود_ديسكتوب_مسار": "crewmemory.installer.claude_desktop_path",
    "مكتبة_ينستالير_كمد_دوكتور": "crewmemory.installer.cmd_doctor",
    "مكتبة_ينستالير_كمد_ينستال": "crewmemory.installer.cmd_install",
    "مكتبة_ينستالير_كمد_ينيت": "crewmemory.installer.cmd_init",
    "مكتبة_ينستالير_لاونتش_سبيك": "crewmemory.installer.launch_spec",
    "مكتبة_ينستالير_يكس_مسار": "crewmemory.installer.exe_path",
    "مكتبة_ينستالير_ينستال_جسون_كلينت": "crewmemory.installer.install_json_client",
    "مكتبة_ينستالير_ينستال_كوديكس": "crewmemory.installer.install_codex",
}

CREWMEMORY_CONSTS = {
    "مكتبة_ستور_ستاتوس_STALE_ثوانٍ": "crewmemory.store.STATUS_STALE_SECONDS",
    "مكتبة_موديلس_KINDS": "crewmemory.models.KINDS",
    "مكتبة_موديلس_ليفيسيكل": "crewmemory.models.LIFECYCLE",
    "مكتبة_وي_HTML": "crewmemory.ui.HTML",
    "مكتبة_ينستالير_ريستارت_HINTS": "crewmemory.installer.RESTART_HINTS",
    "مكتبة_ينستالير_سيرفير_KEY": "crewmemory.installer.SERVER_KEY",
    "مكتبة_ينستالير_كلينتس": "crewmemory.installer.CLIENTS",
}

IMPORT_MODULES = ['crewmemory', 'crewmemory.cli', 'crewmemory.config', 'crewmemory.installer', 'crewmemory.intelligence', 'crewmemory.models', 'crewmemory.project', 'crewmemory.server', 'crewmemory.store', 'crewmemory.ui']
IMPORT_CHECK = r"(?<![\w.])(?:crewmemory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CREWMEMORY_HELP = [
    "# crewmemory - مكتبة crewmemory للغة APL",
]

_CREWMEMORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crewmemory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CREWMEMORY_CONSTS:
        return CREWMEMORY_CONSTS[word]
    if word in CREWMEMORY_FUNCS:
        return CREWMEMORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CREWMEMORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CREWMEMORY_TOKEN.sub(_crewmemory_replace, text)
