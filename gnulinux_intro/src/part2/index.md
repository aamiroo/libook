<div class="book-hero">

# 💻 فصل دوم: قلب لینوکس

</div>

اینجا می‌ریم سراغ خود عمل: دسکتاپ، کرنل، Shell و Bash چی هستن و چطور باهاشون کار کنیم؛ کامندها، آپشن‌ها و آرگمان‌ها رو یاد می‌گیریم، میانبرهای ترمینال و رفع خطاهای رایج رو می‌شناسیم، و با کامندهای پایه‌ای مثل mkdir، rm، cp، mv و rmdir دستمون توی کار می‌ره؛ در آخر هم چندتا تمرین عملی داریم.

<div class="chapter-grid">

<a class="chapter-card" href="./شروع-کار-با-دسکتاپ.html"><span class="num">&#9679;</span><span>شروع کار با دسکتاپ</span></a>
<a class="chapter-card" href="./قدمزدن-در-فضای-دسکتاپ.html"><span class="num">&#9679;</span><span>قدم‌زدن در فضای دسکتاپ</span></a>
<a class="chapter-card" href="./کرنل-kernel.html"><span class="num">&#9679;</span><span>کرنل (kernel)</span></a>
<a class="chapter-card" href="./چگونه-به-یک-shellدسترسی-داشته-باشیم.html"><span class="num">&#9679;</span><span>چگونه به یک shell دسترسی داشته باشیم؟</span></a>
<a class="chapter-card" href="./میانبرهای-ترمینال.html"><span class="num">&#9679;</span><span>میانبرهای ترمینال که زندگی‌تان را راحت‌تر می‌کنند</span></a>
<a class="chapter-card" href="./Bashچگونه-کار-میکند.html"><span class="num">&#9679;</span><span>Bash چگونه کار می‌کند؟</span></a>
<a class="chapter-card" href="./بررسی-الگین-خود.html"><span class="num">&#9679;</span><span>بررسی لاگین خود</span></a>
<a class="chapter-card" href="./بررسی-دایرکتور-یها.html"><span class="num">&#9679;</span><span>بررسی دایرکتوری‌ها</span></a>
<a class="chapter-card" href="./چجور-ی-از-یک-shellخارج-شویم.html"><span class="num">&#9679;</span><span>چجوری از یک shell خارج شویم؟</span></a>
<a class="chapter-card" href="./آپشنها-options.html"><span class="num">&#9679;</span><span>آپشن‌ها (options)</span></a>
<a class="chapter-card" href="./آپشنهایی-که-مقدار-میپذیرند.html"><span class="num">&#9679;</span><span>آپشن‌هایی که مقدار می‌پذیرند</span></a>
<a class="chapter-card" href="./پیداکردن-اطالعات-در-مورد-کامندها.html"><span class="num">&#9679;</span><span>پیداکردن اطلاعات در مورد کامندها</span></a>
<a class="chapter-card" href="./1چککردن-PATH.html"><span class="num">&#9679;</span><span>چک‌کردن PATH</span></a>
<a class="chapter-card" href="./2استفاده-از-کامند-help.html"><span class="num">&#9679;</span><span>استفاده از کامند help</span></a>
<a class="chapter-card" href="./3میتوانید-helpرا-با-دستور-ی-که-میخواهید-به-کار-ببرید.html"><span class="num">&#9679;</span><span>می‌توانید --help را با دستوری که می‌خواهید به کار ببرید</span></a>
<a class="chapter-card" href="./4دستور-man.html"><span class="num">&#9679;</span><span>دستور man</span></a>
<a class="chapter-card" href="./5استفاده-از-info.html"><span class="num">&#9679;</span><span>استفاده از info</span></a>
<a class="chapter-card" href="./آرگمانها-arguments.html"><span class="num">&#9679;</span><span>آرگمان‌ها (arguments)</span></a>
<a class="chapter-card" href="./جایی-که-آرگمانها-با-آپشنها-قاطی-میشوند.html"><span class="num">&#9679;</span><span>جایی که آرگمان‌ها با آپشن‌ها قاطی می‌شوند</span></a>
<a class="chapter-card" href="./متاکاراکترها.html"><span class="num">&#9679;</span><span>متاکاراکترها</span></a>
<a class="chapter-card" href="./متاکاراکتر-space.html"><span class="num">&#9679;</span><span>متاکاراکتر space</span></a>
<a class="chapter-card" href="./متاکاراکتر-امپرسند.html"><span class="num">&#9679;</span><span>متاکاراکتر امپرسند (&amp;)</span></a>
<a class="chapter-card" href="./متاکاراکتر-دبل-امپرسند.html"><span class="num">&#9679;</span><span>متاکاراکتر دبل امپرسند (&amp;&amp;)</span></a>
<a class="chapter-card" href="./متاکاراکتر-پایپ-pipe-با-عالمت.html"><span class="num">&#9679;</span><span>متاکاراکتر پایپ (pipe)، با علامت |</span></a>
<a class="chapter-card" href="./متاکاراکتر-دابل-پایپالین.html"><span class="num">&#9679;</span><span>متاکاراکتر دابل پایپ‌لاین (||)</span></a>
<a class="chapter-card" href="./متاکاراکتر-یا-خروجی-استاندارد.html"><span class="num">&#9679;</span><span>متاکاراکتر &gt; یا خروجی استاندارد</span></a>
<a class="chapter-card" href="./متاکاراکتر-کوچکتر-یا-یا-ورودی-استاندارد.html"><span class="num">&#9679;</span><span>متاکاراکتر &lt; یا ورودی استاندارد</span></a>
<a class="chapter-card" href="./متغیرهای-محیطی-enviroment-variables.html"><span class="num">&#9679;</span><span>متغیر‌های محیطی (environment variables)</span></a>
<a class="chapter-card" href="./کامندهای-پایهای.html"><span class="num">&#9679;</span><span>کامندهای پایه‌ای</span></a>
<a class="chapter-card" href="./کامند-mkdir.html"><span class="num">&#9679;</span><span>کامند mkdir</span></a>
<a class="chapter-card" href="./پاککردن-فایل-کامند-rmdir.html"><span class="num">&#9679;</span><span>پاک‌کردن دایرکتوری، کامند rmdir</span></a>
<a class="chapter-card" href="./ساخت-فایل.html"><span class="num">&#9679;</span><span>ساخت فایل</span></a>
<a class="chapter-card" href="./کامند-rm.html"><span class="num">&#9679;</span><span>کامند rm</span></a>
<a class="chapter-card" href="./کامند-cp.html"><span class="num">&#9679;</span><span>کامند cp</span></a>
<a class="chapter-card" href="./کامند-mv.html"><span class="num">&#9679;</span><span>کامند mv</span></a>
<a class="chapter-card" href="./رفع-خطاهای-رایج.html"><span class="num">&#9679;</span><span>رفع خطاهای رایج</span></a>
<a class="chapter-card" href="./تمرین-فصل-دوم.html"><span class="num">&#9679;</span><span>تمرین: فصل دوم</span></a>

</div>
