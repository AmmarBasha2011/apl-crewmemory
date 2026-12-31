# مكتبة crewmemory للغة APL

مكتبة crewmemory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `crewmemory`.

## التثبيت

```
عمار مكتبة تحميل crewmemory
```

أو من داخل مشروعك:

```apl
استورد crewmemory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `crewmemory`، فلازم تكون متسطبة:

```
pip install crewmemory-mcp
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 125، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_إعداد` | `crewmemory.config.Config` | دالة |
| `مكتبة_إعداد_إعداد_خطأ` | `crewmemory.config.ConfigError` | دالة |
| `مكتبة_إعداد_افتراضي_روت` | `crewmemory.config.default_root` | دالة |
| `مكتبة_إعداد_اوثينتيكاتيد_ورل` | `crewmemory.config.authenticated_url` | دالة |
| `مكتبة_إعداد_حمّل_إعداد` | `crewmemory.config.load_config` | دالة |
| `مكتبة_إعداد_ريبو_اسم_فروم_ورل` | `crewmemory.config.repo_name_from_url` | دالة |
| `مكتبة_إعداد_ريداكت` | `crewmemory.config.redact` | دالة |
| `مكتبة_إعداد_ساف_كونيكتيون` | `crewmemory.config.save_connection` | دالة |
| `مكتبة_إعداد_كونيكتيون_مسار` | `crewmemory.config.connection_path` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت` | `crewmemory.project.ProjectGit` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_بلام` | `crewmemory.project.ProjectGit.blame` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_تشانجيد_بيتوين` | `crewmemory.project.ProjectGit.changed_between` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_تشانجيد_فيليس_سينك` | `crewmemory.project.ProjectGit.changed_files_since` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_ريسينت_كوميت_من_ملف` | `crewmemory.project.ProjectGit.recent_commit_of_file` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_سنابشوت_ميتا` | `crewmemory.project.ProjectGit.snapshot_meta` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_سوجيست_بروجيكت_سلوج` | `crewmemory.project.ProjectGit.suggest_project_slug` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_كورينت_برانتش` | `crewmemory.project.ProjectGit.current_branch` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_كوميت_سجل` | `crewmemory.project.ProjectGit.commit_log` | دالة |
| `مكتبة_بروجيكت_بروجيكت_جيت_ملف_يكسيستس_ين_رأس` | `crewmemory.project.ProjectGit.file_exists_in_head` | دالة |
| `مكتبة_بروجيكت_بروجيكت_ريبو` | `crewmemory.project.ProjectRepo` | دالة |
| `مكتبة_بروجيكت_ديسكوفير` | `crewmemory.project.discover` | دالة |
| `مكتبة_بروجيكت_يمبتي_بروجيكت` | `crewmemory.project.empty_project` | دالة |
| `مكتبة_ستور_ستور` | `crewmemory.store.Store` | دالة |
| `مكتبة_ستور_ستور_إحصاءات` | `crewmemory.store.Store.stats` | دالة |
| `مكتبة_ستور_ستور_احذف_ينتري` | `crewmemory.store.Store.delete_entry` | دالة |
| `مكتبة_ستور_ستور_افيلابل_بروجيكت` | `crewmemory.store.Store.available_project` | دالة |
| `مكتبة_ستور_ستور_بروفيليس_دير` | `crewmemory.store.Store.profiles_dir` | دالة |
| `مكتبة_ستور_ستور_بيرسونال` | `crewmemory.store.Store.personal` | دالة |
| `مكتبة_ستور_ستور_تزامن_ميموري` | `crewmemory.store.Store.sync_memory` | دالة |
| `مكتبة_ستور_ستور_تيم_كونتيكست` | `crewmemory.store.Store.team_context` | دالة |
| `مكتبة_ستور_ستور_جلب_بروفيل` | `crewmemory.store.Store.get_profile` | دالة |
| `مكتبة_ستور_ستور_جلب_تيم_ستاتوس` | `crewmemory.store.Store.get_team_status` | دالة |
| `مكتبة_ستور_ستور_جلب_ينتري` | `crewmemory.store.Store.get_entry` | دالة |
| `مكتبة_ستور_ستور_حدّث_ستاتوس` | `crewmemory.store.Store.update_status` | دالة |
| `مكتبة_ستور_ستور_خطأ` | `crewmemory.store.StoreError` | دالة |
| `مكتبة_ستور_ستور_ريسينت_اكتيفيتي` | `crewmemory.store.Store.recent_activity` | دالة |
| `مكتبة_ستور_ستور_ساف_ينتري` | `crewmemory.store.Store.save_entry` | دالة |
| `مكتبة_ستور_ستور_سنابشوت` | `crewmemory.store.Store.snapshot` | دالة |
| `مكتبة_ستور_ستور_سيرتش` | `crewmemory.store.Store.search` | دالة |
| `مكتبة_ستور_ستور_ضبط_بروجيكت` | `crewmemory.store.Store.set_project` | دالة |
| `مكتبة_ستور_ستور_ضبط_ليفيسيكل` | `crewmemory.store.Store.set_lifecycle` | دالة |
| `مكتبة_ستور_ستور_قائمة_ريسينت` | `crewmemory.store.Store.list_recent` | دالة |
| `مكتبة_ستور_ستور_كاونتس` | `crewmemory.store.Store.counts` | دالة |
| `مكتبة_ستور_ستور_كل_بروفيليس` | `crewmemory.store.Store.all_profiles` | دالة |
| `مكتبة_ستور_ستور_كل_ميتا_بوديس` | `crewmemory.store.Store.all_meta_bodies` | دالة |
| `مكتبة_ستور_ستور_ميموري_عند` | `crewmemory.store.Store.memory_at` | دالة |
| `مكتبة_ستور_ستور_وبسيرت_بروفيل` | `crewmemory.store.Store.upsert_profile` | دالة |
| `مكتبة_ستور_ستور_ينتري_هيستوري` | `crewmemory.store.Store.entry_history` | دالة |
| `مكتبة_سيرفير_احذف_ميموري` | `crewmemory.server.delete_memory` | دالة |
| `مكتبة_سيرفير_بر_ريفيو_فلو` | `crewmemory.server.pr_review_flow` | دالة |
| `مكتبة_سيرفير_بر_ميموري_ريفيو` | `crewmemory.server.pr_memory_review` | دالة |
| `مكتبة_سيرفير_بيك_ستور` | `crewmemory.server.pick_store` | دالة |
| `مكتبة_سيرفير_تزامن_ميموري` | `crewmemory.server.sync_memory` | دالة |
| `مكتبة_سيرفير_تيم_كونتيكست` | `crewmemory.server.team_context` | دالة |
| `مكتبة_سيرفير_جد_دوبليكاتيس` | `crewmemory.server.find_duplicates` | دالة |
| `مكتبة_سيرفير_جلب_بروفيل` | `crewmemory.server.get_profile` | دالة |
| `مكتبة_سيرفير_جلب_بيرسونال` | `crewmemory.server.get_personal` | دالة |
| `مكتبة_سيرفير_جلب_تيم_ستاتوس` | `crewmemory.server.get_team_status` | دالة |
| `مكتبة_سيرفير_جلب_ستور` | `crewmemory.server.get_store` | دالة |
| `مكتبة_سيرفير_جلب_ميموري` | `crewmemory.server.get_memory` | دالة |
| `مكتبة_سيرفير_جوارد` | `crewmemory.server.guard` | دالة |
| `مكتبة_سيرفير_جيت_بلام_كونتيكست` | `crewmemory.server.git_blame_context` | دالة |
| `مكتبة_سيرفير_حدّث_ستاتوس` | `crewmemory.server.update_status` | دالة |
| `مكتبة_سيرفير_ريسينت_اكتيفيتي` | `crewmemory.server.recent_activity` | دالة |
| `مكتبة_سيرفير_ريكال` | `crewmemory.server.recall` | دالة |
| `مكتبة_سيرفير_ريميمبير_كوميت_ديجيست` | `crewmemory.server.remember_commit_digest` | دالة |
| `مكتبة_سيرفير_ساف_باتيرن` | `crewmemory.server.save_pattern` | دالة |
| `مكتبة_سيرفير_ساف_جوتشا` | `crewmemory.server.save_gotcha` | دالة |
| `مكتبة_سيرفير_ساف_نوت` | `crewmemory.server.save_note` | دالة |
| `مكتبة_سيرفير_ساف_هاندوف` | `crewmemory.server.save_handoff` | دالة |
| `مكتبة_سيرفير_سجل_ديسيسيون` | `crewmemory.server.log_decision` | دالة |
| `مكتبة_سيرفير_سجل_سولوتيون` | `crewmemory.server.log_solution` | دالة |
| `مكتبة_سيرفير_سيرتش_ميموري` | `crewmemory.server.search_memory` | دالة |
| `مكتبة_سيرفير_سيسيون_بدء` | `crewmemory.server.session_start` | دالة |
| `مكتبة_سيرفير_سيسيون_نهاية` | `crewmemory.server.session_end` | دالة |
| `مكتبة_سيرفير_سيليكت_بروجيكت` | `crewmemory.server.select_project` | دالة |
| `مكتبة_سيرفير_شغّل_تشيك` | `crewmemory.server.run_check` | دالة |
| `مكتبة_سيرفير_ضبط_مي_بروفيل` | `crewmemory.server.set_my_profile` | دالة |
| `مكتبة_سيرفير_علم_ستال` | `crewmemory.server.flag_stale` | دالة |
| `مكتبة_سيرفير_فيريفي_ميموري` | `crewmemory.server.verify_memory` | دالة |
| `مكتبة_سيرفير_قائمة_ريسينت` | `crewmemory.server.list_recent` | دالة |
| `مكتبة_سيرفير_لاتيست_هاندوف` | `crewmemory.server.latest_handoff` | دالة |
| `مكتبة_سيرفير_مارك_سوبيرسيديد` | `crewmemory.server.mark_superseded` | دالة |
| `مكتبة_سيرفير_ميموري_إحصاءات` | `crewmemory.server.memory_stats` | دالة |
| `مكتبة_سيرفير_ميموري_عند` | `crewmemory.server.memory_at` | دالة |
| `مكتبة_سيرفير_مين` | `crewmemory.server.main` | دالة |
| `مكتبة_سيرفير_مين_شغّل` | `crewmemory.server.main_run` | دالة |
| `مكتبة_سيرفير_وهي_كود` | `crewmemory.server.why_code` | دالة |
| `مكتبة_سيرفير_ينتري_هيستوري` | `crewmemory.server.entry_history` | دالة |
| `مكتبة_كلي_بويلد_بارسير` | `crewmemory.cli.build_parser` | دالة |
| `مكتبة_كلي_مين` | `crewmemory.cli.main` | دالة |
| `مكتبة_موديلس_اج_أيام` | `crewmemory.models.age_days` | دالة |
| `مكتبة_موديلس_بارس_تس` | `crewmemory.models.parse_ts` | دالة |
| `مكتبة_موديلس_تيتل_سيميلاريتي` | `crewmemory.models.title_similarity` | دالة |
| `مكتبة_موديلس_حمّل_ينتري_مد` | `crewmemory.models.load_entry_md` | دالة |
| `مكتبة_موديلس_ريلاتيف_وقت` | `crewmemory.models.relative_time` | دالة |
| `مكتبة_موديلس_فرّغ_ينتري_مد` | `crewmemory.models.dump_entry_md` | دالة |
| `مكتبة_موديلس_فورمات_بريف` | `crewmemory.models.format_brief` | دالة |
| `مكتبة_موديلس_فورمات_فول` | `crewmemory.models.format_full` | دالة |
| `مكتبة_موديلس_كونفيدينك` | `crewmemory.models.confidence` | دالة |
| `مكتبة_موديلس_ماك_يد` | `crewmemory.models.make_id` | دالة |
| `مكتبة_موديلس_نورماليز_تيتل` | `crewmemory.models.normalize_title` | دالة |
| `مكتبة_موديلس_وتك_نو_يسو` | `crewmemory.models.utc_now_iso` | دالة |
| `مكتبة_موديلس_ينتري` | `crewmemory.models.Entry` | دالة |
| `مكتبة_وي_بويلد_داشبورد` | `crewmemory.ui.build_dashboard` | دالة |
| `مكتبة_وي_كمد_وي` | `crewmemory.ui.cmd_ui` | دالة |
| `مكتبة_وي_مين` | `crewmemory.ui.main` | دالة |
| `مكتبة_وي_وي_سيرفير` | `crewmemory.ui.UiServer` | دالة |
| `مكتبة_وي_وي_سيرفير_ريلود` | `crewmemory.ui.UiServer.reload` | دالة |
| `مكتبة_وي_وي_سيرفير_سيرف` | `crewmemory.ui.UiServer.serve` | دالة |
| `مكتبة_وي_وي_سيرفير_هاندلير` | `crewmemory.ui.UiServer.handler` | دالة |
| `مكتبة_ينتيليجينك_بر_ميموري_ريفيو` | `crewmemory.intelligence.pr_memory_review` | دالة |
| `مكتبة_ينتيليجينك_جد_دوبليكاتيس` | `crewmemory.intelligence.find_duplicates` | دالة |
| `مكتبة_ينتيليجينك_رانك_ينتريس` | `crewmemory.intelligence.rank_entries` | دالة |
| `مكتبة_ينتيليجينك_ريكال_باك` | `crewmemory.intelligence.recall_pack` | دالة |
| `مكتبة_ينتيليجينك_وهي_كود` | `crewmemory.intelligence.why_code` | دالة |
| `مكتبة_ينستالير_بويلد_ينف` | `crewmemory.installer.build_env` | دالة |
| `مكتبة_ينستالير_كلاود_ديسكتوب_مسار` | `crewmemory.installer.claude_desktop_path` | دالة |
| `مكتبة_ينستالير_كمد_دوكتور` | `crewmemory.installer.cmd_doctor` | دالة |
| `مكتبة_ينستالير_كمد_ينستال` | `crewmemory.installer.cmd_install` | دالة |
| `مكتبة_ينستالير_كمد_ينيت` | `crewmemory.installer.cmd_init` | دالة |
| `مكتبة_ينستالير_لاونتش_سبيك` | `crewmemory.installer.launch_spec` | دالة |
| `مكتبة_ينستالير_يكس_مسار` | `crewmemory.installer.exe_path` | دالة |
| `مكتبة_ينستالير_ينستال_جسون_كلينت` | `crewmemory.installer.install_json_client` | دالة |
| `مكتبة_ينستالير_ينستال_كوديكس` | `crewmemory.installer.install_codex` | دالة |
| `مكتبة_ستور_ستاتوس_STALE_ثوانٍ` | `crewmemory.store.STATUS_STALE_SECONDS` | ثابت |
| `مكتبة_موديلس_KINDS` | `crewmemory.models.KINDS` | ثابت |
| `مكتبة_موديلس_ليفيسيكل` | `crewmemory.models.LIFECYCLE` | ثابت |
| `مكتبة_وي_HTML` | `crewmemory.ui.HTML` | ثابت |
| `مكتبة_ينستالير_ريستارت_HINTS` | `crewmemory.installer.RESTART_HINTS` | ثابت |
| `مكتبة_ينستالير_سيرفير_KEY` | `crewmemory.installer.SERVER_KEY` | ثابت |
| `مكتبة_ينستالير_كلينتس` | `crewmemory.installer.CLIENTS` | ثابت |
