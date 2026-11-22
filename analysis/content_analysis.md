# Content analysis — Persian Digital Book Library

**Status:** Sections 1–8 written before any consolidation. Section 9 is a post-build verification addendum.  
**Sources:** `gnulinux_intro/` and `linuxandlife/` (both preserved unchanged).  
**Machine-generated companions:** `analysis/source_inventory.md`, `analysis/source_inventory.json`, `analysis/similarity.json`.

## 1. Method and scope

- Every textual document was enumerated and read: 116 files total — 75 Markdown files in `gnulinux_intro/src`, 41 documents/templates in `linuxandlife/src/documents`.
- Text volume measured from source files: `gnulinux_intro` 257,762 bytes in 75 Markdown files (2,768 lines); `linuxandlife` 421,114 bytes in 40 Markdown documents plus 1 `.eco` template (2,724 lines); ≈ 679 KB total.
- Deterministic extraction: headings, code fences, HTML `<pre>`/`<table>`, images, links, frontmatter, word counts (`analysis/analyze_sources.py`).
- Lexical similarity: TF-IDF over word tokens plus character 4-grams, cross-repository cosine scores (`analysis/analyze_sources.py`, top 80 pairs in `analysis/similarity.json`). No embedding model is installed locally; scores were used only as **candidates**, then every candidate was verified by reading the source text. Semantic judgements below are human/LLM review, not keyword matching.
- Aggregator/template files (`all.html.md.eco`, layouts, partials) were excluded from similarity scoring because they repeat whole-site text, but are still listed in the inventory and traceability.

### Source statistics

| Repository | Text files | Images on disk | Image refs | Local+external links | Fenced code blocks | HTML `<pre>` | HTML tables |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gnulinux_intro` | 75 | 75 (67 PNG + 8 SVG) | 79 (74 resolve, 5 missing) | 147 | 109 fence pairs | 0 | 0 |
| `linuxandlife` | 41 (40 `.md` + 1 `.eco`) | 25 on disk | 25 (24 unique) | 87 | 1 fence pair | 45 | 4 |

## 2. Complete topic inventory

Topics are listed with their primary sources. “A” = `gnulinux_intro`, “B” = `linuxandlife`.

| Topic | Primary sources |
|---|---|
| Book preface, audience, support, download | A `src/front-matter.md`, A `src/part1/index.md`, A `src/part1/حال-ندارم-بخونم-االن.md`; B `src/documents/about.html.md`, B `.../chapters/about.html.md`, B `.../index.html.md`, B `.../download.html.md`, B `.../support.html.md`, B `.../tnx_for_support.html.md` |
| Freedom vs price, copyleft, GPL, four freedoms, OSI criteria | A `.../part1/وقتی-از-آزادی...md`, A `.../part1/نقش-نت-اسکیپ...md`, A `.../part1/خودآزمون-فصل-اول.md`; B `.../chapters/linux_philosophy.html.md` |
| GNU/Unix/Linux history, Stallman, Linus, GNU tools, Hurd, `comp.os.minix` post | A `.../part1/داستان-شکلگیر-ی-لینوکس.md`, A `.../part1/شخصیتهای-اصلی.md`; B `.../chapters/gnulinuxhistory.html.md` |
| Open source goes mainstream: Netscape, Apache, Red Hat, Fortune cover | A `.../part1/نقش-نت-اسکیپ...md`, A `.../part1/جایی-که-لینوکس-ترکوند.md` |
| Why Linux, where Linux is used, servers/embedded/OLPC/desktop | A `.../part1/چیز-ی-که-باعث-شد...md`, A `.../front-matter.md`; B `.../chapters/whygnulinux.html.md`, B `.../chapters/where_do_we_use_linux.html.md` |
| Linux is not Windows (translated essay, cultural/UX differences) | B `.../chapters/linux_is_not_windows.html.md`, B `.../chapters/migration_from_windows.html.md` |
| Distributions: definition, package managers, philosophy, Red Hat/Debian/Fedora, choice | A `.../part1/نگاه-کمی-فنیتر...md`, A `.../part1/از-Red-Hatتا-Debian.md`, A `.../part1/Fedora.md`; B `.../chapters/what_is_distribution.html.md`, B `.../chapters/which_distro_is_best_for_you.html.md` |
| Community, forums, IRC, asking for help | B `.../chapters/get_help.html.md`; A `src/front-matter.md` (Telegram contacts) |
| OS concepts, kernel/shell/layers, 32 vs 64 bit | A `.../part2/کرنل-kernel.md`, A `.../part1/نگاه-کمی-فنیتر...md`; B `.../chapters/which_arch_32bits_vs_64bit.html.md` |
| Installation options, dual boot, bootloader | A `.../part1/نصب-لینوکس.md`; B `.../chapters/installing_linux.html.md` (stub), B `.../chapters/migration_from_windows.html.md` (stub) |
| Live media history and use (Yggdrasil, DemoLinux, Knoppix) | B `.../chapters/trying_linux_with_a_live_distro.html.md` |
| VirtualBox installation with screenshots | A `.../part1/نصب-لینوکس-روی-virtual-box.md` |
| Native installation | A `.../part1/نصب-لینوکس-روی-سیستم.md` |
| Desktop first steps | A `.../part2/شروع-کار-با-دسکتاپ.md`, A `.../part2/قدمزدن-در-فضای-دسکتاپ.md`; B `.../chapters/common_steps_after_desktop_install.html.md` |
| Installing software: repositories, GUI, CLI, compiling from source | B `.../chapters/how_to_install_software.html.md`, B `.../chapters/everyday_life.html.md` |
| Shell access, prompt, Bash, login, exit, terminal shortcuts | A `.../part2/index.md`, A `.../part2/چگونه-به-یک-shell...md`, A `.../part2/Bashچگونه-کار-میکند.md`, A `.../part2/بررسی-الگین-خود.md`, A `.../part2/چجور-ی-از-یک-shellخارج-شویم.md`, A `.../part2/میانبرهای-ترمینال.md`; B `.../chapters/commandline_basics.html.md` (outline) |
| Filesystem hierarchy (FHS), paths, absolute/relative | A `.../part2/بررسی-دایرکتور-یها.md`, A `.../part3/مسیرها.md`, A `.../part3/Relative-Path.md`; B `.../chapters/directory_structure.html.md` |
| Command syntax: options, arguments, short/long flags, PATH | A `.../part2/آپشنها-options.md`, A `.../part2/آپشنهایی-که-مقدار-میپذیرند.md`, A `.../part2/آرگمانها-arguments.md`, A `.../part2/جایی-که-آرگمانها-با-آپشنها-قاطی-میشوند.md`, A `.../part2/1چککردن-PATH.md`, A `.../part2/متاکاراکتر-space.md` |
| Discovery/help: `help`, `--help`, `man`, `info`, `gnome-help` | A `.../part2/2استفاده-از-کامند-help.md`, `3میتوانید...md`, `4دستور-man.md`, `5استفاده-از-info.md`, A `.../part2/پیداکردن-اطالعات...md` |
| File commands: `pwd`, `cd`, `ls`, `mkdir`, `rmdir`, `touch`, `cat`, `less`, `rm`, `cp`, `mv`, `grep`, `sudo`, `passwd`, `locate`, `wc`, `cal` | A `.../part2/کامندهای-پایهای.md` and per-command files; B `.../chapters/common_shell_commands.html.md` |
| Metacharacters, pipes, redirection, environment variables, `&&`/`||`/`&`/`;` | A `.../part2/متاکاراکترها.md` and 7 `متاکاراکتر-*` files, A `.../part2/متغیرهای-محیطی...md`; B `.../chapters/proxy_on_command_line.html.md` |
| Troubleshooting and exercises | A `.../part2/رفع-خطاهای-رایج.md`, A `.../part2/تمرین-فصل-دوم.md`, A `.../part1/خودآزمون-فصل-اول.md` |
| Shell scripting: shells, script skeleton, execution, naming, paths | A `src/part3/index.md`, A `.../part3/shellها.md`, A `.../part3/چجور-ی-یک-shell-scriptرا-اجرا-میکنند.md`, A `.../part3/اسکلت-یک-shell-script.md`, A `.../part3/قولوقرارها...md` |
| Permissions, users, groups, `chmod`, `chown`, numeric/symbolic modes | A `.../part3/Script-File-Permision.md`, A `.../part3/دستورات-برای-پرمیشنها.md`, A `.../part3/در-مورد-ساختن-گروهها.md`, A `.../part3/حذف-گروه.md` |
| Variables, script arguments, input/output | A `.../part3/تعریف-متغیر.md`, A `.../part3/آرگمانهای-اسکریپت.md`, A `.../part3/ورودیها-و-خروجیها.md` |
| Control flow: `if`, `for`, `while` | A `.../part3/شرط-if.md`, A `.../part3/حلقهها.md` |
| Quick reference, glossary, self-test | A `.../part3/مرجع-سریع-کامندها.md`, A `.../part3/تمرین-فصل-سوم.md`, A `src/واژهنامه.md` |
| Advanced command line, proxy | B `.../chapters/commandline_advanced.html.md` (stub), B `.../chapters/proxy_on_command_line.html.md` |
| Hosting, domains, datacenter | B `.../chapters/how_to_connect_domain_and_host.html.md`, B `.../chapters/datacenter.html.md` |
| Linux as a job, career path, company choice, university, internet income | B `.../chapters/linux_as_a_job.html.md`, `choosing_your_path.html.md`, `is_there_a_good_company.html.md`, `does_university_woth_it.html.md`, `is_internet_a_place_to_earn_money.html.md` |
| Hacker ethos, Hacker Manifesto, Cathedral & Bazaar, programming language choice | B `.../chapters/being_hacker.html.md`, B `.../chapters/hacker_manifesto.html.md`, B `.../chapters/which_programming_language.html.md` |
| Learning skills, English, focus, CV | B `.../chapters/how_to_learn_x.html.md`, `how_to_learn_english.html.md`, `concentrate.html.md`, `resume.html.md` |
| License/attribution | A `src/لایسنس.md`; B `LICENSE` (CC0 1.0); both `README.md` files |

## 3. Chapter mapping between repositories

Highest-confidence cross-repository matches (verified by reading, not only score):

| Score | Source A | Source B | Relation |
|---:|---|---|---|
| 0.2870 | `part1/نگاه-کمی-فنیتر...md` | `chapters/linux_is_not_windows.html.md` | Complementary: A lists OS functions; B is a long cultural essay |
| 0.2795 | `part1/نگاه-کمی-فنیتر...md` | `chapters/what_is_distribution.html.md` | Overlap on distro definition; B adds package-manager philosophy |
| 0.2756 | `part1/وقتی-از-آزادی...md` | `chapters/linux_philosophy.html.md` | Strong overlap + complementary documentary quotes |
| 0.2698 | `part1/Fedora.md` | `chapters/what_is_distribution.html.md` | Complementary: case study vs concept |
| 0.2675 | `part1/داستان-شکلگیر-ی-لینوکس.md` | `chapters/gnulinuxhistory.html.md` | Strong overlap; different anecdotes |
| 0.2650 | `part1/Fedora.md` | `chapters/trying_linux_with_a_live_distro.html.md` | Complementary: live-boot history vs Fedora case study |
| 0.2384 | `part1/وقتی-از-آزادی...md` | `chapters/linux_philosophy.html.md` | Same cluster, different framing (OSI vs FSF list) |
| — | `part2/*` (≈30 files) | `chapters/common_shell_commands.html.md` | Partial command overlap; A is tutorial, B is transcript reference |
| — | `part1/نصب-لینوکس*.md` | `chapters/trying_linux_with_a_live_distro.html.md`, `installing_linux.html.md` | A = procedure; B = live-media history + stub |
| — | `part3/*` (all 18 files) | none | Unique to A |
| — | 13 career/life/hacker chapters | none | Unique to B |

Full per-file inventory with word/heading/image counts: `analysis/source_inventory.md`.

## 4. Shared, complementary and unique content

### 4.1 Genuinely overlapping → merge into one explanation

| Topic | Sources | Merge decision |
|---|---|---|
| Freedom vs price / copyleft | A freedom chapter + B `linux_philosophy.html.md` | One chapter. B supplies normative four-freedom spine; A supplies Revolution OS quotes, Cygnus/Perens material. Keep attribution to the documentary. |
| GNU/Linux origin | A story + characters + B `gnulinuxhistory.html.md` | One history chapter. B timeline plus verbatim 1991 `comp.os.minix` post; A anecdotes (Homebrew Club, Gates letter, MIT prank). |
| Distribution definition | A `نگاه-کمی-فنیتر...md` §توزیع + `از-Red-Hatتا-Debian.md` + B `what_is_distribution.html.md` | One distribution chapter; A's 163-word chapter becomes a short subsection, not a separate page. |
| Basic file commands | A per-command pages + B `common_shell_commands.html.md` | A remains the step-by-step tutorial; B's extra commands (`grep -r`, `sudo`, `passwd`, `locate`, `wc`, `cal`, `less` keys) are appended to the same reference chapter. |
| Self-test on freedom/distros | A `خودآزمون-فصل-اول.md` + B philosophy | Keep A verbatim as exercise block, not as duplicate prose. |

### 4.2 Complementary → keep both under one chapter

| Topic | What A adds | What B adds |
|---|---|---|
| OS concepts | Nine-item OS feature list, Windows licence critique, GIMP/LibreOffice caveat | Car/motorcycle analogy, X11 vs Windows chronology, convergent evolution |
| Distros | Red Hat/Fedora history, 2012 revenue figure, Debian-derived list | ParsiX/آلن باغومیان example, “فلسفه توزیع”, distro-wars context |
| Installation | VirtualBox/Rufus/partition procedure with 8 screenshots | Yggdrasil→DemoLinux→Knoppix live-media history |
| Desktop | GUI walkthrough and 8 screenshots | Persian-font/Tahoma fix, `ubuntu-restricted-extras`, `.fonts`, Ctrl+H |
| Filesystem | navigation and `/dev/sda` mention | full FHS tables including nested `usr/` and `var/` |
| Help | `help`/`--help`/`man`/`info` mechanics | Iranian forums, IRC etiquette and channels |

### 4.3 Unique material that must survive

**Only in `gnulinux_intro`:** entire shell-scripting course (18 files, incl. 12 code fences in `اسکلت-یک-shell-script.md` and 5/8 tables in `آرگمانهای-اسکریپت.md`/`شرط-if.md`), 8 metacharacter deep dives, PATH/help/man/info, terminal shortcuts, VirtualBox screenshots, `kernel-shell-layers.svg`, 27-row glossary, 10-section quick reference, three self-tests, author voice and Telegram contacts.

**Only in `linuxandlife`:** full translated “Linux is NOT Windows” essay (7 problems), Hacker Manifesto + Cathedral & Bazaar + Smart Questions (6.7k words), 13 career/life chapters, FHS tables, source-compile walkthrough with real error traceback, live-disk history, 25 images (OLPC, distro sample, datacenter, etc.), Iranian help community details.

### 4.4 Incomplete / placeholder documents

These have essentially no reusable prose and must **not** be used as merge targets that would displace fuller chapters:

- B `chapters/installing_linux.html.md` (10 words)
- B `chapters/migration_from_windows.html.md` (15 words)
- B `chapters/commandline_advanced.html.md` (6 words)
- B `chapters/commandline_basics.html.md` (outline with `[ تصویر ... ]` placeholders)
- B `all.html.md.eco` (one-page aggregator), layouts and partials (site infrastructure)

Their existence is still recorded in the traceability table.

## 5. Conflict report — flagged, not silently resolved

| # | Conflict / outdated claim | Sources | Required handling |
|---:|---|---|---|
| 1 | GNU movement 1983 vs project start January 1984 | A `داستان-شکلگیر-ی-لینوکس.md`; B `linux_philosophy.html.md`, `gnulinuxhistory.html.md` | Keep both with labels “جنبش (۱۹۸۳)” and “شروع پروژه (ژانویه ۱۹۸۴)”; flag for author review. |
| 2 | “Red Hat و Debian شرکتها … از پایه ساختند” vs Ubuntu/Debian derived distros and Debian as community project | A `نگاه-کمی-فنیتر...md` vs A `Fedora.md`/`خودآزمون`, B `what_is_distribution.html.md` | Flag attribution; do not silently rewrite. |
| 3 | “آخرین نسخه اوبونتو ۹.۱۰” / upgrade ۹.۰۴→۹.۱۰ written as current | B `which_distro_is_best_for_you.html.md`, `get_help.html.md` | Keep as dated historical note (۲۰۰۹), add visible “منبع قدیمی” marker. |
| 4 | Web-server share 50/30/20, 88.6% of top 500 supercomputers, “IBM اخیراً … ۲۰۰۹” | B `where_do_we_use_linux.html.md` | Keep with date/source labels; flag statistics for refresh. |
| 5 | Book licence says “فروش این کتاب … جایز نیست” vs software freedom allows selling copies | A `لایسنس.md` vs B `linux_philosophy.html.md`, A self-test | Keep both; add scope line: licence of the book, not software. |
| 6 | Stallman quoted as not agreeing with term “open source” vs neutral “به Open Source معروف شدند” | A `نقش-نت-اسکیپ...md` vs B `linux_philosophy.html.md` | Keep both with attribution; no flattening. |
| 7 | “اپن سورس ۹ حق” (OSI criteria) vs FSF four freedoms | A `نقش-نت-اسکیپ...md` vs B `linux_philosophy.html.md` | Keep as two explicitly labelled standards. |
| 8 | “سیستم عامل امن، بدون ویروس” vs “هیچ سیستم عاملی کاملا امن نیست … ناامید خواهد کرد” | B `linux_is_not_windows.html.md` (internal), B `whygnulinux.html.md` | Flag internal overclaim; keep both in context, do not silently “correct”. |
| 9 | “دانلود یک کرنل … کل درایورها را به روزرسانی میکند” vs kernel/modules explanation | B `linux_is_not_windows.html.md` vs A `کرنل-kernel.md`, A `نگاه-کمی-فنیتر...md` | Keep A's more precise wording, flag B simplification for technical review. |
| 10 | Hurd development timeline double negative in A translation | A `وقتی-از-آزادی...md` vs B `gnulinuxhistory.html.md` | Flag translation review; keep both dates after clarification. |
| 11 | Mandrake→Mandriva parenthetical attached to KNOPPIX | A `نگاه-کمی-فنیتر...md` vs B `which_distro...md` | Flag internal typo. |
| 12 | 130+ Debian-based distros vs ~2000 distros overall | A `Fedora.md` vs B `which_distro...md` | Not a conflict once denominators are labelled; keep both with scope. |
| 13 | Missing source images | A refs to `p013-005.png`, `p020-006.png`, `p069-017.png`, `p197-076.png`, `p198-077.png` | Do not invent replacements. Unified book will show an explicit “تصویر منبع یافت نشد” note at those five positions and record them in validation. |

## 6. Proposed final chapter structure

Flat chapter files under `PersianBooks/library/books/linux/src/`; grouping is expressed in `SUMMARY.md`.

```text
پیشگفتار
  00-preface.md                       دربارهٔ کتاب، مخاطب، شروع سریع، حمایت

بخش ۱ — فلسفه، تاریخ و جامعه
  01-freedom-and-philosophy.md        آزادی نرم افزار، کپیلفت، چهار آزادی، معیارهای OSI
  01-history.md                       یونیکس، گنو، لینوس، تاریخچه
  01-open-source-mainstream.md        نتاسکیپ، آپاچی، ردهت، اپن سورس در رسانهها
  01-why-and-where-linux.md           چرا لینوکس، کاربردها، سرور/دسکتاپ/OLPC
  01-linux-is-not-windows.md          مقالهٔ ترجمهشدهٔ «لینوکس ویندوز نیست»
  01-distributions.md                 توزیع، بستهها، فدورا/دبیان، انتخاب توزیع
  01-community-help.md                انجمنها، IRC، کمک گرفتن
  01-self-test.md                     خودآزمون فصل اول

بخش ۲ — نصب و زندگی روزمره
  02-os-basics.md                     کارکردهای سیستمعامل، کرنل، ۳۲/۶۴ بیت
  02-install-overview.md              گزینههای نصب، dual boot، مهاجرت
  02-live-media.md                    تاریخچه و استفاده از دیسک زنده
  02-virtualbox.md                    نصب روی VirtualBox (تصاویر)
  02-native-install.md                نصب مستقیم و بوتلودر
  02-desktop-first-steps.md           آشنایی با دسکتاپ
  02-software-installation.md         نصب نرمافزار، مخازن، کامپایل از سورس
  02-post-install-fixes.md            فونت فارسی، بستههای محدودشده

بخش ۳ — خط فرمان
  03-shell-and-terminal.md            shell، ترمینال، Bash، میانبرها
  03-filesystem-and-paths.md          FHS، مسیرها، Absolute/Relative
  03-command-syntax.md                آپشنها، آرگمانها، PATH
  03-help-and-discovery.md            help، --help، man، info
  03-file-commands.md                 فرمانهای کار با فایلها
  03-metacharacters-and-io.md         ; & && || | > < و متغیرهای محیطی
  03-troubleshooting-and-exercises.md خطاهای رایج و تمرینها

بخش ۴ — اسکریپت نویسی
  04-scripting-basics.md              shellها، اسکلت، اجرا، قراردادهای نامگذاری
  04-permissions-and-groups.md        پرمیشنها، کاربران و گروهها
  04-variables-arguments-io.md        متغیرها، آرگمانها، ورودی/خروجی
  04-control-flow.md                  if، for، while
  04-scripting-reference-and-exercises.md مرجع سریع و تمرینها

بخش ۵ — مباحث پیشرفته و زندگی حرفهای
  05-advanced-command-line.md         پروکسی و نکات پیشرفتهٔ خط فرمان
  05-hosting-and-datacenter.md        دامین، هاست، دیتاسنتر
  05-linux-as-a-job.md                شغل، مسیر حرفهای، شرکت، دانشگاه، درآمد
  05-hacker-ethos.md                  منش هکر، بیانیه، کلیسا و بازار، زبان برنامهنویسی
  05-learning-and-career.md           یادگیری، انگلیسی، تمرکز، رزومه

ضمائم
  90-glossary.md                      واژهنامه
  91-license.md                       لایسنس و اجازهها + CC0 مبدا
  92-source-attribution.md            جدول کامل منبع → فصل و یادداشتهای بازبینی
```

Rationale: keeps long unique essays intact (`linux_is_not_windows`, `being_hacker`), keeps the full scripting course intact, separates “install/how-to” from “history/why”, and gives each source document exactly one main output home.

## 7. Source-to-output traceability

`A` = `gnulinux_intro`, `B` = `linuxandlife`. Paths are relative to each repository root.

| Source | Output chapter |
|---|---|
| A `src/front-matter.md` | `00-preface.md` |
| A `src/part1/index.md` | `00-preface.md` |
| A `src/part1/حال-ندارم-بخونم-االن.md` | `00-preface.md` |
| A `src/part1/وقتی-از-آزادی...md` | `01-freedom-and-philosophy.md` |
| A `src/part1/نقش-نت-اسکیپ...md` | `01-open-source-mainstream.md` |
| A `src/part1/داستان-شکلگیر-ی-لینوکس.md` | `01-history.md` |
| A `src/part1/شخصیتهای-اصلی.md` | `01-history.md` |
| A `src/part1/جایی-که-لینوکس-ترکوند.md` | `01-open-source-mainstream.md` |
| A `src/part1/چیز-ی-که-باعث-شد...md` | `01-why-and-where-linux.md` |
| A `src/part1/Fedora.md` | `01-distributions.md` |
| A `src/part1/از-Red-Hatتا-Debian.md` | `01-distributions.md` |
| A `src/part1/خودآزمون-فصل-اول.md` | `01-self-test.md` |
| A `src/part1/نگاه-کمی-فنیتر...md` | `02-os-basics.md` |
| A `src/part1/نصب-لینوکس.md` | `02-install-overview.md` |
| A `src/part1/نصب-لینوکس-روی-virtual-box.md` | `02-virtualbox.md` |
| A `src/part1/نصب-لینوکس-روی-سیستم.md` | `02-native-install.md` |
| A `src/part2/کرنل-kernel.md` | `02-os-basics.md` |
| A `src/part2/شروع-کار-با-دسکتاپ.md`, `قدمزدن-در-فضای-دسکتاپ.md` | `02-desktop-first-steps.md` |
| A `src/part2/index.md`, `چگونه-به-یک-shell...md`, `Bashچگونه-کار-میکند.md`, `بررسی-الگین-خود.md`, `چجور-ی-از-یک-shellخارج-شویم.md`, `میانبرهای-ترمینال.md` | `03-shell-and-terminal.md` |
| A `src/part2/بررسی-دایرکتور-یها.md` | `03-filesystem-and-paths.md` |
| A `src/part3/مسیرها.md`, `Relative-Path.md` | `03-filesystem-and-paths.md` |
| A `src/part2/آپشنها-options.md`, `آپشنهایی-که-مقدار-میپذیرند.md`, `آرگمانها-arguments.md`, `جایی-که-آرگمانها-با-آپشنها-قاطی-میشوند.md`, `1چککردن-PATH.md`, `متاکاراکتر-space.md` | `03-command-syntax.md` |
| A `src/part2/2استفاده-از-کامند-help.md`, `3میتوانید...md`, `4دستور-man.md`, `5استفاده-از-info.md`, `پیداکردن-اطالعات...md` | `03-help-and-discovery.md` |
| A `src/part2/کامندهای-پایهای.md`, `کامند-mkdir.md`, `پاککردن-فایل-کامند-rmdir.md`, `ساخت-فایل.md`, `کامند-rm.md`, `کامند-cp.md`, `کامند-mv.md` | `03-file-commands.md` |
| A `src/part2/متاکاراکترها.md` + 7 `متاکاراکتر-*` files, `متغیرهای-محیطی...md` | `03-metacharacters-and-io.md` |
| A `src/part2/رفع-خطاهای-رایج.md`, `تمرین-فصل-دوم.md` | `03-troubleshooting-and-exercises.md` |
| A `src/part3/index.md`, `shellها.md`, `چجور-ی-یک-shell-scriptرا-اجرا-میکنند.md`, `اسکلت-یک-shell-script.md`, `قولوقرارها...md` | `04-scripting-basics.md` |
| A `src/part3/Script-File-Permision.md`, `دستورات-برای-پرمیشنها.md`, `در-مورد-ساختن-گروهها.md`, `حذف-گروه.md` | `04-permissions-and-groups.md` |
| A `src/part3/تعریف-متغیر.md`, `آرگمانهای-اسکریپت.md`, `ورودیها-و-خروجیها.md` | `04-variables-arguments-io.md` |
| A `src/part3/شرط-if.md`, `حلقهها.md` | `04-control-flow.md` |
| A `src/part3/مرجع-سریع-کامندها.md`, `تمرین-فصل-سوم.md` | `04-scripting-reference-and-exercises.md` |
| A `src/واژهنامه.md` | `90-glossary.md` |
| A `src/لایسنس.md` | `91-license.md` |
| A `src/SUMMARY.md` | `92-source-attribution.md` (navigation source only; regenerated) |
| A `theme/custom.css`, `theme/custom.js`, `theme/favicon.svg` | library theme (copied, not chapter text) |
| B `src/documents/about.html.md`, `chapters/about.html.md`, `index.html.md`, `download.html.md`, `support.html.md`, `tnx_for_support.html.md` | `00-preface.md` |
| B `chapters/linux_philosophy.html.md` | `01-freedom-and-philosophy.md` |
| B `chapters/gnulinuxhistory.html.md` | `01-history.md` |
| B `chapters/whygnulinux.html.md`, `where_do_we_use_linux.html.md` | `01-why-and-where-linux.md` |
| B `chapters/linux_is_not_windows.html.md`, `migration_from_windows.html.md` | `01-linux-is-not-windows.md` |
| B `chapters/what_is_distribution.html.md`, `which_distro_is_best_for_you.html.md` | `01-distributions.md` |
| B `chapters/get_help.html.md` | `01-community-help.md` |
| B `chapters/which_arch_32bits_vs_64bit.html.md` | `02-os-basics.md` |
| B `chapters/installing_linux.html.md` | `02-install-overview.md` (stub recorded) |
| B `chapters/trying_linux_with_a_live_distro.html.md` | `02-live-media.md` |
| B `chapters/common_steps_after_desktop_install.html.md` | `02-post-install-fixes.md` |
| B `chapters/how_to_install_software.html.md`, `everyday_life.html.md` | `02-software-installation.md` |
| B `chapters/commandline_basics.html.md` | `03-shell-and-terminal.md` (outline recorded) |
| B `chapters/directory_structure.html.md` | `03-filesystem-and-paths.md` |
| B `chapters/common_shell_commands.html.md` | `03-file-commands.md` |
| B `chapters/proxy_on_command_line.html.md` | `05-advanced-command-line.md` |
| B `chapters/commandline_advanced.html.md` | `05-advanced-command-line.md` (stub recorded) |
| B `chapters/how_to_connect_domain_and_host.html.md`, `datacenter.html.md` | `05-hosting-and-datacenter.md` |
| B `chapters/linux_as_a_job.html.md`, `choosing_your_path.html.md`, `is_there_a_good_company.html.md`, `does_university_woth_it.html.md`, `is_internet_a_place_to_earn_money.html.md` | `05-linux-as-a-job.md` |
| B `chapters/being_hacker.html.md`, `hacker_manifesto.html.md`, `which_programming_language.html.md` | `05-hacker-ethos.md` |
| B `chapters/how_to_learn_x.html.md`, `how_to_learn_english.html.md`, `concentrate.html.md`, `resume.html.md` | `05-learning-and-career.md` |
| B `LICENSE` | `91-license.md` (CC0 notice) |
| B `all.html.md.eco`, `src/layouts/*`, `src/partials/*`, `docpad.coffee`, `notes.txt`, `src/documents/style/*`, `src/documents/scripts/*`, `src/static/*`, `src/files/CNAME` | infrastructure only; recorded in `92-source-attribution.md`, not republished as chapters |

## 8. Open review items before publication

1. Thirteen items in §5 need author decision; the consolidated book will carry visible `بازبینی لازم` boxes rather than silent edits.
2. Five missing images from source A need restoration by the source owner; placeholders are explicit.
3. Dated statistics and version numbers are preserved with historical labels, not refreshed with invented current values.
4. همهٔ موضوعات یکتا در نقشهٔ منبع به فصل ثبت شده‌اند؛ متن‌های تکراری در فصل‌های بازنویسی‌شده ادغام شده‌اند و سندهای ناقص یا زیرساختی به‌عنوان فصل مستقل وارد کتاب نشده‌اند، اما در جدول ردیابی منابع ثبت شده‌اند.

## 9. Deep-read verification addendum

Full re-read of every source after the first inventory confirmed the topic map above. Corrections and additions:

### 9.1 Source A (`gnulinux_intro`) detail

- 75 Markdown files, 2,768 lines, 257,762 bytes. 7 real H1, 71 H2, 60 H3; 50 `tip`, 30 `note`, 3 `warning`, 38 `figure-row` callouts.
- 79 image references: 74 resolve, 5 broken (`p013-005.png`, `p020-006.png`, `p069-017.png`, `p197-076.png`, `p198-077.png`); `p159-062.png` exists but is unreferenced.
- 8 purpose-built RTL SVGs in `src/images/diagrams/`: `kernel-shell-layers`, `command-anatomy`, `filesystem-tree`, `absolute-vs-relative`, `permissions-breakdown`, `pipe-redirect-flow`, `script-anatomy`, `user-group-relation`. All copied to the unified book.
- Unique material confirmed: long *Revolution OS* quote corpus (Stallman, Torvalds, Perens, Raymond, Tiemann, Hecker, Behlendorf, Augustin), Perens' nine open-source criteria, Persian pedagogical voice and callouts, three self-tests, 23-row glossary, 10-section command cheat sheet, RTL theme (`custom.css`, `custom.js`, `favicon.svg`).
- Additional review items found: contradiction “all commands have options / some have none”; Python script described as “compiled”; `متاکاراکتر-space.md` title/body mismatch; missing negation in `رفع-خطاهای-رایج.md`; Windows copy/paste called a shell script in `part3/shellها.md`; `groupmod` GID example promised but not shown. All preserved with visible markers.

### 9.2 Source B (`linuxandlife`) detail

- 40 Markdown documents + 1 DocPad `.eco` aggregator, 2,724 lines, 421,114 bytes. 25 image files, 24 unique `/images/...` targets, 25 references; 45 HTML `<pre>` blocks, 4 HTML tables.
- Site scaffolding only: `all.html.md.eco`, 4 layouts, 3 partials, 3 CSS files, `script.js`, vendored jQuery, `docpad.coffee`, `package-lock.json`, `notes.txt`, `CNAME`. These are recorded in the attribution appendix, not republished as prose.
- Unique material confirmed: full “Linux is NOT Windows” translation, Hacker Manifesto + ESR “How To Become A Hacker” 1.29, 13 career/life essays, FHS tables with nested `usr/` and `var/`, source-compile walkthrough with real traceback, live-media history, 32/64-bit guide with `lm`/PAE and `uname -a` outputs, Iranian forum/IRC and proxy/hosting notes.
- Additional technical findings: `compizshot.png` and `datacenter.work.jpg` are not valid images (HTML frameset/other non-image bytes); `distro_sample.jpg` and `ubuntu_live_cd.png` share MD5 `4b2f997e5d3632a3b9dc2f236985642b` and are PNG bytes despite one `.jpg` name; `it_people.xcf` is unreferenced; `directory_structure.html.md:145` has malformed `<table class="table"<tr>`; `common_shell_commands.html.md` suggests invalid `cd log/var/apt`; `being_hacker.html.md` has unspaced Markdown headings and a `<p dir="RTL">` without a closing tag; `concentrate.html.md` has an unresolved TODO; several documents are outlines or stubs.
- Commit-scale conflicts: duplicate frontmatter `order: 43.5`; trailing-space `chapter` values split DocPad grouping; several root pages lack `title`; license scope is ambiguous because CC0 covers source B while multiple chapters are attributed translations.

### 9.3 Consolidation decisions changed by deep-read

- The proposed 39-chapter structure became 36 content chapters + 6 section index pages + 1 attribution appendix = 43 TOC entries. Long unique essays remain intact; grouping lives in `SUMMARY.md`.
- All 116 source documents under the two `src` trees are mapped to exactly one output; `A:src/SUMMARY.md` and `B:src/documents/all.html.md.eco` are recorded as navigation/aggregator sources in the appendix. `B:LICENSE` is mapped to `91-license.md`.
- Legacy markup is repaired mechanically: unspaced headings, malformed `<table class="table"<`, `<pre >`/`</pre >`, unquoted `<img src=...>`, unclosed `<p dir="RTL">`, `<blockquote>` converted to Markdown quotes, HTML `<h2>/<h3>` converted to Markdown headings, and `<pre>` contents escaped before `<code class="language-bash">` wrapping.
- Missing or corrupt source images get a visible `⚠ تصویر منبع … معتبر نیست و درج نشد.` note. No replacement images invented.
- Review markers increased from 10 to 20 entries; `analysis/consolidation_report.json` records every marker and issue.

### 9.4 Verification against requirements

نسخهٔ اولیه با mdBook ساخته و اعتبارسنجی شده بود. در بازنگری تحریری بعدی، فایل‌های Markdown تغییر کردند و خروجی HTML قدیمی حذف شد تا محتوای منسوخِ نسخهٔ چسبانده‌شده نمایش داده نشود. ساخت تازهٔ mdBook باید در محیطی که mdBook نصب است انجام شود؛ وضعیت بررسی فعلی در `analysis/VALIDATION.md` ثبت شده است.

| Requirement | Verified result |
|---|---|
| Original repos preserved | No edits or commits in `gnulinux_intro/` or `linuxandlife/`; all output under `analysis/` and `PersianBooks/`. |
| Source traceability | 116/116 source documents mapped in the final appendix; source footers were removed from reading chapters and the source list is collected at the end of the book. |
| No material deleted | Stubs, infrastructure files, broken images, corrupt images and translation/licence conflicts recorded in appendix or visible review boxes. |
| Persian RTL | `language = "fa"`, `text-direction = "rtl"`; built HTML contains RTL marker; catalog and reader use `<html lang="fa" dir="rtl">`; shared CSS reused. |
| Navigation | 43 SUMMARY links resolve; 43 catalog TOC entries are generated from `SUMMARY.md`. A fresh HTML build is pending after the editorial revision. |
| Links and images | 165 local links and 96 local image references checked in the revised manuscript; no broken local references were found. Built-image checks must be rerun after mdBook build. |
| Syntax highlighting | `highlight-*.css/js` emitted; fenced and legacy `<pre>` blocks carry `language-bash`; `mdbook build` emits no HTML warnings. |
| In-book search | `searchindex-425b800e.js` generated and referenced from built HTML; mdBook search enabled. |
| Catalog/reader | Static `books.js` and `toc.js` generated from `books.json`; catalog filter, reader book selector, iframe chapter loading and deep links present; no server or DB required. |


## 10. Editorial consolidation revision

The first generated edition exposed a structural problem: `consolidate.py` placed each source document under a separate heading and appended it to the previous one. That produced a combined file, but not a unified book. The script has now been disabled to prevent that behavior from recurring.

The revised manuscript uses a single chapter structure. Source-document headings, separators and per-section source footers have been removed from reading chapters; sources are credited in `92-source-attribution.md`. The preface and the chapters on software freedom, distributions, Linux use cases and installation planning have been rewritten as continuous topic-led chapters. The old source index cards were removed from shell and scripting chapters. Historical figures and conflicting license scopes are explicitly identified rather than presented as current facts or one common license.

The remaining technical chapters retain substantial source wording and require further line-by-line stylistic and technical review. The current revision is therefore an editorial consolidation pass, not a claim that every historical instruction has been updated for current Linux distributions. See `PersianBooks/docs/editorial-review.md`.
