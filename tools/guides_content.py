# Guide page content for tools/guides.py. Body is HTML; {CTA} inserts the download box, {HOME} the language home path.
# Keep facts sourced (see "sources"), update "date" when a page changes.

GUIDES = [
dict(
  lang="vi", slug="cleanmymac-mien-phi", topic="compare", date="2026-11-22", read="8 phút đọc",
  title="CleanMyMac miễn phí? Cách thay bản crack hợp pháp | Tidymint",
  desc="CleanMyMac không có bản miễn phí, chỉ dùng thử 7 ngày. Bản crack có rủi ro mã độc. Đây là các cách dọn Mac miễn phí và hợp pháp, kèm bảng so sánh.",
  crumb="CleanMyMac miễn phí",
  h1="CleanMyMac miễn phí: có cách nào hợp pháp không?",
  tldr="CleanMyMac <b>không có bản miễn phí lâu dài</b>, chỉ cho dùng thử 7 ngày, sau đó phải trả khoảng 40 USD/năm cho một máy. Bản crack trôi nổi trên mạng là con đường lây mã độc quen thuộc trên Mac. Nếu bạn chỉ cần <b>dọn rác, gỡ app sạch và lấy lại dung lượng</b>, có thể dùng công cụ sẵn trong macOS hoặc các app miễn phí như <b>Tidymint</b>.",
  toc=[("co-mien-phi-khong","CleanMyMac có miễn phí không?"),("vi-sao-khong-crack","Vì sao không nên dùng bản crack"),
       ("ban-can-gi","Bạn cần CleanMyMac để làm gì?"),("lua-chon-mien-phi","4 lựa chọn miễn phí, hợp pháp"),
       ("tidymint-vs-cleanmymac","Tidymint và CleanMyMac khác nhau thế nào"),("cai-tidymint","Cài Tidymint trong 2 phút"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="co-mien-phi-khong">CleanMyMac có miễn phí không?</h2>
<p><b>Không.</b> CleanMyMac của hãng MacPaw (Ukraina) là app trả phí. Hãng cho <b>dùng thử 7 ngày đầy đủ tính năng</b>, sau đó bạn phải mua mới dùng tiếp.</p>
<p>Giá tham khảo trên trang của MacPaw (ghi nhận tháng 8/2026, giá thực tế thay đổi theo quốc gia và thuế):</p>
<div class="tbl"><table>
<tr><th>Gói</th><th>Trả theo năm</th><th>Trả theo tháng</th></tr>
<tr><td>1 máy Mac</td><td>khoảng 40 USD/năm (3,33 USD/tháng)</td><td>9,95 USD/tháng</td></tr>
<tr><td>2 máy Mac</td><td>khoảng 64 USD/năm</td><td>15,95 USD/tháng</td></tr>
<tr><td>5 máy Mac</td><td>khoảng 128 USD/năm</td><td>32,95 USD/tháng</td></tr>
</table></div>
<p>MacPaw vẫn bán bản mua đứt (một lần), nhưng bản này <b>không được nâng cấp lên phiên bản lớn tiếp theo</b>. Muốn lên đời thì phải mua tiếp hoặc chuyển sang thuê bao. Với người dùng ở Việt Nam, 40 USD/năm tương đương khoảng 1 triệu đồng mỗi năm, chỉ để dọn máy.</p>
<p>Đó là lý do mỗi tháng có hàng nghìn lượt tìm "cleanmymac crack" hoặc "cleanmymac miễn phí".</p>

<h2 id="vi-sao-khong-crack">Vì sao không nên dùng CleanMyMac crack</h2>
<p>Với hầu hết phần mềm, bản crack đã rủi ro. Với <b>app dọn dẹp</b>, rủi ro còn lớn hơn, vì loại app này cần quyền cao nhất trên máy:</p>
<ul>
<li><b>Quyền đọc toàn bộ ổ đĩa</b> (Full Disk Access): đọc được ảnh, tin nhắn, tài liệu, dữ liệu trình duyệt của bạn.</li>
<li><b>Mật khẩu quản trị</b>: nhiều thao tác dọn hệ thống đòi bạn nhập mật khẩu máy.</li>
<li><b>Chạy nền liên tục</b>: biểu tượng trên menu bar, tự khởi động cùng máy.</li>
</ul>
<p>Một bản crack bị cài thêm mã độc sẽ được bạn tự tay trao đủ cả ba quyền trên. Đây không phải chuyện giả định: tháng 1/2024, nhóm bảo mật Jamf Threat Labs công bố đã tìm thấy <b>nhiều app Mac lậu bị cài cửa hậu</b> (backdoor, đoạn mã cho kẻ gian điều khiển máy từ xa), phát tán qua các trang chia sẻ phần mềm crack.</p>
<div class="warn"><p>Ngoài mã độc, bản crack không nhận được bản vá lỗi, dễ hỏng sau mỗi lần cập nhật macOS, và là vi phạm bản quyền.</p></div>
<p>Tin tốt: phần lớn người tìm CleanMyMac chỉ cần vài việc cơ bản, và những việc đó làm miễn phí được.</p>

<h2 id="ban-can-gi">Bạn cần CleanMyMac để làm gì?</h2>
<p>Đối chiếu nhu cầu của bạn với bảng dưới. Nếu nhu cầu nằm ở mấy dòng đầu, bạn không cần trả tiền.</p>
<div class="tbl"><table>
<tr><th>Nhu cầu</th><th>Tự làm bằng macOS</th><th>Tidymint (dọn dẹp miễn phí)</th><th>CleanMyMac (trả phí)</th></tr>
<tr><td>Dọn bộ nhớ đệm, file tạm, nhật ký</td><td class="n">Làm tay, khá mất công</td><td class="y">Có</td><td class="y">Có</td></tr>
<tr><td>Xem "Dữ liệu hệ thống" gồm những gì</td><td class="n">Khó, phải mò Finder</td><td class="y">Có (bản đồ ổ đĩa)</td><td class="y">Có</td></tr>
<tr><td>Gỡ app sạch cả phần sót lại</td><td class="n">Kéo vào Thùng rác chỉ xoá app, còn sót cài đặt</td><td class="y">Có</td><td class="y">Có</td></tr>
<tr><td>Tìm file trùng, file lớn</td><td class="n">Chỉ xem được file lớn</td><td class="y">Có</td><td class="y">Có</td></tr>
<tr><td>Bảo vệ khỏi mã độc</td><td class="y">Có sẵn: XProtect, Gatekeeper</td><td>Dựa vào lớp sẵn có của macOS, không có bộ quét riêng</td><td class="y">Có bộ quét riêng</td></tr>
<tr><td>Tối ưu hiệu năng, quản lý cập nhật app</td><td class="n">Không</td><td class="n">Không</td><td class="y">Có</td></tr>
<tr><td>Hoàn tác sau khi dọn</td><td class="n">Không</td><td class="y">Có, mọi thứ luôn vào Thùng rác trước</td><td>Tuỳ mục</td></tr>
<tr><td>Giao diện tiếng Việt</td><td class="y">Có</td><td class="y">Có</td><td class="n">Không (12 ngôn ngữ, không có tiếng Việt)</td></tr>
</table></div>

<h2 id="lua-chon-mien-phi">4 lựa chọn miễn phí, hợp pháp</h2>
<h3>1. Công cụ có sẵn trong macOS</h3>
<p>Vào <b>Cài đặt hệ thống › Cài đặt chung › Dung lượng</b>. macOS sẽ gợi ý tối ưu: tự đổ Thùng rác sau 30 ngày, đưa file lên iCloud, xem danh sách app và tài liệu lớn. Ưu điểm: an toàn tuyệt đối. Nhược điểm: không đụng tới bộ nhớ đệm, không giải thích được "Dữ liệu hệ thống" gồm gì.</p>
<h3>2. Tidymint: dọn đủ việc, có tiếng Việt</h3>
<p><a href="{HOME}">Tidymint</a> là app dọn Mac, <b>dọn dẹp miễn phí, lõi mã nguồn mở</b> (giấy phép MIT), giao diện tiếng Việt. Một lần quét tìm bộ nhớ đệm, nhật ký, Downloads cũ, file lớn, file trùng, cho xem từng nhóm rồi bạn mới bấm Dọn; mục <b>Dọn theo ứng dụng</b> cho thấy Zalo, Chrome, Cốc Cốc, CapCut đang giữ gì (bộ nhớ đệm chọn sẵn, ảnh và file xếp theo tháng để bạn tự chọn, tin nhắn bị khoá); có bản đồ bong bóng cho thấy thư mục nào chiếm ổ; gỡ app kèm phần sót lại. Điểm khác biệt: <b>dọn thì chỉ chuyển vào Thùng rác</b> và có nút <b>Hoàn tác</b>, nên lỡ chọn nhầm vẫn lấy lại được.</p>
<h3>3. AppCleaner hoặc Pearcleaner: chuyên gỡ app</h3>
<p>Nếu bạn chỉ cần gỡ app cho sạch, <b>AppCleaner</b> (miễn phí) và <b>Pearcleaner</b> (miễn phí, mã nguồn mở) làm rất tốt việc này: kéo app vào, chúng liệt kê các file cài đặt, bộ nhớ đệm đi kèm để xoá cùng.</p>
<h3>4. OnyX: cho người rành máy</h3>
<p><b>OnyX</b> là công cụ bảo trì miễn phí lâu đời, có nhiều tuỳ chọn dọn và chỉnh hệ thống. Mạnh nhưng giao diện nhiều thuật ngữ, hợp với người đã quen macOS.</p>
{CTA}

<h2 id="tidymint-vs-cleanmymac">Tidymint và CleanMyMac khác nhau thế nào</h2>
<p>Nói thẳng: Tidymint <b>không thay được toàn bộ</b> CleanMyMac. Về dọn máy, Tidymint chỉ lo dọn dẹp và lấy lại dung lượng. Các công cụ Mint (menu bar, cửa sổ, kéo thả, copy) là phần thêm, không có trong bảng này.</p>
<figure class="fig-app"><img src="../smart.jpg" alt="Trang đầu Tidymint sau khi quét: phần an toàn để dọn, chia nhóm và ghi dung lượng" width="1600" height="1079" loading="lazy"><figcaption>Trang đầu Tidymint sau khi quét: phần an toàn để dọn, chia nhóm, ghi rõ dung lượng.</figcaption></figure>
<div class="tbl"><table>
<tr><th></th><th>Tidymint</th><th>CleanMyMac</th></tr>
<tr><td>Giá</td><td class="y">Dọn dẹp miễn phí, không tài khoản. Plus cho công cụ Mint: mua một lần, từ 3,99 USD</td><td>Khoảng 40 USD/năm/máy</td></tr>
<tr><td>Mã nguồn</td><td class="y">Lõi dọn dẹp mở (ai cũng đọc được)</td><td>Đóng</td></tr>
<tr><td>Khi dọn</td><td class="y">Chuyển vào Thùng rác, có Hoàn tác</td><td>Dọn theo thiết lập của app</td></tr>
<tr><td>Bảo vệ khỏi mã độc</td><td>Dựa vào XProtect và Gatekeeper sẵn trong macOS</td><td class="y">Có bộ quét riêng</td></tr>
<tr><td>Tối ưu hiệu năng, cập nhật app</td><td class="n">Không có</td><td class="y">Có</td></tr>
<tr><td>Thu thập dữ liệu sử dụng</td><td>Chỉ khi bạn đồng ý (số liệu sử dụng kèm số ngẫu nhiên của bản cài). Không cần tài khoản</td><td>Có (thông tin máy, thống kê sử dụng, nhật ký dọn), theo chính sách riêng tư của MacPaw</td></tr>
<tr><td>Tiếng Việt</td><td class="y">Có</td><td class="n">Không</td></tr>
<tr><td>Apple công chứng (notarize)</td><td class="y">Có, từ 1.0.0</td><td class="y">Có</td></tr>
<tr><td>Hỗ trợ</td><td>Qua email và GitHub</td><td class="y">Đội hỗ trợ chuyên nghiệp</td></tr>
</table></div>
<p><b>Nên chọn CleanMyMac</b> nếu bạn muốn một app trọn gói có bộ quét mã độc riêng và sẵn sàng trả phí. <b>Nên chọn Tidymint</b> nếu bạn chỉ cần máy gọn, ổ trống, và muốn biết chính xác cái gì bị xoá.</p>

<h2 id="cai-tidymint">Cài Tidymint trong 2 phút</h2>
<ol class="tl">
<li><span class="n">1</span><h4>Tải về</h4><p>Bấm <a href="{DL}">Tải Tidymint</a>, mở file zip, kéo Tidymint vào thư mục <b>Ứng dụng</b>.</p></li>
<li><span class="n">2</span><h4>Mở và bấm Mở</h4><p>Nhấp đúp Tidymint. macOS hỏi vì app tải từ Internet, bấm <b>Mở</b>.</p></li>
<li><span class="n">3</span><h4>Truy cập toàn bộ ổ đĩa <span class="opt">không bắt buộc</span></h4><p>Bật Tidymint trong mục <b>Truy cập toàn bộ ổ đĩa</b> để app đo được mọi thư mục.</p></li>
</ol>
<p>Hướng dẫn có hình chi tiết ở <a href="{HOME}cai-dat/">trang Cài đặt</a>. Ứng dụng cần macOS 14 trở lên, chạy được trên cả máy chip Apple silicon và chip Intel.</p>
""",
  faq=[
    ("CleanMyMac dùng thử được bao lâu?", "7 ngày với đầy đủ tính năng, áp dụng cho bản mua trên trang MacPaw, App Store và Setapp. Hết hạn thì phải mua mới dùng tiếp."),
    ("Dùng CleanMyMac crack có sao không?", "Rủi ro cao. App dọn dẹp cần quyền đọc toàn bộ ổ đĩa và mật khẩu quản trị, nên bản crack bị cài mã độc có thể đọc dữ liệu hoặc điều khiển máy từ xa. Jamf Threat Labs từng phát hiện app Mac lậu bị cài cửa hậu (01/2024)."),
    ("Tidymint có miễn phí không?", "Có. Dọn dẹp miễn phí trọn vẹn, không cần tài khoản, không thuê bao. Mintangle, Mintclip, Mintbar và Mintdrop có phần miễn phí, không hết hạn. Phần trả tiền là Tidymint Plus. Lõi dọn dẹp là mã nguồn mở theo giấy phép MIT."),
    ("Mac có cần app dọn dẹp không?", "Không bắt buộc. macOS tự quản lý khá tốt. App dọn dẹp hữu ích khi ổ gần đầy, nhất là máy 256 GB, hoặc khi mục Dữ liệu hệ thống phình to mà bạn không biết vì sao."),
    ("Gỡ CleanMyMac đang cài thế nào cho sạch?", "Thoát CleanMyMac (cả biểu tượng trên menu bar), rồi dùng tính năng Gỡ app của Tidymint hoặc AppCleaner để xoá app cùng các file đi kèm."),
  ],
  sources=[
    ("MacPaw: các phiên bản CleanMyMac và thời gian dùng thử", "https://macpaw.com/support/cleanmymac/knowledgebase/editions"),
    ("MacPaw: ngôn ngữ CleanMyMac hỗ trợ", "https://macpaw.com/support/cleanmymac/knowledgebase/languages"),
    ("MacPaw: chính sách riêng tư CleanMyMac", "https://macpaw.com/legal/cleanmymac-privacy-policy"),
    ("PricingSaaS: bảng giá CleanMyMac (ghi nhận 08/2026)", "https://pricingsaas.com/companies/cleanmymac"),
    ("Jamf Threat Labs: mã độc trong app Mac lậu (01/2024)", "https://www.jamf.com/blog/jtl-malware-pirated-applications/"),
    ("Apple: Mở app an toàn trên máy Mac", "https://support.apple.com/102445"),
  ],
  related=[("Cách xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/"), ("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="cleanmymac-alternative",
),

dict(
  lang="vi", slug="xoa-ung-dung-macbook", topic="disk", date="2026-10-26", read="6 phút đọc",
  title="Cách xoá ứng dụng trên MacBook sạch hoàn toàn | Tidymint",
  desc="Kéo app vào Thùng rác chưa xoá hết: cài đặt, bộ nhớ đệm vẫn còn. Hướng dẫn gỡ app trên MacBook đúng cách, kể cả macOS 26 Tahoe, và cách dọn phần sót lại.",
  crumb="Xoá ứng dụng trên MacBook",
  h1="Cách xoá ứng dụng trên MacBook sạch hoàn toàn",
  tldr="Cách chuẩn của Apple: thoát app, tìm app trong <b>Finder › Ứng dụng</b>, dùng trình gỡ cài đặt riêng nếu app có, nếu không thì kéo app vào <b>Thùng rác</b> rồi đổ Thùng rác. Nhưng cách này thường <b>để lại cài đặt, bộ nhớ đệm và dữ liệu</b> trong thư mục Thư viện. Muốn gỡ sạch, hãy dọn thêm các thư mục đó, hoặc dùng Tidymint (miễn phí, tiếng Việt) để tìm giúp.",
  toc=[("cach-1-finder","Cách 1: Xoá bằng Finder (cách của Apple)"),("cach-2-trinh-go","Cách 2: Dùng trình gỡ cài đặt của app"),
       ("macos-26","Lưu ý trên macOS 26 Tahoe"),("phan-sot-lai","Dọn phần sót lại cho sạch"),("cach-3-app","Cách 3: Gỡ sạch bằng Tidymint (miễn phí)"),
       ("khong-xoa-duoc","App không xoá được thì làm sao"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="cach-1-finder">Cách 1: Xoá bằng Finder (cách của Apple)</h2>
<ol class="steps">
<li><b>Thoát app</b> đang mở (nhấn Cmd+Q). Nếu app có biểu tượng trên menu bar, thoát cả ở đó.</li>
<li>Mở <b>Finder</b>, chọn <b>Ứng dụng</b> (Applications) ở thanh bên.</li>
<li>Kéo app vào <b>Thùng rác</b>, hoặc chọn app rồi vào <b>Tệp › Chuyển vào Thùng rác</b>. Nếu được hỏi, nhập mật khẩu máy.</li>
<li><b>Đổ Thùng rác</b> (Finder › Đổ Thùng rác) để lấy lại dung lượng thật sự.</li>
</ol>
<p>Apple lưu ý: xoá app <b>không xoá tài liệu bạn đã tạo</b> bằng app đó, và <b>không hủy gói thuê bao</b> đã mua trong app. Thuê bao phải hủy riêng trong App Store hoặc trên trang của hãng.</p>

<h2 id="cach-2-trinh-go">Cách 2: Dùng trình gỡ cài đặt của app</h2>
<p>Một số app lớn có trình gỡ riêng, ví dụ bộ Adobe, Microsoft Office, phần mềm diệt virus, driver máy in. Tìm file tên <b>Uninstall</b> hoặc <b>Uninstaller</b> trong thư mục của app, hoặc mục gỡ cài đặt trong phần Cài đặt của app.</p>
<p>Apple khuyên đây là <b>cách tốt nhất</b> nếu app có, vì trình gỡ xoá được cả mục khởi động cùng máy, tiện ích mở rộng và dữ liệu nằm ở nơi khác. Từng bước với hai app hay dùng: <a href="{HOME}go-chrome-tren-mac/">Google Chrome</a> và <a href="{HOME}go-zoom-tren-mac/">Zoom</a>.</p>

<h2 id="macos-26">Lưu ý trên macOS 26 Tahoe</h2>
<p>Trên các bản macOS cũ, bạn có thể vào Launchpad, giữ biểu tượng app đến khi rung rồi bấm dấu X. Từ <b>macOS 26 Tahoe</b>, Launchpad được gộp vào Spotlight và <b>không còn nút xoá app</b>. Vì vậy trên macOS 26, hãy dùng Finder (cách 1) hoặc trình gỡ cài đặt (cách 2). Không biết máy mình bản nào thì vào <b>menu Apple › Giới thiệu về máy Mac này</b>.</p>

<h2 id="phan-sot-lai">Dọn phần sót lại cho sạch</h2>
<p>Kéo app vào Thùng rác chỉ xoá file app chính. Các file app tạo ra trong lúc dùng vẫn nằm lại trong thư mục <b>Thư viện</b> (Library) của bạn, có app để lại vài GB.</p>
<p>Để mở: trong Finder bấm <b>Đi › Đi tới thư mục</b> (Shift+Cmd+G), gõ <code>~/Library</code>. Phần sót lại thường nằm ở:</p>
<div class="tbl"><table>
<tr><th>Thư mục</th><th>Chứa gì</th></tr>
<tr><td><code>~/Library/Application Support</code></td><td>Dữ liệu app (thường lớn nhất)</td></tr>
<tr><td><code>~/Library/Caches</code></td><td>Bộ nhớ đệm</td></tr>
<tr><td><code>~/Library/Preferences</code></td><td>File cài đặt (đuôi .plist)</td></tr>
<tr><td><code>~/Library/Containers</code></td><td>Dữ liệu của app tải từ App Store</td></tr>
<tr><td><code>~/Library/Saved Application State</code></td><td>Trạng thái cửa sổ đã lưu</td></tr>
<tr><td><code>~/Library/LaunchAgents</code></td><td>Mục tự chạy cùng máy</td></tr>
</table></div>
<div class="warn"><p>Chỉ chuyển vào Thùng rác những thư mục <b>mang đúng tên app hoặc tên hãng</b> (ví dụ <code>com.spotify.client</code>). Không chắc thì để lại. Đừng xoá cả thư mục Library.</p></div>

<h2 id="cach-3-app">Cách 3: Gỡ sạch bằng Tidymint (miễn phí)</h2>
<p>Dò tay từng thư mục khá mất công và dễ nhầm. Tidymint tự tìm phần sót lại giúp bạn:</p>
<figure class="fig-app"><img src="../apps.jpg" alt="Trang Gỡ app của Tidymint: app Zalo cùng dữ liệu và bộ nhớ đệm trong Library" width="1600" height="1079" loading="lazy"><figcaption>Gỡ app trong Tidymint: app và mọi file đi kèm hiện ra trước, bạn xem rồi mới chuyển vào Thùng rác.</figcaption></figure>
<ul>
<li><b>Tidymint</b> (dọn dẹp miễn phí, lõi mã nguồn mở, tiếng Việt): mục <b>Gỡ app</b> liệt kê app kèm bộ nhớ đệm, cài đặt, nhật ký, trạng thái đã lưu. Chỉ chọn sẵn file khớp đúng mã app (bundle id); file khớp theo tên hoặc có cơ sở dữ liệu bên trong thì để bạn tự quyết, tránh xoá nhầm dữ liệu như hộp thư hay ghi chú. Có thêm tab tìm <b>phần sót lại của app đã xoá từ trước</b> và file cài đặt cũ. App cài từ App Store hay cài cho mọi tài khoản cũng gỡ được: macOS hỏi mật khẩu quản trị trong hộp thoại của macOS, Tidymint không thấy mật khẩu. Mọi thứ chỉ chuyển vào Thùng rác; đổi ý thì bấm Hoàn tác, app và file đi kèm quay về chỗ cũ. Bạn quen tự kéo app vào Thùng rác? Từ bản 0.5.2 có thể bật <b>Gợi ý khi bỏ app vào Thùng rác</b> trong Cài đặt (tắt sẵn): khi đó Tidymint liệt kê những gì app đó để lại trong Library. Không tick sẵn, không tự xoá.</li>
<li><b>AppCleaner</b> (miễn phí) và <b>Pearcleaner</b> (miễn phí, mã nguồn mở): kéo app vào cửa sổ, app liệt kê các file liên quan để bạn chọn xoá.</li>
</ul>
{CTA}

<h2 id="khong-xoa-duoc">App không xoá được thì làm sao</h2>
<ul>
<li><b>Báo "đang được dùng"</b>: thoát hẳn app, kể cả biểu tượng trên menu bar. Vẫn không được thì khởi động lại máy rồi thử lại.</li>
<li><b>App của Apple</b> như Mail, Nhạc, Sách, Ghi chú, Bản đồ: là một phần của macOS nên không xoá được, và cũng không nên xoá.</li>
<li><b>App vẫn tự chạy sau khi xoá</b>: còn mục khởi động trong <code>~/Library/LaunchAgents</code> hoặc <b>Cài đặt hệ thống › Cài đặt chung › Mục đăng nhập</b>. Tắt hoặc xoá mục đó, từng bước có trong bài <a href="{HOME}tat-app-tu-mo-khi-khoi-dong-mac/">cách tắt app tự mở khi khởi động MacBook</a>.</li>
</ul>
""",
  faq=[
    ("Kéo app vào Thùng rác đã xoá hết chưa?", "Chưa. Cách này chỉ xoá file app chính. Cài đặt, bộ nhớ đệm và dữ liệu của app vẫn nằm trong thư mục Thư viện (~/Library) cho đến khi bạn tự dọn hoặc dùng app gỡ cài đặt."),
    ("Xoá app trên Launchpad được không?", "Trên macOS 15 trở về trước thì được với app tải từ App Store. Từ macOS 26 Tahoe, Launchpad gộp vào Spotlight và không còn nút xoá, nên hãy xoá trong Finder."),
    ("Xoá app có mất tài liệu không?", "Không. Tài liệu bạn tạo bằng app vẫn giữ nguyên. Chỉ dữ liệu riêng của app (trong Thư viện) mới bị xoá nếu bạn dọn phần sót lại."),
    ("Xoá app có hủy thuê bao không?", "Không. Thuê bao mua qua App Store phải hủy trong App Store › tài khoản › Đăng ký. Thuê bao mua trên web phải hủy trên trang của hãng."),
    ("Gỡ app bằng Tidymint có an toàn không?", "Tidymint chỉ chuyển app và phần sót lại vào Thùng rác, nên lỡ nhầm vẫn lấy lại được. App đang chạy được đánh dấu và không chọn sẵn."),
  ],
  sources=[
    ("Apple: Gỡ cài đặt app trên máy Mac", "https://support.apple.com/en-lamr/102610"),
    ("Switching to Mac: gỡ app trên macOS 26 Tahoe", "https://www.switchingtomac.com/how-to-uninstall-apps-on-mac/"),
  ],
  related=[("CleanMyMac miễn phí? Lựa chọn hợp pháp", "{HOME}cleanmymac-mien-phi/"), ("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="uninstall-apps-mac",
),

dict(
  lang="vi", slug="zalo-chiem-dung-luong-macbook", topic="apps", date="2026-10-27", read="6 phút đọc",
  title="Zalo chiếm bao nhiêu GB trên MacBook và cách dọn | Tidymint",
  desc="Zalo trên Mac lưu ảnh, file và bộ nhớ đệm trong ZaloData, có máy vài chục GB. Cách xem Zalo chiếm bao nhiêu, phần nào xoá được, phần nào mất tin nhắn.",
  crumb="Zalo chiếm dung lượng MacBook",
  h1="Zalo chiếm bao nhiêu GB trên MacBook và dọn thế nào",
  tldr="Zalo cất mọi thứ trong thư mục ẩn <code>~/Library/Application Support/ZaloData</code>. Phần nặng nhất là <b>ảnh và file trong tin nhắn</b> (thư mục <code>media</code>), rồi đến tin nhắn (<code>Database</code>, không được xoá) và bộ nhớ đệm (xoá thoải mái). Thoát Zalo trước, chuyển các thư mục cache vào Thùng rác, ảnh cũ thì tự chọn. Trên máy của tác giả, ZaloData chiếm 3,6 GB, trong đó 2,5 GB là ảnh và file.",
  toc=[("o-dau","Zalo trên Mac lưu dữ liệu ở đâu?"),("ben-trong","Bên trong ZaloData có gì, phần nào nặng?"),
       ("don-tay","Xoá bộ nhớ đệm Zalo bằng tay"),("anh-cu","Bỏ ảnh cũ, giữ ảnh mới"),("zalo-tu-don","Zalo có tự dọn không?"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="o-dau">Zalo trên Mac lưu dữ liệu ở đâu?</h2>
<p>Zalo cất toàn bộ dữ liệu của bạn trong một thư mục ẩn: <code>~/Library/Application Support/ZaloData</code>. Finder không hiện thư mục Library theo mặc định, nên nhiều người không biết nó tồn tại và chỉ thấy mục <b>Dữ liệu hệ thống</b> trong Cài đặt phình lên.</p>
<ol class="steps">
<li>Trong Finder bấm <b>Shift+Cmd+G</b> (Đi tới thư mục).</li>
<li>Dán <code>~/Library/Application Support/ZaloData</code>, nhấn Enter.</li>
<li>Chuột phải vào thư mục <b>ZaloData</b>, chọn <b>Lấy thông tin</b> để xem tổng dung lượng.</li>
</ol>
<p>Trên máy của tác giả (MacBook 228 GB, đo ngày 27/10/2026), ZaloData chiếm <b>3,6 GB</b>, và đó là sau khi đã xoá bớt; trước đó cũng hơn 10 GB. Trên diễn đàn VOZ có người lấy lại gần 30 GB chỉ bằng cách cài lại Zalo (máy Windows, 2024). Dùng nhiều nhóm, nhận nhiều ảnh thì vài chục GB là chuyện thường.</p>

<h2 id="ben-trong">Bên trong ZaloData có gì, phần nào nặng?</h2>
<p>Thư mục <code>media</code> là phần nặng nhất: ảnh, video, file bạn nhận trong tin nhắn, Zalo tải về để hiển thị. Trên máy của tác giả, <code>media</code> chiếm 2,5 GB trên tổng 3,6 GB, riêng thư mục con <code>resource</code> đã 2 GB.</p>
<div class="tbl"><table>
<tr><th>Thư mục</th><th>Chứa gì</th><th>Máy tác giả</th><th>Xoá được không</th></tr>
<tr><td><code>media/…/ZaloDownloads/resource</code></td><td>Ảnh, sticker, file đính kèm đã tải để hiển thị</td><td>2 068 MB</td><td>Được, nhưng mất bản trên máy này</td></tr>
<tr><td><code>media/…/ZaloDownloads/picture</code></td><td>Ảnh trong tin nhắn</td><td>101 MB</td><td>Như trên</td></tr>
<tr><td><code>media/…/ZaloDownloads/file</code></td><td>File người khác gửi</td><td>52 MB</td><td>Xem trước khi xoá, có thể là file công việc</td></tr>
<tr><td><code>Database</code>, <code>Partitions</code>, các file <code>.db</code></td><td>Tin nhắn, danh bạ, chỉ mục tìm kiếm</td><td>827 MB</td><td><b>Không.</b> Xoá là mất tin nhắn trên máy</td></tr>
<tr><td><code>Cache</code>, <code>Code Cache</code>, <code>GPUCache</code>, <code>DawnCache</code>, <code>resp_cache</code></td><td>Bộ nhớ đệm giao diện</td><td>215 MB</td><td>Được, Zalo tự tạo lại</td></tr>
<tr><td><code>media/update</code></td><td>Bản cài Zalo tải về để cập nhật</td><td>0 (có máy 100–300 MB)</td><td>Được, tải lại khi có bản mới</td></tr>
<tr><td><code>…/ZaloDownloads/fileThumb</code>, <code>richThumb</code>, <code>sticker</code></td><td>Ảnh thu nhỏ, sticker</td><td>nhỏ</td><td>Được, tự tải lại</td></tr>
</table></div>
<div class="warn"><p>Xoá ảnh trong <code>media</code> là xoá <b>bản lưu trên máy này</b>. Ảnh gần đây thường tải lại được khi mở lại cuộc trò chuyện; ảnh cũ có thể không còn trên máy chủ Zalo. Tin nhắn chữ không bị ảnh hưởng vì nằm ở <code>Database</code>.</p></div>

<h2 id="don-tay">Xoá bộ nhớ đệm Zalo bằng tay</h2>
<ol class="steps">
<li><b>Thoát Zalo hẳn</b> (Cmd+Q, kể cả biểu tượng trên menu bar). Zalo đang mở sẽ ghi lại hoặc khoá file.</li>
<li>Mở <code>~/Library/Application Support/ZaloData</code>.</li>
<li>Kéo các thư mục <code>Cache</code>, <code>Code Cache</code>, <code>GPUCache</code>, <code>DawnCache</code>, <code>resp_cache</code> và <code>media/update</code> vào <b>Thùng rác</b>.</li>
<li>Mở lại Zalo, dùng vài phút xem có gì lạ không, rồi mới <b>Đổ Thùng rác</b>.</li>
</ol>
<p>Không đụng vào <code>Database</code>, <code>Partitions</code> và các file đuôi <code>.db</code>.</p>

<h2 id="anh-cu">Bỏ ảnh cũ, giữ ảnh mới</h2>
<p>Trong <code>ZaloDownloads/picture</code> và <code>resource</code>, file xếp được theo ngày. Trong Finder chọn xem dạng <b>Danh sách</b>, sắp theo <b>Ngày sửa đổi</b>, chọn các file cũ hơn 6 tháng rồi kéo vào Thùng rác. Ảnh nào cần giữ thì lưu ra thư mục Ảnh trước.</p>
<p>Cách này hơi mất công vì hàng nghìn file nằm chung một thư mục, tên file không nói lên gì. Đây là lý do tác giả làm trang <b>Dọn theo ứng dụng</b> trong Tidymint: app gom ảnh Zalo theo tháng để bạn tick, chọn sẵn phần bộ nhớ đệm an toàn, khoá phần tin nhắn và đăng nhập, từ chối dọn khi Zalo đang mở, và mọi thứ vào Thùng rác với nút Hoàn tác. Tidymint dọn dẹp miễn phí, lõi mã nguồn mở, do một người Việt làm.</p>
<figure class="fig-app"><img src="../byapp.jpg" alt="Trang Dọn theo ứng dụng của Tidymint đang mở Zalo: bộ nhớ đệm chọn sẵn, ảnh trong tin nhắn chia theo tháng" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: bộ nhớ đệm Zalo chọn sẵn, ảnh tin nhắn xếp theo tháng.</figcaption></figure>
{CTA}

<h2 id="zalo-tu-don">Zalo có tự dọn không?</h2>
<p>Có, và nên thử trước khi dọn tay. Trong Zalo trên Mac, vào <b>Cài đặt › Quản lý dữ liệu</b>. Màn hình <b>Dữ liệu Zalo</b> chia dữ liệu làm ba phần:</p>
<figure class="fig-win"><img src="../zalo-quan-ly-du-lieu.jpg" alt="Màn hình Quản lý dữ liệu của Zalo trên Mac: Tin nhắn media 2,2 GB, Bộ nhớ đệm 103 MB, Dữ liệu hệ thống 590 MB" width="1200" height="968" loading="lazy"><figcaption>Màn hình Quản lý dữ liệu ngay trong Zalo (máy của tác giả, 27/10/2026).</figcaption></figure>
<ul>
<li><b>Tin nhắn media</b> (ảnh, video, file, ghi âm lưu trên máy): bấm mũi tên để xoá theo từng cuộc trò chuyện. Đây là phần nặng nhất, trùng với thư mục <code>media</code> ở trên.</li>
<li><b>Bộ nhớ đệm</b>: bấm biểu tượng thùng rác là xoá ngay, không mất gì.</li>
<li><b>Dữ liệu hệ thống</b> (tin nhắn văn bản và dữ liệu để app chạy): không xoá được ở đây, và cũng không nên.</li>
</ul>
<p>Hai điểm Zalo chưa làm: không cho xem ảnh nào cũ, ảnh nào nặng để chọn, và xoá là xoá hẳn, không qua Thùng rác. Muốn chọn theo tháng và có đường lùi thì dọn tay theo bảng ở trên, hoặc dùng Tidymint.</p>
""",
  faq=[
    ("Xoá cả thư mục ZaloData có sao không?", "Mất toàn bộ tin nhắn, ảnh và file đã lưu trên máy này, và phải đăng nhập lại. Chỉ nên xoá các thư mục bộ nhớ đệm như hướng dẫn."),
    ("Xoá bộ nhớ đệm Zalo có phải đăng nhập lại không?", "Không. Thông tin đăng nhập nằm ngoài các thư mục cache. Chỉ xoá cả ZaloData mới phải đăng nhập lại."),
    ("Dữ liệu hệ thống giảm bao nhiêu sau khi dọn Zalo?", "Đúng bằng phần bạn đã xoá, sau khi Đổ Thùng rác và khởi động lại máy để macOS tính lại."),
    ("Zalo Web có chiếm nhiều như vậy không?", "Không. Bản web lưu trong bộ nhớ đệm trình duyệt, xoá cache trình duyệt là hết."),
    ("Xoá trong Cài đặt › Quản lý dữ liệu của Zalo có lấy lại được không?", "Không. Zalo xoá thẳng, không qua Thùng rác. Ảnh cần giữ thì lưu ra ngoài trước."),
    ("Dọn Zalo bằng Tidymint có mất tin nhắn không?", "Không. Tidymint khoá mục tin nhắn và đăng nhập, không bao giờ chọn. Ảnh trong tin nhắn thì để bạn tự chọn theo tháng, và mọi thứ chỉ chuyển vào Thùng rác."),
  ],
  sources=[
    ("Apple: Tìm hiểu dung lượng lưu trữ trên máy Mac (Dữ liệu hệ thống)", "https://support.apple.com/vi-vn/102624"),
    ("VOZ: Zalo ngốn nhiều dung lượng của máy quá (3/2024)", "https://voz.vn/t/zalo-ngon-nhieu-dung-luong-cua-may-qua.930107/"),
  ],
  related=[("Xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/"), ("CleanMyMac miễn phí? Lựa chọn hợp pháp", "{HOME}cleanmymac-mien-phi/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="",
),

dict(
  lang="vi", slug="cai-dat", topic="start", date="2026-11-22", read="3 phút đọc",
  title="Cài Tidymint trên Mac: từng bước có ảnh | Tidymint",
  desc="Tải Tidymint, kéo vào Ứng dụng, bấm Mở và cấp quyền Truy cập toàn bộ ổ đĩa. Bốn bước, có ảnh.",
  crumb="Cài đặt từng bước",
  h1="Cài Tidymint trên Mac, từng bước có ảnh",
  tldr="Từ bản 1.0.0, Tidymint có chữ ký Developer ID và được <b>Apple công chứng</b>. Bạn tải về, kéo vào <b>Ứng dụng</b>, rồi bấm <b>Mở</b> khi macOS hỏi. Quyền Truy cập toàn bộ ổ đĩa không bắt buộc. Ảnh chụp trên macOS tiếng Anh; máy tiếng Việt có cùng vị trí, tên mục dịch trong ngoặc.",
  toc=[("b1","Bước 1: Tải và giải nén"),("b2","Bước 2: Kéo vào Ứng dụng"),("b3","Bước 3: Mở và bấm Mở"),
       ("b4","Bước 4: Cấp quyền Truy cập toàn bộ ổ đĩa"),("cap-nhat","Cập nhật bản mới"),("go-tidymint","Gỡ Tidymint"),("khong-thay","Vẫn không mở được?"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="b1">Bước 1: Tải và giải nén</h2>
<p>Bấm <a href="{DL}">Tải Tidymint</a>. File <b>Tidymint.zip</b> nằm trong thư mục <b>Downloads</b>. Nhấp đúp file zip, macOS tự giải nén ra app <b>Tidymint</b> ngay cạnh.</p>
<h2 id="b2">Bước 2: Kéo vào Ứng dụng</h2>
<p>Kéo <b>Tidymint</b> từ Downloads vào thư mục <b>Ứng dụng</b> (Applications) ở thanh bên Finder. Để ở Downloads cũng chạy được, nhưng vào Ứng dụng thì Spotlight tìm thấy, Dock giữ được, và không bị xoá nhầm khi dọn Downloads. File zip xoá được sau khi kéo xong.</p>
<img src="../../install-2-applications.jpg" alt="Tidymint nằm trong thư mục Ứng dụng" width="1200" height="800" loading="lazy" style="display:block;max-width:100%;height:auto;margin:12px 0 4px;border-radius:12px;border:1px solid var(--line)">
<h2 id="b3">Bước 3: Mở và bấm Mở</h2>
<p>Nhấp đúp Tidymint trong Ứng dụng. macOS báo app tải từ Internet và Apple đã kiểm, không thấy mã độc. Bấm <b>Mở</b> (Open).</p>
<h2 id="b4">Bước 4: Cấp quyền Truy cập toàn bộ ổ đĩa</h2>
<p>Bước này không bắt buộc, nhưng thiếu thì Mail, Tin nhắn và một phần thư mục Library sẽ hiện trống khi quét. Mở <b>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật</b> (System Settings › Privacy &amp; Security), bấm <b>Full Disk Access</b> (Truy cập toàn bộ ổ đĩa). Nhanh hơn: gõ "Full Disk" vào ô tìm kiếm góc trên trái cửa sổ Cài đặt.</p>
<p>Tìm dòng <b>Tidymint</b>, gạt công tắc sang bật. Chưa có dòng này thì bấm <b>+</b> ở cuối danh sách, chọn Tidymint trong Ứng dụng, bấm Mở. Nếu Tidymint đang mở, macOS sẽ yêu cầu thoát và mở lại app, bấm đồng ý.</p>
<img src="../../install-7-fulldisk.jpg" alt="Danh sách Full Disk Access với công tắc Tidymint bật" width="1000" height="1060" loading="lazy" style="display:block;max-width:min(720px,100%);height:auto;margin:12px auto 4px;border-radius:12px;border:1px solid var(--line)">
<p>Tidymint dùng quyền này để đo dung lượng, chuyển file vào Thùng rác và đọc Thùng rác (gồm Tự dọn Thùng rác của Plus, nếu bạn bật). Quét và dọn chạy ngay trên máy, không cần mạng; app tự kiểm bản mới, kèm vài số liệu sử dụng nếu bạn đồng ý, xem <a href="https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md">chính sách riêng tư</a>.</p>
{CTA}
<h2 id="cap-nhat">Cập nhật bản mới</h2>
<p>Có bản mới, Tidymint hiện một dòng báo kèm nút <b>Tải về</b> trong Cài đặt (app tự kiểm tra, hoặc bấm <b>Kiểm tra</b>). Cập nhật chỉ mất khoảng một phút:</p>
<ol>
<li>Thoát Tidymint. Tải <b>Tidymint.zip</b>, mở ra, kéo <b>Tidymint</b> vào <b>Ứng dụng</b> và bấm <b>Thay thế</b>.</li>
<li>Mở app. macOS hỏi thì bấm <b>Mở</b>.</li>
</ol>
<p>Lần nâng lên 1.0.0, macOS có thể hỏi lại quyền Ghi màn hình một lần. Cài đặt, giao diện, thư mục dự án và danh sách bỏ qua vẫn giữ nguyên.</p>
<h2 id="go-tidymint">Gỡ Tidymint</h2>
<p>Cách nhanh nhất là kéo Tidymint vào Thùng rác. Muốn sạch hẳn thì xoá thêm 4 mục nhỏ trong thư mục Thư viện (dưới 1 MB trên máy thử, nhiều hơn nếu Mintclip giữ ảnh). Những gì Tidymint đã dọn vẫn nằm nguyên trong Thùng rác; gỡ app chỉ làm mất nút <b>Hoàn tác</b>, muốn lấy lại file thì kéo nó ra khỏi Thùng rác như bình thường.</p>
<ol>
<li>Thoát Tidymint (biểu tượng trên menu bar › Thoát). Mở Finder › <b>Ứng dụng</b>, kéo <b>Tidymint</b> vào Thùng rác.</li>
<li>Muốn sạch hẳn: trong Finder bấm <b>Đi › Đi tới thư mục</b> (Shift‑Cmd‑G), dán từng đường dẫn dưới đây, rồi kéo mục hiện ra vào Thùng rác.</li>
</ol>
<div class="tbl"><table>
<tr><th>Đường dẫn</th><th>Là gì</th></tr>
<tr><td><code class="cp">~/Library/Application Support/Tidymint</code></td><td>Lịch sử dung lượng, ghi chú, nhật ký lần dọn gần nhất, dữ liệu các công cụ Mint (lịch sử và ảnh của Mintclip, kệ Mintdrop)</td></tr>
<tr><td><code class="cp">~/Library/Preferences/com.haitrung.diskcleanup.plist</code></td><td>Cài đặt: ngôn ngữ, giao diện, cỡ chữ, thư mục dự án, danh sách bỏ qua</td></tr>
<tr><td><code class="cp">~/Library/Caches/com.haitrung.diskcleanup</code></td><td>Bộ nhớ đệm macOS tạo khi app kiểm bản mới</td></tr>
<tr><td><code class="cp">~/Library/HTTPStorages/com.haitrung.diskcleanup</code></td><td>Như trên, phần macOS lưu cho kết nối mạng</td></tr>
</table></div>
<p>Đã bật đồng bộ iCloud của Plus thì còn thư mục <b>Tidymint</b> trong iCloud Drive, kéo vào Thùng rác nếu không dùng trên máy khác nữa.</p>
<p><code>com.haitrung.diskcleanup</code> là mã định danh của app từ hồi còn tên "Disk Cleanup", giữ lại để bản cập nhật dùng tiếp cài đặt của bạn. macOS còn tạo cho mỗi app một thư mục bộ nhớ đệm và một thư mục file tạm trong <code>/private/var/folders</code>; file tạm macOS tự xoá sau 3 ngày không dùng. Muốn xoá luôn bộ nhớ đệm, dán lệnh dưới đây vào Terminal để mở thư mục đó, rồi kéo thư mục <code>com.haitrung.diskcleanup</code> vào Thùng rác:</p>
<pre><code>open "$(getconf DARWIN_USER_CACHE_DIR)"</code></pre>
<p>Cài bằng Homebrew thì gỡ bằng một trong hai lệnh. Lệnh đầu chỉ gỡ app, giữ cài đặt để sau này cài lại như cũ; lệnh sau gỡ sạch cả 4 mục ở bảng trên:</p>
<pre><code>brew uninstall --cask tidymint</code></pre>
<pre><code>brew uninstall --zap --cask tidymint</code></pre>
<p>Không cần khởi động lại máy: Tidymint không cài tiến trình chạy nền, tiện ích hệ thống hay trình trợ giúp quyền quản trị. Dòng Tidymint trong <b>Truy cập toàn bộ ổ đĩa</b> để nguyên cũng được: không còn app thì quyền đó không có tác dụng; muốn xoá hẳn thì chọn dòng đó, bấm <b>−</b>. Trang <b>Gỡ ứng dụng</b> trong Tidymint cố ý không liệt kê chính Tidymint, để app không bao giờ tự chuyển mình vào Thùng rác giữa lúc đang dọn.</p>
<h2 id="khong-thay">Vẫn không mở được?</h2>
<ul>
<li>Tải lại <b>Tidymint.zip</b> từ <a href="{HOME}">tidymint.app</a>, giải nén rồi thay bản trong Ứng dụng.</li>
<li>Trong <b>Quyền riêng tư &amp; Bảo mật</b>, mục <b>Bảo mật</b>, xem dòng <i>Allow applications from</i> (Cho phép ứng dụng từ). Nếu đang chọn chỉ App Store thì đổi sang <i>App Store &amp; Known Developers</i> (App Store và nhà phát triển đã biết).</li>
<li>Máy công ty có thể bị quản trị viên khoá; khi đó hỏi IT.</li>
</ul>
""",
  faq=[
    ("Lần đầu mở Tidymint thế nào?", "Bấm đúp, rồi bấm Mở khi macOS hỏi. Tidymint có chữ ký Developer ID và được Apple công chứng."),
    ("Bản cũ báo không mở được?", "Bản 0.6.0 trở về trước chưa được công chứng. Hãy tải bản mới nhất."),
    ("Không cấp Truy cập toàn bộ ổ đĩa thì sao?", "App vẫn chạy và dọn được bộ nhớ đệm, file lớn, file trùng trong thư mục người dùng. Chỉ các thư mục được macOS bảo vệ như Mail, Tin nhắn hiện trống. Lần quét đầu, macOS sẽ hỏi riêng quyền vào Desktop, Documents, Downloads, bấm Cho phép là được; app cũng hiện một dải nhắc trên trang chủ kèm nút mở thẳng mục cài đặt này."),
  ],
  sources=[
    ("Apple: Mở app an toàn trên máy Mac", "https://support.apple.com/102445"),
    ("Apple: Kiểm soát quyền truy cập file và thư mục trên máy Mac", "https://support.apple.com/guide/mac-help/mchld5a35146/mac"),
    ("Apple: Gỡ cài đặt ứng dụng trên máy Mac", "https://support.apple.com/vi-vn/102610"),
    ("Homebrew: lệnh brew uninstall --zap", "https://docs.brew.sh/Manpage"),
  ],
  related=[("CleanMyMac miễn phí? Lựa chọn hợp pháp", "{HOME}cleanmymac-mien-phi/"), ("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="install",
),

dict(
  lang="en", slug="install", topic="start", date="2026-11-22", read="3 min read",
  title="How to Install Tidymint on Mac, With Screenshots | Tidymint",
  desc="Download Tidymint, drag it to Applications, click Open and grant Full Disk Access. Four steps with screenshots.",
  crumb="Install step by step",
  h1="Install Tidymint on your Mac, step by step",
  tldr="From 1.0.0 Tidymint is signed with Developer ID and <b>notarized by Apple</b>. Download it, drag it to <b>Applications</b> and click <b>Open</b> when macOS asks. Full Disk Access is optional.",
  toc=[("s1","Step 1: Download and unzip"),("s2","Step 2: Move to Applications"),("s3","Step 3: Open it and click Open"),
       ("s4","Step 4: Grant Full Disk Access"),("update","Updating to a new version"),("uninstall","Uninstall Tidymint"),("missing","Still won't open?"),("faq","FAQ")],
  body="""
<h2 id="s1">Step 1: Download and unzip</h2>
<p>Click <a href="{DL}">Download Tidymint</a>. <b>Tidymint.zip</b> lands in <b>Downloads</b>. Double-click it and macOS unzips the <b>Tidymint</b> app next to it.</p>
<h2 id="s2">Step 2: Move to Applications</h2>
<p>Drag <b>Tidymint</b> from Downloads to <b>Applications</b> in the Finder sidebar. It would run from Downloads too, but in Applications Spotlight finds it, the Dock keeps it, and a Downloads cleanup can't delete it by accident. You can delete the zip afterwards.</p>
<img src="../install-2-applications.jpg" alt="Tidymint inside the Applications folder" width="1200" height="800" loading="lazy" style="display:block;max-width:100%;height:auto;margin:12px 0 4px;border-radius:12px;border:1px solid var(--line)">
<h2 id="s3">Step 3: Open it and click Open</h2>
<p>Double-click Tidymint in Applications. macOS says the app came from the Internet and that Apple found no malware. Click <b>Open</b>.</p>
<h2 id="s4">Step 4: Grant Full Disk Access</h2>
<p>Optional, but without it Mail, Messages and parts of Library show as empty in scans. Open <b>System Settings › Privacy &amp; Security</b> and click <b>Full Disk Access</b>. Faster: type "Full Disk" in the search box at the top left of System Settings.</p>
<p>Find <b>Tidymint</b> and turn its switch on. If it is not listed, click <b>+</b> below the list, pick Tidymint in Applications and click Open. If Tidymint is running, macOS asks you to quit and reopen it; agree.</p>
<img src="../install-7-fulldisk.jpg" alt="Full Disk Access list with the Tidymint switch on" width="1000" height="1060" loading="lazy" style="display:block;max-width:min(720px,100%);height:auto;margin:12px auto 4px;border-radius:12px;border:1px solid var(--line)">
<p>Tidymint uses this permission to measure sizes, move files to the Trash and read the Trash (Trash rules in Plus included, if you turn them on). Scanning and cleaning run offline; the app checks for new versions by itself, with a few usage statistics if you say yes, see the <a href="https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md">privacy policy</a>.</p>
{CTA}
<h2 id="update">Updating to a new version</h2>
<p>When a new version is out, Tidymint shows a line with a <b>Download</b> button in Settings (it checks by itself, or click <b>Check Now</b>). Updating takes about a minute:</p>
<ol>
<li>Quit Tidymint. Download <b>Tidymint.zip</b>, open it, drag <b>Tidymint</b> to <b>Applications</b> and click <b>Replace</b>.</li>
<li>Open the app. If macOS asks, click <b>Open</b>.</li>
</ol>
<p>When you update to 1.0.0, macOS may ask for Screen Recording once more. Your settings, theme, project folders and ignore list stay as they were.</p>
<h2 id="uninstall">Uninstall Tidymint</h2>
<p>The quickest way is to drag Tidymint to the Trash. For a clean removal, also delete 4 small items in your Library folder (under 1 MB on our test Mac, more if Mintclip keeps images). Everything Tidymint cleaned stays in the Trash; uninstalling only removes the <b>Undo</b> button, and you can still drag any file back out of the Trash.</p>
<ol>
<li>Quit Tidymint (menu bar icon › Quit). Open Finder › <b>Applications</b> and drag <b>Tidymint</b> to the Trash.</li>
<li>For a clean removal: in Finder choose <b>Go › Go to Folder</b> (Shift‑Cmd‑G), paste each path below, and drag the item to the Trash.</li>
</ol>
<div class="tbl"><table>
<tr><th>Path</th><th>What it is</th></tr>
<tr><td><code class="cp">~/Library/Application Support/Tidymint</code></td><td>Disk usage history, notes, the last clean's log, data of the Mint tools (Mintclip's history and images, the Mintdrop shelf)</td></tr>
<tr><td><code class="cp">~/Library/Preferences/com.haitrung.diskcleanup.plist</code></td><td>Settings: language, theme, text size, project folders, ignore list</td></tr>
<tr><td><code class="cp">~/Library/Caches/com.haitrung.diskcleanup</code></td><td>Cache macOS creates when the app checks for updates</td></tr>
<tr><td><code class="cp">~/Library/HTTPStorages/com.haitrung.diskcleanup</code></td><td>Same, the part macOS keeps for network connections</td></tr>
</table></div>
<p>If you turned on iCloud sync in Plus, a <b>Tidymint</b> folder remains in iCloud Drive: drag it to the Trash if no other Mac uses it.</p>
<p><code>com.haitrung.diskcleanup</code> is the app's identifier from when it was called "Disk Cleanup", kept so updates go on using your settings. macOS also gives each app a cache folder and a temporary folder in <code>/private/var/folders</code>; it removes temporary files unused for 3 days. To remove the cache too, paste this into Terminal to open that folder, then drag the <code>com.haitrung.diskcleanup</code> folder to the Trash:</p>
<pre><code>open "$(getconf DARWIN_USER_CACHE_DIR)"</code></pre>
<p>Installed with Homebrew? Use one of two commands. The first removes the app and keeps your settings for a later reinstall; the second also removes all 4 items in the table:</p>
<pre><code>brew uninstall --cask tidymint</code></pre>
<pre><code>brew uninstall --zap --cask tidymint</code></pre>
<p>No restart needed: Tidymint installs no background process, system extension or privileged helper. The Tidymint line in <b>Full Disk Access</b> can stay: without the app it does nothing; to remove it, select the line and click <b>−</b>. Tidymint's own <b>Uninstall</b> page deliberately leaves Tidymint off the list, so the app never moves itself to the Trash in the middle of a clean.</p>
<h2 id="missing">Still won't open?</h2>
<ul>
<li>Download <b>Tidymint.zip</b> again from <a href="{HOME}">tidymint.app</a>, unzip it and replace the copy in Applications.</li>
<li>In <b>Privacy &amp; Security</b>, under <b>Security</b>, look at <i>Allow applications from</i>. If it is set to App Store only, switch to <i>App Store &amp; Known Developers</i>.</li>
<li>On a managed work Mac an administrator may have locked this; ask IT.</li>
</ul>
""",
  faq=[
    ("How do I open Tidymint the first time?", "Double-click it, then click Open when macOS asks. Tidymint is signed with Developer ID and notarized by Apple."),
    ("An older version won't open?", "Version 0.6.0 and earlier are not notarized. Download the latest version instead."),
    ("What if I skip Full Disk Access?", "The app still runs and cleans caches, large and duplicate files in your home folder. Only macOS-protected folders such as Mail and Messages show as empty. On the first scan macOS asks separately for Desktop, Documents and Downloads: click Allow. The home page also shows a reminder with a button that opens this setting."),
  ],
  sources=[
    ("Apple: Safely open apps on your Mac", "https://support.apple.com/102445"),
    ("Apple: Control access to files and folders on Mac", "https://support.apple.com/guide/mac-help/mchld5a35146/mac"),
    ("Apple: Uninstall apps on your Mac", "https://support.apple.com/en-us/102610"),
    ("Homebrew: brew uninstall --zap", "https://docs.brew.sh/Manpage"),
  ],
  related=[("Free CleanMyMac alternative (open source)", "{HOME}cleanmymac-alternative/"), ("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("Tidymint home", "{HOME}")],
  alt="cai-dat",
),

dict(
  lang="vi", slug="mac-tu-day-o", topic="disk", date="2026-10-27", read="7 phút đọc",
  title="Vì sao Mac tự đầy ổ dù không tải gì, và cách chặn | Tidymint",
  desc="Ổ Mac cứ đầy dần dù bạn không tải gì? Sáu thứ âm thầm ngốn chỗ: snapshot Time Machine, bộ nhớ đệm, sao lưu iPhone, Mail, đồ lập trình, model AI.",
  crumb="Mac tự đầy ổ",
  h1="Vì sao Mac tự đầy ổ dù bạn không tải gì, và cách chặn",
  tldr="Mac tự tăng vài GB trong khi bạn không làm gì thường là do một trong sáu chỗ: <b>snapshot Time Machine</b>, <b>bộ nhớ đệm app và trình duyệt</b>, <b>bản sao lưu iPhone/iPad</b>, <b>file đính kèm Mail và Tin nhắn</b>, <b>đồ lập trình</b> (Xcode, Docker, node_modules) hoặc <b>model AI tải về</b>. Bài này chỉ cách tìm xem máy bạn đang phình ở đâu và chặn nó quay lại, không xoá nhầm thứ cần giữ.",
  toc=[("vi-sao","Vì sao ổ tăng khi bạn không làm gì"),("tim","Truy tìm thủ phạm"),("snapshot","Snapshot Time Machine"),("cache","Bộ nhớ đệm tự tạo lại"),
       ("sao-luu","Sao lưu iPhone, iPad"),("mail","Đính kèm Mail và Tin nhắn"),("dev","Đồ lập trình"),("ai","Model AI và app tạo ảnh"),("chan","Tìm thủ phạm nhanh với Tidymint"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="vi-sao">Vì sao ổ tăng khi bạn không làm gì</h2>
<p>macOS và các app ghi file liên tục mà không hỏi: mỗi giờ một snapshot trước khi sao lưu, mỗi trang web một bộ nhớ đệm, mỗi ảnh bạn mở trong Tin nhắn một bản sao. Phần lớn rơi vào <b>Dữ liệu hệ thống</b> (máy cũ gọi là <b>Khác</b>), cái túi mà mục Dung lượng trong Cài đặt không giải thích được. Vì thế con số cứ leo lên trong khi thư mục Tài liệu vẫn y nguyên.</p>
<p><b>Tin tốt:</b> gần như toàn bộ đều tự tạo lại được, hoặc là bản sao của thứ bạn vẫn còn ở chỗ khác, nên bỏ đi không mất gì.</p>
<p><b>Tin xấu:</b> phải biết chỗ mà tìm, vì Finder giấu hầu hết các thư mục này.</p>

<h2 id="tim">Truy tìm thủ phạm</h2>
<ol class="steps">
<li>Mở <b>menu Apple › Cài đặt hệ thống › Cài đặt chung › Dung lượng</b>, ghi lại số của <b>Dữ liệu hệ thống</b>. Hôm sau xem lại. Lệch vài GB thì thủ phạm là một trong sáu mục dưới.</li>
<li>Trong Finder bấm <b>Shift+Cmd+G</b>, gõ <code>~/Library</code>, Enter. Chuyển sang xem dạng danh sách, sắp theo dung lượng (Hiển thị › Hiện tuỳ chọn hiển thị › Tính toán tất cả kích cỡ). <code>Caches</code>, <code>Application Support</code> và <code>Containers</code> thường đứng đầu.</li>
<li>Trong Terminal, <code>tmutil listlocalsnapshots /</code> liệt kê snapshot Time Machine. Nhiều hơn hai ba dòng là chúng đang giữ chỗ.</li>
</ol>
<p>Tidymint có trang <b>Bản đồ ổ đĩa</b> vẽ trực quan mỗi thư mục thành một quả bóng to nhỏ theo dung lượng thật, kèm chú thích dễ hiểu cho các thư mục hay gặp, và trang <b>Thống kê</b> vẽ biểu đồ dung lượng trống theo từng ngày (7, 30 hay 90 ngày), nên bạn thấy ngay ổ bắt đầu tụt từ hôm nào mà không phải ghi số ra giấy. Dọn dẹp miễn phí, lõi mã nguồn mở.</p>
<figure class="fig-app"><img src="../lens.jpg" alt="Bản đồ ổ đĩa của Tidymint: mỗi thư mục là một bong bóng, to nhỏ theo dung lượng" width="1600" height="1079" loading="lazy"><figcaption>Bản đồ ổ đĩa trong Tidymint: bong bóng càng to, thư mục càng nặng.</figcaption></figure>

<h2 id="snapshot">Snapshot Time Machine</h2>
<ul>
<li><b>Là gì:</b> khi bật sao lưu tự động, Time Machine chụp snapshot ổ khởi động khoảng mỗi giờ, mỗi bản giữ tối đa 24 giờ, giữ thêm một bản của lần sao lưu thành công gần nhất và một bản trước mỗi lần cập nhật macOS. macOS tự xoá khi cần chỗ, Finder không hiện.</li>
<li><b>Nhận ra:</b> <code>tmutil listlocalsnapshots /</code> ra nhiều ngày, hoặc mục Dung lượng ghi "Time Machine" hay "Sao lưu" là một khoản lớn.</li>
<li><b>Sửa:</b> thường không cần làm gì, vì macOS tự giải phóng chỗ này khi cần. Muốn bỏ ngay theo cách Apple hướng dẫn: tắt Sao lưu tự động trong cài đặt Time Machine, đợi vài phút rồi bật lại. Người quen Terminal có thể gõ <code>tmutil thinlocalsnapshots / 999999999999 4</code>.</li>
</ul>

<h2 id="cache">Bộ nhớ đệm tự tạo lại</h2>
<ul>
<li><b>Là gì:</b> <code>~/Library/Caches</code> và thư mục riêng của từng app trong <code>~/Library/Application Support</code>. Trình duyệt, Slack, Discord, Spotify, Zalo, Notion và nói chung app viết bằng Electron là thủ phạm quen; riêng trình duyệt đã 2–5 GB.</li>
<li><b>Nhận ra:</b> thư mục mang tên app hoặc mã app (<code>com.google.Chrome</code>, <code>com.spotify.client</code>) to và nội dung bên trong đã vài ngày tuổi.</li>
<li><b>Sửa:</b> thoát app, chuyển thư mục cache vào Thùng rác, mở lại app. App tự tạo lại phần cần. Không đụng <code>Database</code>, <code>.db</code>, <code>.sqlite</code> hay <code>Preferences</code>, đó là chỗ chứa đăng nhập và tin nhắn. Một số app có nút riêng: Chrome › Xoá dữ liệu duyệt web, Spotify › Cài đặt › Lưu trữ, Zalo › Cài đặt › Quản lý dữ liệu.</li>
</ul>

<h2 id="sao-luu">Sao lưu iPhone, iPad</h2>
<ul>
<li><b>Là gì:</b> mỗi lần sao lưu thiết bị vào Mac, một bản đầy đủ nằm ở <code>~/Library/Application Support/MobileSync/Backup</code>. Một bản sao lưu điện thoại 10–100 GB, và máy cũ đã bán vẫn để bản sao lưu lại mãi.</li>
<li><b>Nhận ra:</b> mục Dung lượng ghi "Tệp iOS", hoặc thư mục trên rất to.</li>
<li><b>Sửa:</b> trong Finder chọn thiết bị ở thanh bên, bấm <b>Quản lý bản sao lưu</b>, xoá bản của máy không còn dùng. Giữ bản mới nhất của máy đang dùng.</li>
</ul>

<h2 id="mail">Đính kèm Mail và Tin nhắn</h2>
<ul>
<li><b>Là gì:</b> Mail tải mọi file đính kèm của mọi tài khoản vào <code>~/Library/Mail</code>; Tin nhắn giữ mọi ảnh, video ai gửi cho bạn trong <code>~/Library/Messages/Attachments</code>. Cả hai lớn dần từng ngày và không bao giờ tự co lại.</li>
<li><b>Sửa:</b> Mail › Cài đặt › Tài khoản › tài khoản của bạn › Tải tệp đính kèm: chọn <b>Gần đây</b> hoặc <b>Không</b>, rồi Hộp thư › Xoá các mục đã xoá. Với Tin nhắn, trong mục Dung lượng mở <b>Tin nhắn</b> và xoá các đính kèm lớn ở đó, hoặc đặt Cài đặt › Cài đặt chung › Giữ tin nhắn trong một năm (lưu ý: tuỳ chọn này xoá luôn các cuộc trò chuyện cũ hơn một năm, không chỉ file). App dọn máy phải để yên hai thư mục này, Tidymint làm đúng vậy.</li>
</ul>

<h2 id="dev">Đồ lập trình</h2>
<ul>
<li><b>Là gì:</b> <code>DerivedData</code> của Xcode, máy ảo iOS và file hỗ trợ thiết bị cũ (<code>~/Library/Developer</code>, có thể lên hàng chục GB); file ổ đĩa duy nhất của Docker Desktop chỉ có phình không co; <code>node_modules</code> trong mọi dự án; bộ nhớ đệm Homebrew, npm, pip.</li>
<li><b>Sửa:</b> Xcode › Settings › Locations › DerivedData, xoá thư mục; <code>xcrun simctl delete unavailable</code>; Docker › Settings › Resources › Disk image size, rồi <code>docker system prune</code>; <code>npm cache clean --force</code>, <code>brew cleanup</code>. <code>node_modules</code> của dự án vài tháng không mở thì bỏ được, <code>npm install</code> là có lại.</li>
</ul>

<h2 id="ai">Model AI và app tạo ảnh</h2>
<ul>
<li><b>Là gì:</b> Ollama cất mọi model bạn từng tải trong <code>~/.ollama</code> (4–40 GB mỗi cái); Hugging Face đệm file tải về ở <code>~/.cache/huggingface</code>; các app Stable Diffusion giữ checkpoint và mọi ảnh đã tạo. Ít thứ nào trong số này hiện tên dễ hiểu ở mục Dung lượng.</li>
<li><b>Sửa:</b> <code>ollama list</code> rồi <code>ollama rm &lt;model&gt;</code> với model không dùng nữa; xoá mục cũ trong cache Hugging Face; chuyển ảnh đã tạo ra ổ ngoài. Đây là nhóm thư mục làm nhiều người bất ngờ nhất, nên Bản đồ ổ đĩa của Tidymint gọi tên chúng rõ ràng.</li>
</ul>
{CTA}
<h2 id="chan">Tìm thủ phạm nhanh với Tidymint</h2>
<p>Sáu chỗ ở trên là đúng những thư mục Tidymint quét: <b>Dọn ngay</b> gom bộ nhớ đệm, nhật ký, file cài đặt cũ thành từng nhóm có nhãn an toàn và chỉ dọn khi bạn bấm; <b>Bản đồ ổ đĩa</b> vẽ snapshot, sao lưu iPhone, thư mục Xcode, Docker, Ollama thành bóng to nhỏ kèm chú thích; <b>Dọn theo ứng dụng</b> cho thấy Zalo, Chrome, CapCut giữ gì, ảnh và video Zalo xếp theo tháng. Mọi thứ chỉ vào Thùng rác, có Hoàn tác. Dọn dẹp miễn phí, lõi mã nguồn mở, tiếng Việt.</p>
<h3>Để ổ không đầy lại</h3>
<ul>
<li><b>Thiếu chỗ lúc cần cập nhật?</b> Theo Apple, khởi động ở chế độ an toàn sẽ xoá một số bộ nhớ đệm hệ thống; chúng được tạo lại khi cần.</li>
<li><b>Đổ Thùng rác.</b> File trong Thùng rác vẫn tính dung lượng. Finder › Cài đặt › Nâng cao › Xoá các mục khỏi Thùng rác sau 30 ngày sẽ làm hộ bạn.</li>
<li><b>Đặt giới hạn ở app nào cho phép:</b> đính kèm Mail để Gần đây, Tin nhắn giữ một năm, Docker giới hạn file ổ đĩa, Spotify giới hạn cache.</li>
<li><b>Mỗi tháng xem một lần.</b> Năm phút nhìn bản đồ ổ đĩa đỡ hơn một lần hoảng khi hiện "ổ đĩa sắp đầy".</li>
</ul>
<p>Lỡ "dọn dẹp" quá tay? Đừng lo, Tidymint chỉ chuyển dữ liệu thừa vào Thùng rác, mọi thứ vẫn hoàn tác được nếu bạn đổi ý.</p>
""",
  faq=[
    ("Ổ Mac cứ tăng dần có phải virus không?", "Gần như không bao giờ. Phần tăng đến từ snapshot, bộ nhớ đệm, sao lưu và nhật ký mà macOS cùng app bình thường tự ghi. Quét bảo mật không hại gì, nhưng cách sửa là quản lý các thư mục đó, không phải cài diệt virus."),
    ("Sao Dữ liệu hệ thống tự lên xuống?", "macOS tạo snapshot Time Machine mỗi giờ và xoá khi cần chỗ, đồng thời dọn cache khi ổ chật. Con số bạn thấy là mục tiêu di động, nên so hai ngày cách nhau hữu ích hơn nhìn một lần."),
    ("Xoá cả thư mục Caches được không?", "Chuyển ~/Library/Caches vào Thùng rác nhìn chung an toàn, app tự tạo lại. Lần mở đầu sẽ chậm hơn và một số app mất nội dung ngoại tuyến. Tuyệt đối không xoá tay /System hay /private/var."),
    ("Dọn các thư mục này có mất ảnh hay tài liệu không?", "Không. Tài liệu, Màn hình chính, Ảnh và thư viện Ảnh nằm riêng. Các thư mục trong bài chứa bản sao, bộ nhớ đệm và sao lưu. Tránh xa cơ sở dữ liệu của Mail, Tin nhắn, thư viện Ảnh trừ khi dùng đúng cài đặt của app."),
    ("Tidymint có tự sửa chuyện này không?", "Tidymint tìm các thư mục, gắn nhãn từng nhóm an toàn, cần xem hay khoá, và chuyển phần bạn tick vào Thùng rác, có Hoàn tác. Không chạy ngầm, không tự xoá."),
  ],
  sources=[
    ("Apple: Giải phóng dung lượng lưu trữ trên máy Mac", "https://support.apple.com/vi-vn/102624"),
    ("Apple: Giới thiệu về snapshot cục bộ của Time Machine", "https://support.apple.com/vi-vn/102154"),
    ("Apple: Định vị và quản lý bản sao lưu iPhone, iPad", "https://support.apple.com/vi-vn/108809"),
  ],
  related=[("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/"), ("Xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="mac-storage-keeps-filling-up",
),

dict(
  lang="en", slug="mac-storage-keeps-filling-up", topic="disk", date="2026-10-27", read="7 min read",
  title="Why Your Mac Keeps Filling Up by Itself | Tidymint",
  desc="Mac storage grows while you change nothing? Six things quietly eat space: snapshots, caches, iPhone backups, Mail, dev tools, AI models. How to stop each one.",
  crumb="Mac keeps filling up",
  h1="Why your Mac keeps filling up on its own, and how to stop it",
  tldr="A Mac that gains gigabytes while you do nothing is usually growing in one of six places: <b>Time Machine local snapshots</b>, <b>app and browser caches</b>, <b>iPhone or iPad backups</b>, <b>Mail attachments</b>, <b>developer tools</b> (Xcode, Docker, node_modules) or <b>AI model downloads</b>. This guide shows how to find which one it is on your Mac and how to stop it coming back, without deleting anything you need.",
  toc=[("why","Why storage grows when you change nothing"),("find","Track down the culprit"),("snapshots","Time Machine local snapshots"),("caches","Caches that rebuild themselves"),
       ("backups","iPhone and iPad backups"),("mail","Mail and Messages attachments"),("dev","Developer tools"),("ai","AI models and image generators"),("stop","Free up the space with Tidymint"),("faq","FAQ")],
  body="""
<h2 id="why">Why storage grows when you change nothing</h2>
<p>macOS and the apps on it write files constantly without asking: a snapshot every hour before a backup, a cache for every web page, a copy of every photo you open in Messages. Most of this lands in <b>System Data</b> (older Macs call it <b>Other</b>), a bucket that Storage settings cannot explain. That is why the number keeps climbing while your Documents folder stays the same.</p>
<p><b>The good news:</b> almost all of it is either rebuilt automatically or is a copy of something you still have elsewhere, so it can go without loss.</p>
<p><b>The bad news:</b> you have to know where to look, because Finder hides most of these folders.</p>

<h2 id="find">Track down the culprit</h2>
<ol class="steps">
<li>Open <b>Apple menu › System Settings › General › Storage</b> and note the size of <b>System Data</b>. Come back a day later and compare. If it moved by gigabytes, the culprit is one of the six below.</li>
<li>In Finder press <b>Shift+Cmd+G</b>, type <code>~/Library</code> and press Enter. Switch to list view, sort by size (View › Show View Options › Calculate all sizes). <code>Caches</code>, <code>Application Support</code> and <code>Containers</code> are usually the top three.</li>
<li>In Terminal, <code>tmutil listlocalsnapshots /</code> lists Time Machine snapshots. More than two or three means they are holding space.</li>
</ol>
<p>Tidymint's <b>Space Lens</b> page draws every folder as a bubble sized by real usage, with plain-language notes on the common ones, and its <b>Statistics</b> page charts free space day by day (7, 30 or 90 days), so you can see the day the drop started instead of writing numbers down. Free to clean, with an open-source core.</p>

<h2 id="snapshots">Time Machine local snapshots</h2>
<ul>
<li><b>What it is:</b> when automatic backups are on, Time Machine takes a local snapshot of your startup disk about every hour and keeps each for up to 24 hours, plus one of your last successful backup and one before each macOS update. macOS removes them when it needs the space, and Finder does not show them.</li>
<li><b>How to tell:</b> <code>tmutil listlocalsnapshots /</code> shows several dates, or Storage settings lists "Time Machine" or "Backups" as a big item.</li>
<li><b>Fix:</b> usually nothing, because macOS frees this space on its own when needed. To clear them now the way Apple describes: turn off Back Up Automatically in Time Machine settings, wait a few minutes, then turn it back on. Terminal users can also run <code>tmutil thinlocalsnapshots / 999999999999 4</code>.</li>
</ul>

<h2 id="caches">Caches that rebuild themselves</h2>
<ul>
<li><b>What it is:</b> <code>~/Library/Caches</code> and the per-app folders in <code>~/Library/Application Support</code>. Browsers, Slack, Discord, Spotify, Zalo, Notion and Electron apps in general are the usual suspects; a browser alone can hold 2 to 5 GB.</li>
<li><b>How to tell:</b> the folders named after an app or a bundle id (<code>com.google.Chrome</code>, <code>com.spotify.client</code>) are large and their contents are days old.</li>
<li><b>Fix:</b> quit the app, move its cache folder to the Trash, reopen the app. It rebuilds what it needs. Do not touch <code>Database</code>, <code>.db</code>, <code>.sqlite</code> or <code>Preferences</code>; that is where logins and messages live. Some apps have their own button: Chrome › Clear browsing data, Spotify › Settings › Storage, Zalo › Settings › Data management.</li>
</ul>

<h2 id="backups">iPhone and iPad backups</h2>
<ul>
<li><b>What it is:</b> every time you back up a device to the Mac, a full copy goes to <code>~/Library/Application Support/MobileSync/Backup</code>. A phone backup is 10 to 100 GB, and old devices leave their backups behind forever.</li>
<li><b>How to tell:</b> Storage settings shows "iOS Files" or that folder is huge.</li>
<li><b>Fix:</b> in Finder select your device in the sidebar, click <b>Manage Backups</b>, delete backups of devices you no longer own. Keep the newest one for the phone you use.</li>
</ul>

<h2 id="mail">Mail and Messages attachments</h2>
<ul>
<li><b>What it is:</b> Mail downloads every attachment of every account into <code>~/Library/Mail</code>; Messages keeps every photo and video anyone sent you in <code>~/Library/Messages/Attachments</code>. Both grow by the day and never shrink on their own.</li>
<li><b>Fix:</b> Mail › Settings › Accounts › your account › Download Attachments: set to <b>Recent</b> or <b>None</b>, then Mailbox › Erase Deleted Items. For Messages, in Storage settings open <b>Messages</b> and delete large attachments from there, or set Settings › General › Keep Messages to one year (note: this deletes whole conversations older than a year, not only the files). Cleaner apps should leave these folders alone, and Tidymint does.</li>
</ul>

<h2 id="dev">Developer tools</h2>
<ul>
<li><b>What it is:</b> Xcode's <code>DerivedData</code>, iOS simulators and old device support files (<code>~/Library/Developer</code>, can reach tens of GB); Docker Desktop's single disk image that only ever grows; <code>node_modules</code> folders in every project; Homebrew, npm and pip caches.</li>
<li><b>Fix:</b> Xcode › Settings › Locations › DerivedData, delete the folder; <code>xcrun simctl delete unavailable</code>; Docker › Settings › Resources › Disk image size, then <code>docker system prune</code>; <code>npm cache clean --force</code>, <code>brew cleanup</code>. Old <code>node_modules</code> in projects you have not opened for months can go; <code>npm install</code> brings them back.</li>
</ul>

<h2 id="ai">AI models and image generators</h2>
<ul>
<li><b>What it is:</b> Ollama stores every model you have ever pulled in <code>~/.ollama</code> (4 to 40 GB each); Hugging Face caches downloads in <code>~/.cache/huggingface</code>; Stable Diffusion front ends keep checkpoints and every generated image. Few of these show up in Storage settings under a name you would recognise.</li>
<li><b>Fix:</b> <code>ollama list</code> then <code>ollama rm &lt;model&gt;</code> for models you no longer use; delete old entries in the Hugging Face cache; move generated images to an external drive. These are the folders that surprise people most, so they are called out by name in Tidymint's Space Lens.</li>
</ul>
{CTA}
<h2 id="stop">Free up the space with Tidymint</h2>
<p>The six places above are exactly what Tidymint scans: <b>Clean Now</b> groups caches, logs and old installers with a safety label on each group and cleans only when you click; <b>Space Lens</b> draws snapshots, iPhone backups, Xcode, Docker and Ollama folders as bubbles with plain-language notes; <b>Clean by App</b> shows what Zalo, Chrome and CapCut keep, with Zalo media sorted by month. Everything goes to the Trash, with Undo. Free to clean, open-source core.</p>
<h3>Keep it from coming back</h3>
<ul>
<li><b>Short on space for an update?</b> Apple says starting up in safe mode clears some system caches; they are rebuilt when needed.</li>
<li><b>Empty the Trash.</b> Files in the Trash still count. Finder › Settings › Advanced › Remove items from the Trash after 30 days does it for you.</li>
<li><b>Set limits where the app allows it:</b> Mail attachments to Recent, Messages to one year, Docker disk image size, Spotify cache size.</li>
<li><b>Check once a month.</b> Five minutes in a disk map beats a panic when the "disk almost full" warning appears.</li>
</ul>
<p>Cleaned a bit too much? No worries: Tidymint only moves leftovers to the Trash, so everything can be undone if you change your mind.</p>
""",
  faq=[
    ("Is it a virus if my Mac storage keeps growing?", "Almost never. The growth comes from snapshots, caches, backups and logs that macOS and ordinary apps write by design. A security scan does no harm, but the fix is managing those folders, not an antivirus."),
    ("Why does System Data go up and down by itself?", "macOS creates Time Machine local snapshots hourly and deletes them when space is needed, and it purges caches under pressure. The number you see is a moving target, which is why a day-apart comparison is more useful than one reading."),
    ("Can I delete the Caches folder entirely?", "Moving ~/Library/Caches to the Trash is generally safe; apps rebuild it. Expect slower first launches and lost offline content in some apps. Never delete /System or /private/var by hand."),
    ("Will clearing these folders delete my photos or documents?", "No. Documents, Desktop, Pictures and your Photos library are separate. The folders in this guide hold copies, caches and backups. Keep away from Mail, Messages and Photos library databases unless you are using the app's own settings."),
    ("Does Tidymint fix this automatically?", "It finds the folders, labels each group safe, review or locked, and moves what you tick to the Trash with an Undo. It does not run in the background or delete on its own."),
  ],
  sources=[
    ("Apple: Free up storage space on your Mac", "https://support.apple.com/102624"),
    ("Apple: About Time Machine local snapshots", "https://support.apple.com/102154"),
    ("Apple: Locate and manage backups of your iPhone, iPad, and iPod touch", "https://support.apple.com/108809"),
  ],
  related=[("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Tidymint home", "{HOME}")],
  alt="mac-tu-day-o",
),
dict(
  lang="vi", slug="adobe-chiem-dung-luong-mac", topic="apps", date="2026-12-18", read="6 phút đọc",
  title="Adobe chiếm bao nhiêu GB trên Mac, dọn chỗ nào | Tidymint",
  desc="Photoshop, Premiere, Lightroom ngốn hàng chục GB trên Mac. Phần nào là app, bộ nhớ đệm nào xoá được (Media Cache, Camera Raw, Experimentation), cách giới hạn.",
  crumb="Adobe chiếm dung lượng",
  h1="Adobe chiếm bao nhiêu GB trên Mac và chỗ nào dọn được",
  tldr="Bộ Adobe trên Mac gồm hai phần rất khác nhau: <b>phần cài đặt</b> (app, thư viện dùng chung, Camera Raw, plug-in) chiếm 10–15 GB và không dọn được, và <b>phần bộ nhớ đệm</b> (Media Cache của Premiere và After Effects, bộ nhớ đệm Camera Raw của Lightroom và Photoshop, file tạm Photoshop) có thể phình tới hàng trăm GB nhưng xoá được và app tự tạo lại. Bài này chỉ đúng chỗ của từng phần, kèm số đo thật trên một máy chỉ cài Photoshop.",
  toc=[("xoa-nhanh","Cách xoá cache Adobe: bản ngắn"),("hai-phan","Hai phần của Adobe trên ổ"),("do","Số đo thật trên một máy chỉ có Photoshop"),("media-cache","Media Cache của Premiere và After Effects"),("camera-raw","Bộ nhớ đệm Camera Raw"),("experimentation","Thư mục Experimentation và CCX Welcome"),("temp","File tạm Photoshop"),("cu","Bản cũ và bộ cài"),("gioi-han","Đặt giới hạn để không phải dọn lại"),("tidymint","Tìm nhanh với Tidymint")],
  body="""
<h2 id="xoa-nhanh">Cách xoá cache Adobe: bản ngắn</h2>
<p>Thoát mọi app Adobe trước. Rồi xoá từng bộ nhớ đệm ngay trong app của nó, để app biết file đã mất:</p>
<ol class="steps">
<li><b>Premiere:</b> <b>Premiere › Settings › Media Cache</b>, bấm <b>Delete</b> cạnh "Remove Media Cache Files". <b>After Effects:</b> <b>Preferences › Media &amp; Disk Cache</b>, bấm <b>Empty Disk Cache</b> và <b>Clean Database &amp; Cache</b>.</li>
<li><b>Lightroom Classic:</b> <b>Preferences › File Handling</b>, bấm <b>Purge Cache</b> ở mục Camera Raw Cache Settings. <b>Photoshop:</b> nút tương tự nằm trong Camera Raw Preferences › Performance.</li>
<li><b>Phần còn lại trong thư mục cache Adobe:</b> trong Finder bấm <b>Đi › Đi tới thư mục</b>, gõ <code>~/Library/Caches/Adobe</code>, xem các thư mục to nhất. Với <code>Experimentation</code> và <code>CCX Welcome</code>, đổi tên trước, một hai tuần sau mới xoá (chi tiết ở dưới).</li>
<li>Đổ Thùng rác để lấy lại dung lượng.</li>
</ol>
<p>Ảnh, dự án và chỉnh sửa của bạn không nằm trong các bộ nhớ đệm này. Thứ không giảm được khi xoá cache là phần cài đặt, nên xoá xong Adobe vẫn có thể chiếm từ 10 GB trở lên. Các mục dưới giải thích từng phần.</p>
<h2 id="hai-phan">Hai phần của Adobe trên ổ</h2>
<p>Nhiều người mở mục Dung lượng thấy Adobe chiếm vài chục GB rồi đi xoá cache mà số vẫn không giảm. Lý do: phần lớn dung lượng Adobe là <b>phần cài đặt</b>, không phải rác.</p>
<ul>
<li><b>Phần cài đặt:</b> bản thân app (Photoshop khoảng 6 GB, Premiere và After Effects mỗi cái tương tự), thư viện dùng chung ở <code>/Library/Application Support/Adobe</code> (Camera Raw, plug-in, CEP, Creative Cloud), và app Creative Cloud. Phần này chỉ giảm khi gỡ app hoặc gỡ bản cũ.</li>
<li><b>Phần bộ nhớ đệm:</b> Media Cache của Premiere và After Effects, bộ nhớ đệm Camera Raw, file tạm của Photoshop, bản tải về của Creative Cloud. Phần này app tự tạo lại, xoá được, và là nơi "Dữ liệu hệ thống" phình lên.</li>
</ul>
<p>Trên diễn đàn Adobe có người đo thư mục <code>~/Library/Caches/Adobe</code> tới 350 GB trên ổ 1 TB, xoá xong và đặt giới hạn 30 GB thì ổ trống thêm hơn 500 GB. Đó là phần thứ hai.</p>

<h2 id="do">Số đo thật trên một máy chỉ có Photoshop</h2>
<p>Máy đo: Mac mini, chỉ cài Photoshop 2026 và Creative Cloud, không dùng Premiere, Lightroom. Số đo ngày 27/10/2026.</p>
<div class="tbl"><table>
<tr><th>Chỗ</th><th>Dung lượng</th><th>Dọn được?</th></tr>
<tr><td><code>/Applications/Adobe Photoshop 2026</code></td><td>6,2 GB</td><td>Không, là app</td></tr>
<tr><td><code>/Library/Application Support/Adobe/CameraRaw</code> (hồ sơ ống kính, model AI của Camera Raw)</td><td>2,2 GB</td><td>Không nên, Photoshop cần khi mở ảnh RAW</td></tr>
<tr><td><code>/Library/Application Support/Adobe</code> phần còn lại (Desktop Common, Plug-Ins, CEP, thư viện CC)</td><td>2,4 GB</td><td>Không, thư viện dùng chung</td></tr>
<tr><td><code>/Applications/Utilities/Adobe Creative Cloud</code> và các app Adobe Sync, Experience</td><td>0,6 GB</td><td>Không</td></tr>
<tr><td><code>~/Library/Application Support/Adobe</code> (cài đặt cá nhân, CoreSync)</td><td>126 MB</td><td>Phần nhỏ</td></tr>
<tr><td><code>~/Library/Application Support/Adobe/Adobe Photoshop 2021</code></td><td>3 MB</td><td>Sót của bản cũ, xoá được</td></tr>
<tr><td>Bộ nhớ đệm Camera Raw, Media Cache</td><td>0</td><td>Có, khi tồn tại</td></tr>
</table></div>
<p>Tổng 11,5 GB, trong đó phần xoá được chỉ vài MB. Máy này không có Premiere và không mở ảnh RAW nên hai thư mục bộ nhớ đệm lớn nhất chưa xuất hiện. Máy dựng video hoặc chỉnh ảnh RAW hằng ngày sẽ có thêm các khoản dưới đây.</p>

<h2 id="media-cache">Media Cache của Premiere và After Effects</h2>
<ul>
<li><b>Là gì:</b> mỗi clip đưa vào Premiere hay After Effects được dựng sẵn file âm thanh và chỉ mục (.cfa, .pek, .ims) để kéo tua mượt. Theo Adobe, trên macOS chúng nằm trong <code>~/Library/Application Support/Adobe/Common</code> (hai thư mục Media Cache Files và Media Cache). Mặc định Premiere <b>không tự xoá</b> ("Do not delete cache files automatically" là lựa chọn mặc định), nên dự án xong rồi file vẫn nằm đó.</li>
<li><b>Nhận ra:</b> hai thư mục trên to hơn vài GB, hoặc mục Dung lượng ghi "Dữ liệu hệ thống" tăng vọt sau mỗi dự án video.</li>
<li><b>Sửa:</b> trong Premiere mở <b>Premiere › Settings › Media Cache</b>, bấm <b>Delete</b> cạnh "Remove Media Cache Files", chọn <b>Delete unused media cache files</b> (chỉ bỏ phần của clip không còn tìm thấy) hoặc <b>Delete all media cache files from the system</b> (đóng hết dự án trước; file được dựng lại tự động khi dự án cần). Cùng mục đó bật <b>Automatically delete cache files older than</b> (Adobe mặc định 90 ngày khi bật) hoặc <b>Automatically delete oldest cache files when cache exceeds</b> (mặc định 10% dung lượng ổ). After Effects: <b>After Effects › Preferences › Media &amp; Disk Cache</b>, bấm <b>Empty Disk Cache</b> và <b>Clean Database &amp; Cache</b>. Xoá tay bằng Finder cũng được khi đã thoát app: theo hướng dẫn của Adobe, xoá nội dung thư mục Common rồi đổ Thùng rác; mở lại dự án sẽ chờ dựng lại.</li>
</ul>

<h2 id="camera-raw">Bộ nhớ đệm Camera Raw</h2>
<ul>
<li><b>Là gì:</b> Lightroom Classic và Camera Raw trong Photoshop giữ dữ liệu ảnh gốc của mỗi ảnh RAW đã mở để lần sau dựng bản xem nhanh hơn. Theo Adobe, Lightroom Classic mặc định giới hạn cache này ở <b>5 GB</b>, và chính Adobe gợi ý nâng lên 10–20 GB để Develop nhanh hơn, nên nhiều máy đang để rất cao. Thư mục thường mang tên <code>Adobe Camera Raw 2</code> trong <code>~/Library/Caches</code> (hoặc nơi bạn tự chọn).</li>
<li><b>Nhận ra:</b> thư mục trên to, hoặc trong Lightroom Classic vào <b>Preferences › File Handling › Camera Raw Cache Settings</b> thấy Maximum Size đặt cao.</li>
<li><b>Sửa:</b> cùng chỗ đó bấm <b>Purge Cache</b> rồi hạ Maximum Size; trong Photoshop, mục tương ứng nằm ở Camera Raw Preferences › Performance. Xoá không ảnh hưởng ảnh gốc hay chỉnh sửa đã lưu (chỉnh sửa nằm trong catalog và file XMP), chỉ mở lại ảnh sẽ chậm hơn một nhịp.</li>
</ul>

<h2 id="experimentation">Thư mục Experimentation và CCX Welcome của Adobe</h2>
<p>Hai thư mục trong bộ nhớ đệm Adobe hay bị hỏi: <code>Experimentation</code> và <code>CCX Welcome</code>. Adobe chưa có trang chính thức nói bên trong là gì. Phần dưới là điều người dùng tự báo trên Adobe Community, cộng số đo trên máy thật.</p>
<ul>
<li><b>Là gì:</b> người dùng thấy <code>Experimentation</code> trong <code>Library/Caches/Adobe</code>, bên trong là các thư mục kiểu <code>ILST_24.0_LEARN</code>; một người cho rằng đó là bài hướng dẫn trong tab Learn của Illustrator. Dung lượng người dùng báo từ 500 MB tới 10 GB. <code>CCX Welcome</code> nằm ngay cạnh. Trên máy đo ở mục trước (chỉ có Photoshop), thư mục này chiếm 476 MB, phần lớn là ảnh và video cho màn hình chính của Creative Cloud (các thư mục learn, discover_panel, stock).</li>
<li><b>Nhận ra:</b> trong Finder bấm <b>Đi › Đi tới thư mục</b> (Shift+Cmd+G), gõ <code>~/Library/Caches/Adobe</code>, rồi xem thêm <code>/Library/Caches/Adobe</code>.</li>
<li><b>Sửa:</b> người dùng đã xoá báo không thấy lỗi gì, và thư mục được tạo lại sau đó. Cách ít rủi ro nhất, theo một Community Expert trên diễn đàn Adobe: thoát mọi app Adobe, đổi tên thư mục (thêm dấu $ ở đầu), dùng app bình thường một hai tuần, có ít nhất một lần khởi động lại máy. Không có lỗi thì chuyển thư mục đã đổi tên vào Thùng rác.</li>
</ul>

<h2 id="temp">File tạm Photoshop</h2>
<ul>
<li><b>Là gì:</b> khi thiếu RAM, Photoshop ghi tạm ra ổ (scratch disk), có thể hàng chục GB với file lớn và nhiều bước History. Thoát app bình thường thì phần này được trả lại; Adobe khuyên để trống ít nhất 100 GB trên ổ scratch.</li>
<li><b>Nhận ra:</b> ổ hết chỗ hoặc báo "Scratch disk full" ngay trong phiên Photoshop, và đầy lên theo thao tác.</li>
<li><b>Sửa:</b> thoát Photoshop (nếu app treo thì khởi động lại máy, macOS tự dọn thư mục tạm). Giảm số History States trong <b>Photoshop › Settings › Performance</b> (mặc định 50) để bớt ghi tạm, và ở <b>Settings › Scratch Disks</b> chọn ổ còn nhiều chỗ. Trên Windows Adobe hướng dẫn xoá tay file "Photoshop Temp" ở ổ C; trên Mac Adobe không chỉ xoá tay, chỉ cần thoát app và khởi động lại.</li>
</ul>

<h2 id="cu">Bản cũ và bộ cài</h2>
<ul>
<li><b>Là gì:</b> mỗi năm Adobe ra bản mới (Photoshop 2025, 2026), mỗi bản 5–6 GB. Khi cập nhật, hộp thoại Update của Creative Cloud có ô <b>Remove old versions</b> bật sẵn; ai từng bỏ tick (để giữ plug-in cũ chẳng hạn) thì máy đang có cả hai bản.</li>
<li><b>Nhận ra:</b> trong <code>/Applications</code> có hai thư mục cùng tên app khác năm.</li>
<li><b>Sửa:</b> gỡ bản cũ bằng app Creative Cloud (mục Installed, nút ba chấm, Uninstall), không kéo vào Thùng rác vì sẽ sót phần trong Library. Lần cập nhật sau để nguyên ô Remove old versions.</li>
</ul>

<h2 id="gioi-han">Đặt giới hạn để không phải dọn lại</h2>
<ol class="steps">
<li>Premiere: bật một trong hai lựa chọn tự xoá Media Cache (theo ngày hoặc theo dung lượng); với máy 256–512 GB, 30 ngày hoặc 20–30 GB là vừa. Adobe lưu ý thiết lập có hiệu lực sau khi mở lại app và dọn theo tuần.</li>
<li>Camera Raw: giữ Maximum Size ở 5–10 GB trừ khi chỉnh RAW mỗi ngày.</li>
<li>Creative Cloud: khi cập nhật, để nguyên ô Remove old versions.</li>
<li>Máy dựng video nhiều: chuyển Media Cache sang ổ SSD ngoài (cùng mục Media Cache, nút Browse; Adobe cũng khuyên dùng SSD riêng), ổ trong chỉ còn app.</li>
<li>RAM của Photoshop: theo Adobe, Photoshop mặc định giữ 70% RAM khả dụng cho riêng nó, nên trên máy 16 GB thấy Photoshop chiếm khoảng 8 GB dù đang rảnh là bình thường. Hay mở thêm app nặng thì vào <b>Photoshop › Settings › Performance</b>, ô <b>Let Photoshop Use</b>, giảm từng nấc 5% (cách Adobe khuyên), giữ trong khoảng <b>Ideal Range</b> Photoshop gợi ý, rồi mở lại app. Đánh đổi: RAM nhẹ đi thì khi làm file lớn Photoshop ghi tạm ra ổ (scratch disk) nhiều hơn, ổ trong có thể đầy nhanh hơn; trỏ <b>Scratch Disks</b> sang ổ còn nhiều chỗ để bù. Đọc thêm: <a href="{HOME}giai-phong-ram-mac/">có nên dùng app giải phóng RAM</a>.</li>
</ol>

<h2 id="tidymint">Tìm nhanh với Tidymint</h2>
<p>Tidymint có trang <b>Bản đồ ổ đĩa</b> vẽ từng thư mục thành quả bóng to nhỏ theo dung lượng thật, nên hai thư mục Media Cache và Camera Raw lộ ra ngay nếu chúng đang phình, và trang <b>Gỡ app</b> liệt kê bản Adobe cũ cùng phần sót lại. <b>Dọn ngay</b> hiện <code>~/Library/Caches/Adobe</code> thành một dòng trong nhóm Bộ nhớ đệm người dùng, kèm dung lượng, để bạn tự quyết bỏ hay giữ. Mọi thứ chỉ chuyển vào Thùng rác và có Hoàn tác.</p>
{CTA}
""",
  faq=[
    ("Xoá bộ nhớ đệm Adobe có mất ảnh hay dự án không?", "Không. Media Cache, bộ nhớ đệm Camera Raw và file tạm là bản dựng sẵn từ file gốc; file gốc và dự án nằm ở chỗ bạn lưu. Xoá xong app dựng lại, chỉ chậm hơn lúc mở."),
    ("Sao xoá cache rồi mà Adobe vẫn chiếm 10 GB?", "Đó là phần cài đặt: app, thư viện dùng chung, Camera Raw, plug-in. Chỉ giảm khi gỡ app hoặc gỡ bản cũ."),
    ("Bộ nhớ đệm Camera Raw của Adobe có xoá được không?", "Được. Đó là thư mục Adobe Camera Raw 2 trong ~/Library/Caches, trừ khi bạn đã dời đi chỗ khác. Xoá bằng nút Purge Cache trong Lightroom Classic (Preferences › File Handling) hoặc Photoshop (Camera Raw Preferences › Performance). Ảnh gốc và chỉnh sửa vẫn còn; lần sau mở ảnh, bản xem dựng lâu hơn một chút."),
    ("Thư mục CameraRaw 2 GB trong /Library/Application Support có xoá được không?", "Không nên. Đó là hồ sơ ống kính và model AI của Camera Raw, không phải bộ nhớ đệm. Xoá thì Photoshop tải lại hoặc lỗi khi mở ảnh RAW."),
    ("Xoá Media Cache bằng Finder hay trong Premiere?", "Trong Premiere an toàn hơn vì app biết file nào dự án đang mở còn dùng. Xoá bằng Finder chỉ nên làm khi đã thoát mọi app Adobe."),
    ("Dời Photoshop hay file tạm sang ổ ngoài có giảm RAM không?", "Không. Photoshop dùng bao nhiêu RAM do ô Let Photoshop Use trong Settings › Performance quyết định, cài ở ổ nào cũng vậy. Ổ ngoài chỉ nhận phần Photoshop ghi tạm (scratch disk) khi thiếu RAM, giúp ổ trong đỡ đầy."),
    ("Thư mục Experimentation của Adobe có xoá được không?", "Adobe chưa có câu trả lời chính thức. Người dùng đã xoá báo không thấy lỗi, và thư mục tự tạo lại. Cách cẩn thận: thoát app Adobe, đổi tên thư mục, chờ một hai tuần rồi mới chuyển vào Thùng rác."),
    ("Tidymint có dọn Adobe tự động không?", "Chưa có luật riêng cho Adobe. Bản đồ ổ đĩa và Gỡ app giúp tìm và gỡ bản cũ; phần bộ nhớ đệm bạn dọn theo bài này."),
  ],
  sources=[
    ("Adobe: Xoá media cache bằng Settings trong Premiere", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/clear-media-cache-using-preferences.html"),
    ("Adobe: Xoá file media cache thủ công (đường dẫn trên macOS)", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/delete-media-cache-files-manually.html"),
    ("Adobe: Tự động quản lý file Media Cache", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/automatically-manage-your-media-cache-files.html"),
    ("Adobe: Tối ưu hiệu năng Lightroom Classic (Camera Raw cache mặc định 5 GB)", "https://helpx.adobe.com/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"),
    ("Adobe: Cấu hình Performance trong Photoshop (Memory Usage mặc định 70%, History States)", "https://helpx.adobe.com/photoshop/desktop/get-started/settings-and-preferences/configure-photoshop-performance-preferences.html"),
    ("Adobe: Lỗi scratch disk đầy trong Photoshop", "https://helpx.adobe.com/photoshop/desktop/troubleshoot/performance-stability-issues/troubleshoot-scratch-disk-full-errors-in-photoshop.html"),
    ("Adobe: Lỗi Unable to allocate memory trong After Effects (Empty Disk Cache)", "https://helpx.adobe.com/after-effects/desktop/troubleshooting/fixed-and-known-issues/allocate-memory-error.html"),
    ("Adobe: Nâng cấp mượt lên bản Creative Cloud mới (Remove Old Versions)", "https://helpx.adobe.com/x-productkb/global/ensure_smooth_update_creative_cloud.html"),
    ("Adobe Community: Adobe cache chiếm quá nhiều Dữ liệu hệ thống (350 GB)", "https://community.adobe.com/questions-712/adobe-cache-takes-up-too-much-space-in-my-macbook-s-system-data-1177582"),
    ("Adobe Community: Thư mục cache Experimentation là gì?", "https://community.adobe.com/questions-652/what-s-this-experimentation-cache-folder-771935"),
    ("Adobe Community: Thư mục CCX Welcome và Experimentation có xoá được không?", "https://community.adobe.com/questions-602/ccx-welcome-and-experimentation-folders-ok-to-delete-1218118"),
  ],
  related=[("Vì sao Mac tự đầy ổ dù không tải gì", "{HOME}mac-tu-day-o/"), ("Xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="adobe-storage-mac",
),
dict(
  lang="en", slug="adobe-storage-mac", topic="apps", date="2026-12-18", read="6 min read",
  title="Clear Adobe Cache on Mac: What Is Safe to Delete | Tidymint",
  desc="How to clear Adobe cache on Mac: Media Cache, Camera Raw and Experimentation. What is safe to delete, what is the app itself, and how to cap the cache.",
  crumb="Adobe storage",
  h1="How much space Adobe takes on a Mac, and what you can actually delete",
  tldr="Adobe on a Mac is two very different things: the <b>installation</b> (apps, shared libraries, Camera Raw, plug-ins) at 10–15 GB that you cannot trim, and the <b>caches</b> (Premiere and After Effects Media Cache, the Camera Raw cache used by Lightroom and Photoshop, Photoshop scratch files) that can grow to hundreds of GB but are safe to clear because the apps rebuild them. This guide points at each one, with real numbers from a Mac that only has Photoshop installed.",
  toc=[("clear","How to clear Adobe cache: the short version"),("two-parts","The two parts of Adobe on your disk"),("measured","Real numbers from a Photoshop-only Mac"),("media-cache","Premiere and After Effects Media Cache"),("camera-raw","Camera Raw cache"),("experimentation","Experimentation and CCX Welcome folders"),("scratch","Photoshop scratch files"),("old","Old versions and installers"),("caps","Set limits so you never clean again"),("tidymint","Find it fast with Tidymint")],
  body="""
<h2 id="clear">How to clear Adobe cache: the short version</h2>
<p>Quit every Adobe app first. Then clear each cache from inside its own app, so the app knows the files are gone:</p>
<ol class="steps">
<li><b>Premiere:</b> <b>Premiere › Settings › Media Cache</b>, click <b>Delete</b> next to "Remove Media Cache Files". <b>After Effects:</b> <b>Preferences › Media &amp; Disk Cache</b>, then <b>Empty Disk Cache</b> and <b>Clean Database &amp; Cache</b>.</li>
<li><b>Lightroom Classic:</b> <b>Preferences › File Handling</b>, click <b>Purge Cache</b> under Camera Raw Cache Settings. <b>Photoshop:</b> the same button sits in Camera Raw Preferences › Performance.</li>
<li><b>The rest of the Adobe cache folder:</b> in Finder choose <b>Go › Go to Folder</b>, paste <code>~/Library/Caches/Adobe</code> and look at the biggest folders. For <code>Experimentation</code> and <code>CCX Welcome</code>, rename the folder first and delete it a week or two later (details below).</li>
<li>Empty the Trash to get the space back.</li>
</ol>
<p>Your photos, projects and edits are not part of any of these caches. What clearing cannot shrink is the installation itself, which is why Adobe can still show 10 GB or more afterwards. The sections below explain each part.</p>
<h2 id="two-parts">The two parts of Adobe on your disk</h2>
<p>People open Storage settings, see Adobe at tens of GB, clear a cache, and the number barely moves. The reason: most of Adobe's footprint is the <b>installation</b>, not junk.</p>
<ul>
<li><b>Installation:</b> the apps themselves (Photoshop about 6 GB, Premiere and After Effects similar), the shared libraries in <code>/Library/Application Support/Adobe</code> (Camera Raw, plug-ins, CEP, Creative Cloud), and the Creative Cloud app. This only shrinks when you uninstall an app or an old version.</li>
<li><b>Caches:</b> Premiere and After Effects Media Cache, the Camera Raw cache, Photoshop scratch files, Creative Cloud downloads. The apps rebuild these, they are safe to clear, and they are what makes "System Data" balloon.</li>
</ul>
<p>On Adobe's own forum a user measured <code>~/Library/Caches/Adobe</code> at 350 GB on a 1 TB drive; after clearing it and setting a 30 GB cap, free space rose by more than 500 GB. That is the second part.</p>

<h2 id="measured">Real numbers from a Photoshop-only Mac</h2>
<p>Machine: a Mac mini with Photoshop 2026 and Creative Cloud only, no Premiere, no Lightroom. Measured 27 Oct 2026.</p>
<div class="tbl"><table>
<tr><th>Where</th><th>Size</th><th>Can it go?</th></tr>
<tr><td><code>/Applications/Adobe Photoshop 2026</code></td><td>6.2 GB</td><td>No, it is the app</td></tr>
<tr><td><code>/Library/Application Support/Adobe/CameraRaw</code> (lens profiles, Camera Raw AI models)</td><td>2.2 GB</td><td>Better not, Photoshop needs it for RAW files</td></tr>
<tr><td>Rest of <code>/Library/Application Support/Adobe</code> (Desktop Common, Plug-Ins, CEP, CC Libraries)</td><td>2.4 GB</td><td>No, shared libraries</td></tr>
<tr><td><code>/Applications/Utilities/Adobe Creative Cloud</code> plus Adobe Sync and Experience</td><td>0.6 GB</td><td>No</td></tr>
<tr><td><code>~/Library/Application Support/Adobe</code> (your settings, CoreSync)</td><td>126 MB</td><td>Small</td></tr>
<tr><td><code>~/Library/Application Support/Adobe/Adobe Photoshop 2021</code></td><td>3 MB</td><td>Leftover from an old version, yes</td></tr>
<tr><td>Camera Raw cache, Media Cache</td><td>0</td><td>Yes, when present</td></tr>
</table></div>
<p>11.5 GB in total, of which only a few MB can go. This Mac has no Premiere and never opens RAW files, so the two big caches have not appeared yet. A Mac that edits video or RAW photos every day will have the items below on top.</p>

<h2 id="media-cache">Premiere and After Effects Media Cache</h2>
<ul>
<li><b>What it is:</b> for every clip you import, Premiere and After Effects build audio and index files (.cfa, .pek, .ims) so scrubbing stays smooth. According to Adobe, on macOS they live in <code>~/Library/Application Support/Adobe/Common</code> (the Media Cache Files and Media Cache folders). By default Premiere <b>does not delete them</b> ("Do not delete cache files automatically" is the default), so finished projects leave their cache behind.</li>
<li><b>How to spot it:</b> those folders are several GB, or System Data jumps after every video project.</li>
<li><b>Fix:</b> in Premiere open <b>Premiere › Settings › Media Cache</b>, click <b>Delete</b> next to "Remove Media Cache Files", then choose <b>Delete unused media cache files</b> (only clips that can no longer be found) or <b>Delete all media cache files from the system</b> (close all projects first; files are recreated automatically when a project needs them). In the same pane turn on <b>Automatically delete cache files older than</b> (Adobe's default once enabled is 90 days) or <b>Automatically delete oldest cache files when cache exceeds</b> (default 10% of the volume). After Effects: <b>After Effects › Preferences › Media &amp; Disk Cache</b>, then <b>Empty Disk Cache</b> and <b>Clean Database &amp; Cache</b>. Deleting by hand in Finder also works once the apps are closed: Adobe's own guide says to delete the contents of the Common folder and empty the Trash; the next project open waits while the cache rebuilds.</li>
</ul>

<h2 id="camera-raw">Camera Raw cache</h2>
<ul>
<li><b>What it is:</b> Lightroom Classic and Camera Raw in Photoshop keep the original image data of every RAW file you opened so previews build faster next time. According to Adobe, Lightroom Classic caps this at <b>5 GB</b> by default, and Adobe itself suggests raising it to 10–20 GB for a faster Develop module, so many Macs run it high. The folder is usually called <code>Adobe Camera Raw 2</code> inside <code>~/Library/Caches</code> (or wherever you pointed it).</li>
<li><b>How to spot it:</b> that folder is big, or in Lightroom Classic <b>Preferences › File Handling › Camera Raw Cache Settings</b> shows a high Maximum Size.</li>
<li><b>Fix:</b> in the same place click <b>Purge Cache</b>, then lower Maximum Size; in Photoshop the equivalent sits under Camera Raw Preferences › Performance. Purging does not touch your originals or your edits (those live in the catalog and XMP files); reopening an image is just a beat slower.</li>
</ul>

<h2 id="experimentation">Adobe Experimentation and CCX Welcome folders</h2>
<p>Two folders in Adobe's cache get asked about a lot: <code>Experimentation</code> and <code>CCX Welcome</code>. Adobe has no official page saying what either one holds. What follows is what users report on Adobe Community, plus what we measured.</p>
<ul>
<li><b>What it is:</b> users find <code>Experimentation</code> in <code>Library/Caches/Adobe</code>, with folders named like <code>ILST_24.0_LEARN</code> inside; one user believes they are the tutorials from Illustrator's Learn tab. Reported sizes run from 500 MB to 10 GB. <code>CCX Welcome</code> sits next to it. On our Photoshop-only Mac it took 476 MB, mostly images and videos for the Creative Cloud home screen (folders named learn, discover_panel and stock).</li>
<li><b>How to spot it:</b> in Finder choose <b>Go › Go to Folder</b> (Shift‑Cmd‑G) and paste <code>~/Library/Caches/Adobe</code>, then check <code>/Library/Caches/Adobe</code> too.</li>
<li><b>Fix:</b> users who deleted these folders report that nothing broke and that the folders came back later. The lowest-risk route, suggested by a Community Expert on Adobe's forum: quit every Adobe app, rename the folder (add a $ in front), use your apps as usual for a week or two with at least one restart, and if nothing broke, move the renamed folder to the Trash.</li>
</ul>

<h2 id="scratch">Photoshop scratch files</h2>
<ul>
<li><b>What it is:</b> when RAM runs out, Photoshop writes to disk (the scratch disk), potentially tens of GB with large files and many History steps. A normal quit gives the space back; Adobe recommends keeping at least 100 GB free on the scratch drive.</li>
<li><b>How to spot it:</b> the disk fills up or Photoshop reports "Scratch disk full" during a session, growing as you work.</li>
<li><b>Fix:</b> quit Photoshop (if it hung, restart the Mac; macOS clears its temp folder). Lower History States in <b>Photoshop › Settings › Performance</b> (default 50) to write less, and pick a drive with room under <b>Settings › Scratch Disks</b>. On Windows Adobe tells you to delete "Photoshop Temp" files by hand on the C: drive; on the Mac Adobe gives no manual deletion step, quitting and restarting is enough.</li>
</ul>

<h2 id="old">Old versions and installers</h2>
<ul>
<li><b>What it is:</b> Adobe ships a new version every year (Photoshop 2025, 2026), 5–6 GB each. The Creative Cloud update dialog has <b>Remove old versions</b> ticked by default; anyone who unticked it (to keep old plug-ins, say) now has both versions installed.</li>
<li><b>How to spot it:</b> two folders with the same app name and different years in <code>/Applications</code>.</li>
<li><b>Fix:</b> uninstall the old version through the Creative Cloud app (Installed, three-dot menu, Uninstall), not by dragging to the Trash, which leaves the Library parts behind. Next update, leave Remove old versions ticked.</li>
</ul>

<h2 id="caps">Set limits so you never clean again</h2>
<ol class="steps">
<li>Premiere: turn on one of the two automatic Media Cache options (by age or by size); on a 256–512 GB Mac, 30 days or 20–30 GB is plenty. Adobe notes the setting takes effect after a restart of the app and then runs weekly.</li>
<li>Camera Raw: keep Maximum Size at 5–10 GB unless you edit RAW daily.</li>
<li>Creative Cloud: leave Remove old versions ticked when updating.</li>
<li>Heavy video work: move the Media Cache to an external SSD (same Media Cache pane, Browse; Adobe recommends a dedicated SSD too) so the internal drive only holds the apps.</li>
<li>Photoshop memory: Adobe says Photoshop takes 70% of available RAM by default, so on a 16 GB Mac seeing it hold about 8 GB while idle is normal. If you often run other heavy apps, open <b>Photoshop › Settings › Performance</b>, lower <b>Let Photoshop Use</b> in 5% steps (Adobe's advice), stay inside the <b>Ideal Range</b> it suggests, and restart the app. The trade-off: with less RAM, Photoshop writes more scratch data to disk on large files, so the internal drive can fill faster; point <b>Scratch Disks</b> at a drive with room to spare. More: <a href="{HOME}free-up-ram-mac/">do RAM cleaners help a Mac?</a></li>
</ol>

<h2 id="tidymint">Find it fast with Tidymint</h2>
<p>Tidymint's <b>Space Lens</b> draws every folder as a bubble sized by its real footprint, so a swollen Media Cache or Camera Raw folder stands out at once, and <b>Uninstaller</b> lists old Adobe versions with their leftovers. <b>Clean Now</b> shows <code>~/Library/Caches/Adobe</code> as one line under User Cache Files, with its size, so you decide whether it goes. Everything goes to the Trash and can be undone.</p>
{CTA}
""",
  faq=[
    ("Does clearing Adobe caches lose photos or projects?", "No. Media Cache, the Camera Raw cache and scratch files are built from your originals; the originals and projects stay where you saved them. The apps rebuild the caches, just slower on the next open."),
    ("I cleared the cache and Adobe still takes 10 GB. Why?", "That is the installation: apps, shared libraries, Camera Raw, plug-ins. It only shrinks when you uninstall an app or an old version."),
    ("Can I delete the Adobe Camera Raw cache?", "Yes. It is the Adobe Camera Raw 2 folder in ~/Library/Caches, unless you moved it. Purge it from Lightroom Classic (Preferences › File Handling) or Photoshop (Camera Raw Preferences › Performance). Originals and edits stay; previews take a moment longer to build the next time."),
    ("Can I delete the 2 GB CameraRaw folder in /Library/Application Support?", "Better not. Those are lens profiles and Camera Raw AI models, not a cache. Remove them and Photoshop re-downloads them or fails on RAW files."),
    ("Delete Media Cache in Finder or inside Premiere?", "Inside Premiere is safer because the app knows which files open projects still use. Finder only once every Adobe app is closed."),
    ("Does moving Photoshop or its scratch files to an external drive reduce RAM use?", "No. How much RAM Photoshop uses is set by Let Photoshop Use in Settings › Performance, whatever drive it is installed on. An external drive only takes the scratch data Photoshop writes when RAM runs short, which keeps the internal drive from filling."),
    ("Can I delete the Adobe Experimentation folder?", "Adobe has no official answer. Users who deleted it report nothing broke and the folder came back. The careful way: quit Adobe apps, rename it, wait a week or two, then move it to the Trash."),
    ("Does Tidymint clean Adobe automatically?", "There is no dedicated Adobe rule yet. Space Lens and Uninstaller help you find and remove old versions; clear the caches as described here."),
  ],
  sources=[
    ("Adobe: Clear media cache using preferences in Premiere", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/clear-media-cache-using-preferences.html"),
    ("Adobe: Delete media cache files manually (macOS path)", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/delete-media-cache-files-manually.html"),
    ("Adobe: Automatically manage your Media Cache files", "https://helpx.adobe.com/premiere/desktop/troubleshooting/media-issues/automatically-manage-your-media-cache-files.html"),
    ("Adobe: Optimize Lightroom Classic performance (Camera Raw cache defaults to 5 GB)", "https://helpx.adobe.com/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"),
    ("Adobe: Configure Photoshop performance preferences (Memory Usage defaults to 70%, History States)", "https://helpx.adobe.com/photoshop/desktop/get-started/settings-and-preferences/configure-photoshop-performance-preferences.html"),
    ("Adobe: Troubleshoot scratch disk full errors in Photoshop", "https://helpx.adobe.com/photoshop/desktop/troubleshoot/performance-stability-issues/troubleshoot-scratch-disk-full-errors-in-photoshop.html"),
    ("Adobe: Unable to allocate memory error in After Effects (Empty Disk Cache)", "https://helpx.adobe.com/after-effects/desktop/troubleshooting/fixed-and-known-issues/allocate-memory-error.html"),
    ("Adobe: Ensure a smooth upgrade to the next Creative Cloud version (Remove Old Versions)", "https://helpx.adobe.com/x-productkb/global/ensure_smooth_update_creative_cloud.html"),
    ("Adobe Community: Adobe cache takes up too much space in System Data (350 GB)", "https://community.adobe.com/questions-712/adobe-cache-takes-up-too-much-space-in-my-macbook-s-system-data-1177582"),
    ("Adobe Community: What's this Experimentation cache folder?", "https://community.adobe.com/questions-652/what-s-this-experimentation-cache-folder-771935"),
    ("Adobe Community: CCX Welcome and Experimentation folders, OK to delete?", "https://community.adobe.com/questions-602/ccx-welcome-and-experimentation-folders-ok-to-delete-1218118"),
  ],
  related=[("Why a Mac keeps filling up by itself", "{HOME}mac-storage-keeps-filling-up/"), ("How to clear System Data on a Mac", "{HOME}clear-system-data-mac/"), ("Tidymint home", "{HOME}")],
  alt="adobe-chiem-dung-luong-mac",
),



dict(
  lang="en", slug="clear-system-data-mac", topic="disk", date="2026-10-26", read="8 min read",
  title="How to Clear System Data on Mac (Safely) | Tidymint",
  desc="System Data taking 50 GB or more? What it actually contains and 7 safe ways to shrink it: caches, Time Machine snapshots, Xcode, Docker.",
  crumb="Clear System Data on Mac",
  h1="How to clear System Data on Mac, safely",
  tldr="System Data is macOS's catch-all bucket for files that don't fit another category: caches, logs, local Time Machine snapshots, old iPhone backups, developer tools and more. You can shrink it safely by <b>restarting</b>, <b>emptying the Trash</b>, <b>deleting local snapshots</b>, <b>clearing user caches</b>, <b>removing old device backups</b> and cleaning <b>Xcode, Docker or AI model caches</b>. Never delete anything inside <code>/System</code> or <code>/private/var</code>.",
  toc=[("what","What is System Data?"),("check","Check how big it is"),("steps","7 safe ways to shrink System Data"),
       ("dont","What you should never delete"),("faster","The faster way: let Tidymint find it"),("faq","FAQ")],
  body="""
<h2 id="what">What is System Data?</h2>
<p>Apple describes System Data (called "Other" on older macOS) as a general category that measures storage used by Apple and third-party files that don't fit a more specific category. In practice, it usually includes:</p>
<ul>
<li>App and browser <b>caches</b>, logs and temporary files (<a href="{HOME}clear-cache-mac/">how to clear cache safely</a>; Adobe's caches alone can reach hundreds of GB, see <a href="{HOME}adobe-storage-mac/">how to clear Adobe cache</a>)</li>
<li><b>Local Time Machine snapshots</b> stored on your internal drive</li>
<li>Old <b>iPhone and iPad backups</b></li>
<li><b>Developer files</b>: Xcode build data, simulators, Docker disk images</li>
<li>For AI work: downloaded <b>model files</b> and package caches</li>
<li>Files macOS needs to run, like virtual memory and the sleep image (leave these alone)</li>
</ul>
<p>On a Mac that has been in use for a year or two, System Data can grow to 50 GB or more, and macOS gives you no button to clear it.</p>

<h2 id="check">Check how big it is</h2>
<p>Open <b>Apple menu › System Settings › General › Storage</b> (macOS 13 Ventura or later). Wait for the bar to finish calculating, then hover over the gray segment to see the System Data size. Note the number so you can see what each step frees.</p>

<h2 id="steps">7 safe ways to shrink System Data</h2>
<h3>1. Restart your Mac</h3>
<p>A restart clears temporary files and swap. It is free, safe, and sometimes frees several gigabytes on its own.</p>
<h3>2. Empty the Trash and your Downloads folder</h3>
<p>Files in the Trash still take space until you empty it. Old installers (<code>.dmg</code>, <code>.pkg</code>, <code>.zip</code>) in Downloads are a common hidden cost.</p>
<h3>3. Delete local Time Machine snapshots</h3>
<p>If you use Time Machine, macOS keeps snapshots on your internal drive for up to 24 hours and removes them when it needs space. Apple counts that space as available, so you can usually leave them. If space does not come back after a big clean-up, list and remove them in Terminal (more in <a href="{HOME}time-machine-local-snapshots-mac/">our guide to local snapshots</a>):</p>
<pre>tmutil listlocalsnapshots /
sudo tmutil deletelocalsnapshots 2026-10-20-101500</pre>
<p>Replace the date with one from the list. Your backups on the external Time Machine drive are not affected.</p>
<h3>4. Clear user caches</h3>
<p>Quit your apps, then in Finder press <b>Shift+Cmd+G</b> and go to <code>~/Library/Caches</code>. Move the folders of apps you recognize to the Trash. Apps rebuild what they need, so the first launch afterward may be a little slower.</p>
<div class="warn"><p>Use <code>~/Library/Caches</code> (with the tilde, your own folder), not <code>/Library/Caches</code> or <code>/System/Library/Caches</code>.</p></div>
<h3>5. Remove old iPhone and iPad backups</h3>
<p>Open <b>System Settings › General › Storage</b> and click the info button next to <b>iOS Files</b>. Delete backups of devices you no longer own or no longer need.</p>
<h3>6. Clean developer leftovers</h3>
<ul>
<li><b>Xcode build data</b>: move <code>~/Library/Developer/Xcode/DerivedData</code> to the Trash. Xcode recreates it.</li>
<li><b>Old simulators</b>: run <code>xcrun simctl delete unavailable</code>.</li>
<li><b>Docker</b>: run <code>docker system prune</code> to remove unused images and containers.</li>
<li><b>node_modules</b> in old projects you no longer work on.</li>
</ul>
<h3>7. Clean AI model caches</h3>
<ul>
<li><b>Ollama</b>: run <code>ollama list</code>, then <code>ollama rm model-name</code> for models you don't use.</li>
<li><b>Hugging Face</b>: downloaded models live in <code>~/.cache/huggingface</code>.</li>
</ul>
<p>A single local model can be several gigabytes, so this is often the biggest win on an AI workstation.</p>

<h2 id="dont">What you should never delete</h2>
<ul>
<li>Anything inside <code>/System</code>, <code>/private/var/vm</code> (virtual memory) or <code>/private/var/db</code></li>
<li>The whole <code>~/Library</code> folder, or your Photos and Mail libraries</li>
<li>Files you don't recognize. If you are not sure, leave it.</li>
</ul>
<p>Also be careful with "one click" cleaners that delete permanently. If something goes wrong, there is no undo.</p>

<h2 id="faster">The faster way: let Tidymint find it</h2>
<p>Steps 2 to 7 mean digging through hidden folders. <a href="{HOME}">Tidymint</a> is a Mac cleaner, free to clean, with an open-source core, that does the looking for you:</p>
<figure class="fig-app"><img src="../sysdata.jpg" alt="Tidymint's What is in System Data page: Xcode leftovers, caches and logs, browser temporary copies at 7.7 GB, Time Machine snapshots, each with a note" width="1600" height="1079" loading="lazy"><figcaption>What is in System Data: each part shows its size and where to handle it, or that macOS takes care of it.</figcaption></figure>
<ul>
<li><b>See what is in System Data.</b> In Space Lens, click <b>Disk full of "System Data"? See what is in it</b>. Tidymint lists the hidden space it can measure: iPhone and iPad backups, iOS update files, Xcode build files and simulator caches, Messages attachments, Docker, Time Machine snapshots. Each part has a plain note. Backups, update files and Xcode files can go to the Trash right there (backups are never pre-selected); for the rest it tells you where to handle it.</li>
<li><b>Browser temporary copies.</b> Chrome, and browsers built on it such as Edge and Brave, put a copy of themselves in a temporary folder when they open. A copy can be left behind, for example when the browser does not quit normally. macOS empties that folder when you restart, so Tidymint shows the size and leaves it to macOS. On our test Mac these copies took 7.6 GB.</li>
<li><b>Clean Now</b> finds user and app caches, logs, npm cache, old downloads and project drafts and shows them by group before you press Clean. <b>Clean by App</b> lists what Chrome, Edge, Zalo and CapCut keep. <b>Space Lens</b> draws a bubble map of what fills your disk, with plain-language notes for folders like <code>.ollama</code>.</li>
</ul>
<p>Everything you select <b>goes to the Trash first</b>, so you can check before you empty it.</p>
{CTA}
""",
  faq=[
    ("Is it safe to delete System Data on Mac?", "Parts of it, yes: caches, old downloads, local Time Machine snapshots, old device backups and developer build data are safe to remove. Files macOS needs to run, such as virtual memory, are not. Never delete anything inside /System or /private/var."),
    ("Why is my System Data so large?", "The usual causes are local Time Machine snapshots, app and browser caches, old iPhone backups, Xcode and Docker data, and downloaded AI models. On developer and AI machines it can pass 100 GB."),
    ("Will System Data shrink on its own?", "Partly. macOS removes local snapshots and some caches when space runs low, and a restart clears temporary files. It will not remove developer files, models or old backups for you."),
    ("Does restarting clear System Data?", "It clears temporary files and swap, which can free a few gigabytes. Larger items like snapshots and caches need the other steps."),
    ("Can Tidymint delete System Data?", "Not in one go, and nothing can safely. Tidymint shows what System Data is made of and lets you move iPhone backups, iOS update files and Xcode files to the Trash; caches, logs and old downloads go through Clean Now. It never touches Apple system folders."),
  ],
  sources=[
    ("Apple: Free up storage space on Mac", "https://support.apple.com/ht206996"),
    ("Macworld: How to delete Time Machine snapshots", "https://www.macworld.com/article/231067/how-to-delete-time-machine-snapshots-on-your-mac.html"),
  ],
  related=[("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Free CleanMyMac alternative", "{HOME}cleanmymac-alternative/")],
  alt="du-lieu-he-thong-mac",
),

dict(
  lang="en", slug="free-up-space-mac", topic="disk", date="2026-10-26", read="7 min read",
  title="How to Free Up Space on Mac: 10 Safe Ways | Tidymint",
  desc="Mac storage almost full? 10 safe ways to free up space on macOS: clear cache, find large and duplicate files, remove unused apps and leftovers.",
  crumb="Free up space on Mac",
  h1="How to free up space on Mac: 10 safe ways",
  tldr="Start with <b>System Settings › General › Storage</b> to see what is using space. Then work down this list: empty the Trash, clear Downloads, turn on <b>Optimize Storage</b>, <b>clear browser and app caches</b>, remove <b>large and duplicate files</b>, <b>uninstall apps</b> together with their leftovers, and delete old device backups. Tidymint, free to clean with an open-source core, can do most of this in one scan.",
  toc=[("look","First, see what is using space"),("ways","10 safe ways"),("cache","How to clear cache on Mac"),("faster","Do it in one scan with Tidymint"),("faq","FAQ")],
  body="""
<h2 id="look">First, see what is using space</h2>
<p>Open <b>Apple menu › System Settings › General › Storage</b>. The colored bar shows your biggest categories, and the list below lets you open Applications, Documents, Messages and more. If <b>System Data</b> is the largest, read our guide to <a href="{HOME}clear-system-data-mac/">clearing System Data</a>.</p>

<h2 id="ways">10 safe ways</h2>
<ol class="steps">
<li><b>Empty the Trash.</b> Deleted files keep using space until you do (<a href="{HOME}empty-trash-mac/">every way to empty the Trash on Mac</a>). In Storage you can also turn on <b>Empty Trash Automatically</b> after 30 days.</li>
<li><b>Clear Downloads.</b> Sort by size and remove old installers (<code>.dmg</code>, <code>.pkg</code>) and archives you have already opened.</li>
<li><b>Turn on Optimize Storage.</b> If you pay for iCloud, macOS can keep only recent files on your Mac and download the rest on demand. What each recommendation does: <a href="{HOME}optimize-storage-mac/">Optimize Storage on Mac, explained</a>.</li>
<li><b>Clear browser and app caches.</b> See the steps below, or the full guide on <a href="{HOME}clear-cache-mac/">how to clear cache on Mac without losing data</a>.</li>
<li><b>Find large files.</b> In Storage, open <b>Documents</b> and sort by size. Videos and old project exports are usually at the top. Step by step: <a href="{HOME}find-large-files-mac/">how to find large files on Mac</a>.</li>
<li><b>Remove duplicate files.</b> Photos and downloads often exist two or three times under different names.</li>
<li><b>Uninstall apps you don't use</b>, together with their caches and settings. Dragging an app to the Trash leaves those behind.</li>
<li><b>Delete old iPhone and iPad backups</b> under Storage › iOS Files.</li>
<li><b>Clean Messages attachments.</b> Storage › Messages lists large photos and videos from old chats.</li>
<li><b>Move big libraries to an external drive.</b> Apple supports moving your Photos library and iMovie projects.</li>
</ol>

<h2 id="cache">How to clear cache on Mac</h2>
<h3>Safari</h3>
<p>Open <b>Safari › Settings › Advanced</b> and turn on <b>Show features for web developers</b>. Then choose <b>Develop › Empty Caches</b>.</p>
<h3>Chrome</h3>
<p>Open <b>Chrome › Settings › Privacy and security › Delete browsing data</b>, tick <b>Cached images and files</b> only (leave passwords and cookies), and click <b>Delete data</b>.</p>
<h3>App caches</h3>
<p>Quit your apps, press <b>Shift+Cmd+G</b> in Finder and go to <code>~/Library/Caches</code>. Move folders of apps you recognize to the Trash. Chat and design apps like Slack, Notion and VS Code often keep gigabytes here.</p>
<div class="warn"><p>Clearing caches frees space for a while, but apps rebuild them as you use them. It is maintenance, not a permanent fix. Large files, duplicates and unused apps give longer-lasting results.</p></div>

<h2 id="faster">Do it in one scan with Tidymint</h2>
<p><a href="{HOME}">Tidymint</a> is a Mac cleaner, free to clean, with an open-source core, that covers most of this list: Clean Now for caches, logs and old downloads (shown by group before you press Clean); Clean by App for Chrome, Edge, Zalo and CapCut; Large Files (never pre-selected); Duplicates that keeps the best copy; an Uninstaller that finds leftovers, even from apps you removed long ago; and Space Lens to see where the space went. Everything goes to the Trash first.</p>
{CTA}
""",
  faq=[
    ("What takes up the most space on a Mac?", "Usually videos and photos, apps and their data, iPhone backups, and System Data such as caches and Time Machine snapshots. System Settings › General › Storage shows the breakdown for your Mac."),
    ("Is it safe to clear cache on Mac?", "Yes, for your user caches in ~/Library/Caches and browser caches. Apps rebuild them as needed. Avoid system cache folders under /System or /Library."),
    ("How much free space should a Mac have?", "There is no official number, but keeping at least 10 to 15 percent of the drive free gives macOS room for updates, swap and snapshots."),
    ("Does Optimize Storage delete my files?", "No. Files stay in iCloud and download again when you open them. You need enough iCloud storage for this to work."),
    ("Is Tidymint free?", "Yes. Cleaning is completely free, with no account and no subscription. Mintangle, Mintclip, Mintbar and Mintdrop each have a free part with no time limit. The paid part is Tidymint Plus. The cleaning core is open source under the MIT licence."),
  ],
  sources=[
    ("Apple: Free up storage space on Mac", "https://support.apple.com/ht206996"),
    ("Apple: Uninstall apps on your Mac", "https://support.apple.com/en-lamr/102610"),
  ],
  related=[("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("Free CleanMyMac alternative", "{HOME}cleanmymac-alternative/")],
  alt="giai-phong-dung-luong-macbook",
),

dict(
  lang="en", slug="cleanmymac-alternative", topic="compare", date="2026-11-22", read="6 min read",
  title="Free CleanMyMac Alternative (Open Source) | Tidymint",
  desc="Free CleanMyMac alternative? Compare Tidymint, AppCleaner, Pearcleaner, OnyX and the tools built into macOS, including what each one can't do.",
  crumb="Free CleanMyMac alternative",
  h1="The best free CleanMyMac alternatives",
  tldr="CleanMyMac has no free tier, only a <b>7-day trial</b>, then about <b>$40 a year</b> for one Mac. If you mainly need to <b>clear caches, uninstall apps cleanly and get disk space back</b>, free options cover it: <b>Tidymint</b> (all-in-one, free to clean), <b>AppCleaner</b> and <b>Pearcleaner</b> (uninstallers), <b>OnyX</b> (maintenance for power users) and macOS's own Storage settings. None of them replace CleanMyMac's malware scanner.",
  toc=[("price","What CleanMyMac costs"),("need","What do you actually need?"),("options","5 free alternatives"),("compare","Tidymint vs CleanMyMac"),("faq","FAQ")],
  body="""
<h2 id="price">What CleanMyMac costs</h2>
<p>CleanMyMac by MacPaw offers a <b>7-day free trial</b> with full features. After that, pricing seen in August 2026 was:</p>
<div class="tbl"><table>
<tr><th>Plan</th><th>Billed yearly</th><th>Billed monthly</th></tr>
<tr><td>1 Mac</td><td>about $40/year ($3.33/mo)</td><td>$9.95/mo</td></tr>
<tr><td>2 Macs</td><td>about $64/year</td><td>$15.95/mo</td></tr>
<tr><td>5 Macs</td><td>about $128/year</td><td>$32.95/mo</td></tr>
</table></div>
<p>A one-time purchase is also sold, but it does not include the next major version. Prices vary by country and tax.</p>
<div class="warn"><p>Skip "free" cracked copies. A cleaner asks for Full Disk Access and your admin password, and Jamf Threat Labs has documented pirated Mac apps carrying backdoors.</p></div>

<h2 id="need">What do you actually need?</h2>
<div class="tbl"><table>
<tr><th>Task</th><th>macOS built-in</th><th>Tidymint</th><th>CleanMyMac</th></tr>
<tr><td>Clear caches, logs, temp files</td><td class="n">Manual</td><td class="y">Yes</td><td class="y">Yes</td></tr>
<tr><td>Explain what System Data contains</td><td class="n">No</td><td class="y">Yes (Space Lens)</td><td class="y">Yes</td></tr>
<tr><td>Uninstall apps with leftovers</td><td class="n">Leaves leftovers</td><td class="y">Yes</td><td class="y">Yes</td></tr>
<tr><td>Find duplicates and large files</td><td class="n">Large files only</td><td class="y">Yes</td><td class="y">Yes</td></tr>
<tr><td>Malware protection</td><td class="y">Built in: XProtect, Gatekeeper</td><td>Relies on macOS's built-in layers, no scanner of its own</td><td class="y">Own scanner</td></tr>
<tr><td>Performance tools, app updates</td><td class="n">No</td><td class="n">No</td><td class="y">Yes</td></tr>
<tr><td>Undo after cleaning</td><td class="n">No</td><td class="y">Yes, everything goes to the Trash first</td><td>Some items</td></tr>
</table></div>

<h2 id="options">5 free alternatives</h2>
<h3>1. Tidymint: all-in-one cleaner, free to clean</h3>
<p><a href="{HOME}">Tidymint</a> covers cleanup, clean-by-app pages for browsers and messengers, duplicates, large files, an uninstaller with undo, a bubble map of your disk and a menu bar indicator. Its defining rule: <b>cleaning goes to the Trash</b>, and nothing is deleted permanently until you empty it or turn on Trash rules in Plus (off by default). Its cleaning core is MIT-licensed, cleaning works offline, and the app is in English and Vietnamese. Built with AI and developer workflows in mind, it also knows folders like <code>.ollama</code> and project drafts.</p>
<h3>2. AppCleaner: the classic uninstaller</h3>
<p>Free. Drag an app onto its window and it lists the related files to remove. Does one thing well.</p>
<h3>3. Pearcleaner: open-source uninstaller</h3>
<p>Free and open source. A modern uninstaller that also finds orphaned files from apps you already removed.</p>
<h3>4. OnyX: maintenance for power users</h3>
<p>Free and long-running. Many cleaning and system options, but the interface assumes you know macOS well.</p>
<h3>5. macOS Storage settings</h3>
<p><b>System Settings › General › Storage</b> offers Optimize Storage, Empty Trash Automatically and lists of large documents. Completely safe, but it doesn't touch caches or explain System Data.</p>
{CTA}

<h2 id="compare">Tidymint vs CleanMyMac</h2>
<p>To be clear: Tidymint does not replace all of CleanMyMac. As a cleaner, it focuses on cleaning and disk space. The Mint tools (menu bar, windows, drag and drop, clipboard) are extras, not in this table.</p>
<div class="tbl"><table>
<tr><th></th><th>Tidymint</th><th>CleanMyMac</th></tr>
<tr><td>Price</td><td class="y">Free to clean, no account. Plus for the Mint tools: one-time, from $3.99</td><td>About $40/year per Mac</td></tr>
<tr><td>Source code</td><td class="y">Cleaning core open (MIT)</td><td>Closed</td></tr>
<tr><td>When cleaning</td><td class="y">Moves to Trash, with Undo</td><td>Follows the app's own settings</td></tr>
<tr><td>Malware protection</td><td>Relies on XProtect and Gatekeeper built into macOS</td><td class="y">Own scanner</td></tr>
<tr><td>Performance tools, app updates</td><td class="n">No</td><td class="y">Yes</td></tr>
<tr><td>Usage data collection</td><td>Only if you say yes (usage statistics with a random number for this copy). No account needed</td><td>Yes (device info, usage statistics, cleanup logs), per MacPaw's privacy policy</td></tr>
<tr><td>Languages</td><td>English, Vietnamese</td><td>12 languages</td></tr>
<tr><td>Apple notarization</td><td class="y">Yes, from 1.0.0</td><td class="y">Yes</td></tr>
<tr><td>Support</td><td>Email and GitHub</td><td class="y">Dedicated support team</td></tr>
</table></div>
<p><b>Pick CleanMyMac</b> if you want an all-in-one suite with malware protection and are happy to pay. <b>Pick Tidymint</b> if you want a clean Mac, free disk space and to see exactly what gets removed.</p>
""",
  faq=[
    ("Is Tidymint free?", "Yes. Cleaning is completely free, with no account and no subscription. Mintangle, Mintclip, Mintbar and Mintdrop each have a free part with no time limit. The paid part is Tidymint Plus."),
    ("Is there a free version of CleanMyMac?", "No. There is a 7-day free trial with full features, available from the MacPaw Store, the App Store and Setapp. After that you need a subscription or a one-time purchase."),
    ("Is CleanMyMac worth it?", "It is a polished suite with a malware scanner and support. If you only need cleanup and uninstalling, free tools do those jobs."),
    ("Is Tidymint safe?", "Cleaning only moves items to the Trash, with Undo for the last clean. It never touches Photos, Mail, keychains, cloud storage roots or Apple system caches, and the code that does the cleaning is public."),
    ("How do I open Tidymint the first time?", "Double-click it, then click Open when macOS asks. Tidymint is signed with Developer ID and notarized by Apple."),
    ("Does Tidymint work on Intel Macs?", "Yes. It runs on macOS 14 or later on both Apple silicon and Intel."),
  ],
  sources=[
    ("MacPaw: CleanMyMac editions and trial", "https://macpaw.com/support/cleanmymac/knowledgebase/editions"),
    ("MacPaw: languages CleanMyMac supports", "https://macpaw.com/support/cleanmymac/knowledgebase/languages"),
    ("MacPaw: CleanMyMac privacy policy", "https://macpaw.com/legal/cleanmymac-privacy-policy"),
    ("PricingSaaS: CleanMyMac pricing (seen Aug 2026)", "https://pricingsaas.com/companies/cleanmymac"),
    ("Jamf Threat Labs: malware in pirated macOS apps", "https://www.jamf.com/blog/jtl-malware-pirated-applications/"),
    ("Apple: Safely open apps on your Mac", "https://support.apple.com/102445"),
  ],
  related=[("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/")],
  alt="cleanmymac-mien-phi",
),

dict(
  lang="vi", slug="du-lieu-he-thong-mac", topic="disk", date="2026-10-29", read="7 phút đọc",
  title="Dữ liệu hệ thống trên Mac là gì, dọn sao an toàn | Tidymint",
  desc="Dữ liệu hệ thống chiếm vài chục GB mà không rõ là gì? Giải thích trong đó có gì, phần nào xoá được, phần nào không, và 7 cách dọn an toàn trên macOS.",
  crumb="Dữ liệu hệ thống trên Mac",
  h1="Dữ liệu hệ thống trên Mac là gì, dọn sao cho an toàn",
  tldr="Dữ liệu hệ thống (System Data, macOS cũ gọi là \"Khác\") là nhóm gom mọi file không thuộc nhóm nào rõ ràng: <b>bộ nhớ đệm</b>, nhật ký, file tạm, <b>bản sao lưu iPhone cũ</b>, dữ liệu lập trình. Dọn an toàn bằng cách: <b>khởi động lại</b>, <b>đổ Thùng rác</b>, <b>xoá bộ nhớ đệm của bạn</b>, <b>xoá bản sao lưu iPhone cũ</b>, dọn <b>dữ liệu Xcode, Docker</b> nếu có. Tuyệt đối không xoá gì trong <code>/System</code> hay <code>/private/var</code>.",
  toc=[("la-gi","Dữ liệu hệ thống là gì?"),("xem","Xem nó đang chiếm bao nhiêu"),("cach-don","7 cách dọn an toàn"),
       ("khong-xoa","Những thứ không bao giờ được xoá"),("nhanh-hon","Cách nhanh hơn: để Tidymint tìm giúp"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="la-gi">Dữ liệu hệ thống là gì?</h2>
<p>Theo Apple, đây là nhóm chung, đo dung lượng của mọi file của Apple và của app khác <b>không xếp được vào nhóm cụ thể nào</b>. Trên máy thật, trong đó thường có:</p>
<ul>
<li><b>Bộ nhớ đệm</b> của app và trình duyệt, nhật ký, file tạm (<a href="{HOME}xoa-bo-nho-dem-macbook/">cách xoá bộ nhớ đệm an toàn</a>; riêng bộ nhớ đệm Adobe có máy lên tới hàng trăm GB, xem <a href="{HOME}adobe-chiem-dung-luong-mac/">cách xoá cache Adobe</a>)</li>
<li><b>Bản sao lưu iPhone, iPad</b> cũ</li>
<li><b>Dữ liệu lập trình</b>: dữ liệu build của Xcode, máy ảo giả lập, ổ đĩa Docker</li>
<li>File macOS cần để chạy, như bộ nhớ ảo (để yên những file này)</li>
</ul>
<p>Máy dùng một hai năm, Dữ liệu hệ thống lên 50 GB hay hơn là chuyện thường. macOS không có nút nào để dọn nhóm này.</p>

<h2 id="xem">Xem nó đang chiếm bao nhiêu</h2>
<p>Vào <b>menu Apple › Cài đặt hệ thống › Cài đặt chung › Dung lượng</b> (macOS 13 Ventura trở lên). Chờ thanh màu tính xong, rê chuột vào phần màu xám để xem con số. Ghi lại số này để biết mỗi bước dưới đây giải phóng được bao nhiêu.</p>

<h2 id="cach-don">7 cách dọn an toàn</h2>
<h3>1. Khởi động lại máy</h3>
<p>Khởi động lại sẽ xoá file tạm và bộ nhớ hoán đổi (swap). Không tốn gì, không rủi ro, có khi tự trả lại vài GB.</p>
<h3>2. Đổ Thùng rác và dọn thư mục Tải về</h3>
<p>File trong Thùng rác vẫn chiếm chỗ cho tới khi bạn đổ. Trong thư mục Tải về, các file cài đặt cũ (<code>.dmg</code>, <code>.pkg</code>, <code>.zip</code>) hay nằm lại rất lâu.</p>
<h3>3. Hiểu đúng về bản chụp Time Machine</h3>
<p>Nếu bật sao lưu tự động, Time Machine lưu bản chụp ngay trên ổ máy, mỗi bản giữ <b>tối đa 24 giờ</b>, và macOS <b>tự xoá khi cần chỗ</b>. Apple tính phần này là dung lượng còn trống, nên thường bạn không cần làm gì. Muốn xoá ngay, cách Apple hướng dẫn là: tắt <b>Sao lưu tự động</b>, chờ vài phút, rồi bật lại. Bản sao lưu trên ổ Time Machine bên ngoài không bị ảnh hưởng.</p>
<h3>4. Xoá bộ nhớ đệm của bạn</h3>
<p>Thoát các app, trong Finder nhấn <b>Shift+Cmd+G</b> rồi gõ <code>~/Library/Caches</code>. Chuyển thư mục của các app bạn nhận ra vào Thùng rác. App sẽ tự tạo lại thứ nó cần, lần mở đầu có thể chậm hơn một chút.</p>
<div class="warn"><p>Dùng đúng <code>~/Library/Caches</code> (có dấu ngã, là thư mục của bạn), không phải <code>/Library/Caches</code> hay <code>/System/Library/Caches</code>.</p></div>
<h3>5. Xoá bản sao lưu iPhone, iPad cũ</h3>
<p>Nếu từng sao lưu iPhone vào máy, các bản cũ có thể chiếm vài chục GB. Apple cho phép xoá bản sao lưu cũ không cần nữa. Vào <b>Cài đặt chung › Dung lượng</b>, mở mục <b>Tệp iOS</b> (iOS Files) để xem và xoá.</p>
<h3>6. Dọn dữ liệu lập trình (nếu bạn là dev)</h3>
<ul>
<li><b>Dữ liệu build Xcode</b>: chuyển <code>~/Library/Developer/Xcode/DerivedData</code> vào Thùng rác. Xcode tự tạo lại.</li>
<li><b>Máy giả lập cũ</b>: chạy <code>xcrun simctl delete unavailable</code>.</li>
<li><b>Docker</b>: chạy <code>docker system prune</code> để xoá image và container không dùng.</li>
<li><b>node_modules</b> trong các dự án cũ đã thôi làm.</li>
</ul>
<h3>7. Dọn mô hình AI tải về</h3>
<ul>
<li><b>Ollama</b>: chạy <code>ollama list</code>, rồi <code>ollama rm tên-mô-hình</code> với mô hình không dùng.</li>
<li><b>Hugging Face</b>: mô hình tải về nằm ở <code>~/.cache/huggingface</code>.</li>
</ul>
<p>Một mô hình chạy trên máy có thể nặng vài GB, nên trên máy làm AI đây thường là phần giải phóng được nhiều nhất.</p>

<h2 id="khong-xoa">Những thứ không bao giờ được xoá</h2>
<ul>
<li>Mọi thứ trong <code>/System</code>, <code>/private/var/vm</code> (bộ nhớ ảo) hay <code>/private/var/db</code></li>
<li>Cả thư mục <code>~/Library</code>, thư viện Ảnh hay Mail</li>
<li>File bạn không nhận ra. Không chắc thì để yên.</li>
</ul>
<p>Cẩn thận với các app dọn "một cú click" mà xoá thẳng. Lỡ xoá nhầm thì không có đường lùi.</p>

<h2 id="nhanh-hon">Cách nhanh hơn: để Tidymint tìm giúp</h2>
<p>Bước 2, 4, 6, 7 đều phải lục thư mục ẩn. <a href="{HOME}">Tidymint</a> là app dọn Mac, dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt, tìm giúp bạn:</p>
<figure class="fig-app"><img src="../sysdata.jpg" alt="Trang System Data gồm những gì của Tidymint: phần sót của Xcode, bộ nhớ đệm và nhật ký, bản sao tạm của trình duyệt 7,7 GB, bản chụp Time Machine, mỗi mục có ghi chú" width="1600" height="1079" loading="lazy"><figcaption>System Data gồm những gì: mỗi phần ghi rõ dung lượng, dọn ở đâu hay để macOS lo.</figcaption></figure>
<ul>
<li><b>Xem Dữ liệu hệ thống gồm những gì.</b> Trong Bản đồ ổ đĩa, bấm <b>Ổ đầy vì "System Data"? Xem nó gồm những gì</b>. Tidymint liệt kê phần ẩn đo được: bản sao lưu iPhone, iPad, file cập nhật iOS, file build và bộ nhớ đệm máy ảo của Xcode, ảnh và file trong Tin nhắn, Docker, bản chụp Time Machine. Mỗi phần có ghi chú dễ hiểu. Bản sao lưu, file cập nhật và file Xcode chuyển được vào Thùng rác ngay tại đó (bản sao lưu không bao giờ chọn sẵn); phần còn lại ghi rõ xử lý ở đâu.</li>
<li><b>Bản sao tạm của trình duyệt.</b> Chrome và các trình duyệt cùng lõi như Edge, Brave đặt một bản sao của chính nó vào thư mục tạm mỗi khi mở. Bản sao có thể bị sót lại, ví dụ khi trình duyệt không thoát bình thường. macOS dọn thư mục này khi khởi động lại máy, nên Tidymint chỉ báo dung lượng và để macOS lo. Trên máy thử của chúng tôi, phần này chiếm 7,6 GB.</li>
<li><b>Dọn ngay</b> gom bộ nhớ đệm, nhật ký, bộ nhớ npm, file tải về cũ, nháp trong thư mục dự án, chia nhóm trước khi bạn bấm Dọn.</li>
<li><b>Dọn theo ứng dụng</b> cho thấy Chrome, Cốc Cốc, Zalo, CapCut đang giữ bao nhiêu.</li>
<li><b>Bản đồ ổ đĩa</b> vẽ bong bóng cho cả ổ, kèm ghi chú dễ hiểu cho các thư mục như <code>.ollama</code>.</li>
</ul>
<p>Bản chụp Time Machine thì Tidymint để macOS tự lo. Mọi thứ bạn chọn <b>luôn vào Thùng rác trước</b>, có thể hoàn tác.</p>
{CTA}
""",
  faq=[
    ("Xoá Dữ liệu hệ thống trên Mac có an toàn không?", "Một phần thì có: bộ nhớ đệm của bạn, file tải về cũ, bản sao lưu iPhone cũ, dữ liệu build lập trình đều xoá được. File macOS cần để chạy như bộ nhớ ảo thì không. Không bao giờ xoá gì trong /System hay /private/var."),
    ("Vì sao Dữ liệu hệ thống to vậy?", "Thường do bộ nhớ đệm của app và trình duyệt, bản sao lưu iPhone cũ, dữ liệu Xcode, Docker và mô hình AI tải về. Trên máy lập trình hay làm AI, con số có thể vượt 100 GB."),
    ("Dữ liệu hệ thống có tự giảm không?", "Một phần. macOS tự xoá bản chụp Time Machine và một số bộ nhớ đệm khi thiếu chỗ, khởi động lại thì xoá file tạm. Dữ liệu lập trình, mô hình AI và bản sao lưu iPhone cũ thì máy không tự xoá."),
    ("Có nên xoá bản chụp Time Machine không?", "Thường là không cần. Mỗi bản chỉ giữ tối đa 24 giờ, macOS tự xoá khi cần chỗ và Apple tính phần này là dung lượng còn trống."),
    ("Tidymint có xoá Dữ liệu hệ thống không?", "Không xoá gộp một lần, vì không có cách nào làm vậy an toàn. Tidymint cho xem Dữ liệu hệ thống gồm những gì, và cho chuyển bản sao lưu iPhone, file cập nhật iOS, file Xcode vào Thùng rác; bộ nhớ đệm, nhật ký, file tải về cũ thì dọn ở Dọn ngay. Tidymint không bao giờ đụng tới thư mục hệ thống của Apple."),
  ],
  sources=[
    ("Apple: Giải phóng dung lượng lưu trữ trên Mac", "https://support.apple.com/ht206996"),
    ("Apple: Về bản chụp cục bộ của Time Machine", "https://support.apple.com/en-us/102154"),
  ],
  related=[("Vì sao MacBook tự đầy ổ", "{HOME}mac-tu-day-o/"), ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/"), ("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/")],
  alt="clear-system-data-mac",
),
dict(
  lang="vi", slug="giai-phong-dung-luong-macbook", topic="disk", date="2026-10-29", read="7 phút đọc",
  title="10 cách giải phóng dung lượng MacBook an toàn | Tidymint",
  desc="MacBook báo sắp đầy ổ? 10 cách giải phóng dung lượng an toàn: xoá bộ nhớ đệm, tìm file lớn và file trùng, gỡ app không dùng kèm phần sót lại, dọn Zalo.",
  crumb="Giải phóng dung lượng MacBook",
  h1="10 cách giải phóng dung lượng MacBook an toàn",
  tldr="Bắt đầu từ <b>Cài đặt hệ thống › Cài đặt chung › Dung lượng</b> để xem thứ gì đang chiếm chỗ. Rồi làm lần lượt: đổ Thùng rác, dọn thư mục Tải về, bật <b>Tối ưu hoá dung lượng</b>, <b>xoá bộ nhớ đệm</b> trình duyệt và app, tìm <b>file lớn và file trùng</b>, <b>gỡ app</b> kèm phần sót lại, dọn <b>dữ liệu Zalo</b>, xoá bản sao lưu iPhone cũ. Tidymint (dọn dẹp miễn phí) làm được phần lớn danh sách này trong một lần quét.",
  toc=[("xem","Trước hết, xem thứ gì đang chiếm chỗ"),("cach","10 cách an toàn"),("bo-nho-dem","Cách xoá bộ nhớ đệm trên Mac"),("nhanh-hon","Làm trong một lần quét với Tidymint"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="xem">Trước hết, xem thứ gì đang chiếm chỗ</h2>
<p>Vào <b>menu Apple › Cài đặt hệ thống › Cài đặt chung › Dung lượng</b>. Thanh màu cho thấy nhóm nào lớn nhất, danh sách bên dưới mở được Ứng dụng, Tài liệu, Tin nhắn và các nhóm khác. Nếu <b>Dữ liệu hệ thống</b> lớn nhất, đọc bài <a href="{HOME}du-lieu-he-thong-mac/">Dữ liệu hệ thống trên Mac là gì</a>.</p>

<h2 id="cach">10 cách an toàn</h2>
<ol class="steps">
<li><b>Đổ Thùng rác.</b> File đã xoá vẫn chiếm chỗ cho tới khi bạn đổ (<a href="{HOME}do-thung-rac-mac/">các cách đổ Thùng rác trên Mac</a>). Trong mục Dung lượng có thể bật tự động đổ Thùng rác sau 30 ngày.</li>
<li><b>Dọn thư mục Tải về.</b> Sắp xếp theo kích thước, bỏ các file cài đặt cũ (<code>.dmg</code>, <code>.pkg</code>) và file nén đã giải nén xong.</li>
<li><b>Bật Tối ưu hoá dung lượng</b> (Optimize Storage). Nếu bạn có gói iCloud, macOS chỉ giữ file mới trên máy, file cũ tải về khi bạn mở. Từng đề xuất làm gì: <a href="{HOME}toi-uu-dung-luong-mac/">tối ưu hóa dung lượng trên Mac</a>.</li>
<li><b>Xoá bộ nhớ đệm trình duyệt và app.</b> Xem cách làm ở dưới, hoặc bài đầy đủ về <a href="{HOME}xoa-bo-nho-dem-macbook/">cách xoá bộ nhớ đệm trên MacBook an toàn</a>.</li>
<li><b>Tìm file lớn.</b> Trong mục Dung lượng, mở <b>Tài liệu</b> rồi sắp xếp theo kích thước. Video và file xuất dự án cũ thường đứng đầu. Từng bước có trong bài <a href="{HOME}tim-file-lon-tren-mac/">cách tìm file lớn trên Mac</a>.</li>
<li><b>Xoá file trùng.</b> Ảnh và file tải về hay có hai ba bản dưới tên khác nhau.</li>
<li><b>Gỡ app không dùng</b>, kèm bộ nhớ đệm và cài đặt của nó. Kéo app vào Thùng rác sẽ để sót lại những thứ này, xem bài <a href="{HOME}xoa-ung-dung-macbook/">xoá ứng dụng trên MacBook sạch hoàn toàn</a>.</li>
<li><b>Dọn dữ liệu Zalo, CapCut.</b> Ảnh, video, file trong Zalo có thể lên vài chục GB. Xem bài <a href="{HOME}zalo-chiem-dung-luong-macbook/">Zalo chiếm bao nhiêu GB</a> và <a href="{HOME}capcut-chiem-dung-luong-mac/">CapCut chiếm dung lượng Mac</a> để dọn mà không mất tin nhắn hay dự án.</li>
<li><b>Xoá bản sao lưu iPhone, iPad cũ</b> trong mục Dung lượng › <b>Tệp iOS</b> (iOS Files).</li>
<li><b>Chuyển thư viện lớn ra ổ ngoài.</b> Apple hỗ trợ chuyển thư viện Ảnh và dự án iMovie sang ổ khác.</li>
</ol>

<h2 id="bo-nho-dem">Cách xoá bộ nhớ đệm trên Mac</h2>
<h3>Safari</h3>
<p>Mở <b>Safari › Cài đặt › Nâng cao</b>, bật dòng hiện tính năng cho nhà phát triển web (Show features for web developers). Sau đó chọn menu <b>Phát triển › Dọn bộ nhớ đệm</b> (Develop › Empty Caches).</p>
<h3>Chrome, Cốc Cốc</h3>
<p>Mở <b>Cài đặt › Quyền riêng tư và bảo mật › Xoá dữ liệu duyệt web</b>, chỉ tick <b>Hình ảnh và tệp được lưu trong bộ nhớ đệm</b> (giữ nguyên mật khẩu và cookie), rồi bấm Xoá dữ liệu.</p>
<h3>Bộ nhớ đệm của app</h3>
<p>Thoát các app, trong Finder nhấn <b>Shift+Cmd+G</b> rồi gõ <code>~/Library/Caches</code>. Chuyển thư mục của app bạn nhận ra vào Thùng rác. App chat, app thiết kế như Slack, Notion, VS Code thường giữ vài GB ở đây.</p>
<div class="warn"><p>Xoá bộ nhớ đệm giải phóng được một thời gian, rồi app tạo lại khi bạn dùng. Đây là việc bảo dưỡng, không phải cách chữa tận gốc. File lớn, file trùng và app không dùng mới cho kết quả lâu dài.</p></div>

<h2 id="nhanh-hon">Làm trong một lần quét với Tidymint</h2>
<p><a href="{HOME}">Tidymint</a> là app dọn Mac, dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt, làm được phần lớn danh sách trên:</p>
<ul>
<li><b>Dọn ngay</b>: bộ nhớ đệm, nhật ký, file tải về cũ, chia nhóm trước khi bạn bấm Dọn.</li>
<li><b>Dọn theo ứng dụng</b>: Chrome, Cốc Cốc, Zalo, CapCut; tin nhắn và đăng nhập app thì tuyệt đối không đọc hay đụng tới.</li>
<li><b>File lớn</b> (không bao giờ chọn sẵn) và <b>File trùng</b> (luôn giữ một bản).</li>
<li><b>Gỡ app</b> tìm cả phần sót lại, kể cả của app đã xoá từ lâu.</li>
<li><b>Bản đồ ổ đĩa</b> cho thấy dung lượng đi đâu.</li>
</ul>
<p>Mọi thứ <b>luôn vào Thùng rác trước</b>, có thể hoàn tác.</p>
{CTA}
""",
  faq=[
    ("Thứ gì chiếm nhiều chỗ nhất trên Mac?", "Thường là video và ảnh, app và dữ liệu của app, bản sao lưu iPhone, và Dữ liệu hệ thống như bộ nhớ đệm. Với người dùng Việt Nam, Zalo hay nằm trong nhóm lớn nhất. Mục Cài đặt chung › Dung lượng cho thấy con số trên máy bạn."),
    ("Xoá bộ nhớ đệm trên Mac có an toàn không?", "Có, với bộ nhớ đệm của bạn trong ~/Library/Caches và bộ nhớ đệm trình duyệt. App tự tạo lại khi cần. Tránh các thư mục bộ nhớ đệm hệ thống trong /System hay /Library."),
    ("Mac nên chừa trống bao nhiêu?", "Apple không đưa con số chính thức. Kinh nghiệm thường gặp là chừa khoảng 10–15% dung lượng ổ để macOS có chỗ cập nhật và chạy bộ nhớ hoán đổi."),
    ("Tối ưu hoá dung lượng có xoá file của tôi không?", "Không. File nằm trên iCloud và tải lại khi bạn mở. Bạn cần đủ dung lượng iCloud để dùng tính năng này."),
    ("Tidymint có miễn phí không?", "Có. Dọn dẹp miễn phí trọn vẹn, không tài khoản, không thuê bao. Mintangle, Mintclip, Mintbar và Mintdrop có phần miễn phí, không hết hạn. Phần trả tiền là Tidymint Plus. Lõi dọn dẹp là mã nguồn mở theo giấy phép MIT."),
  ],
  sources=[
    ("Apple: Giải phóng dung lượng lưu trữ trên Mac", "https://support.apple.com/ht206996"),
    ("Apple: Gỡ cài đặt app trên máy Mac", "https://support.apple.com/en-us/102610"),
  ],
  related=[("Dữ liệu hệ thống trên Mac là gì", "{HOME}du-lieu-he-thong-mac/"), ("Xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/"), ("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/")],
  alt="free-up-space-mac",
),
dict(
  lang="vi", slug="xoa-bo-nho-dem-macbook", topic="disk", date="2026-11-17", read="5 phút đọc",
  title="Cách xoá bộ nhớ đệm trên MacBook an toàn | Tidymint",
  desc="Cách xoá bộ nhớ đệm (cache) trên MacBook: Safari, Chrome, thư mục Caches của app. Cái gì xoá được, cái gì nên để yên, và cách dọn mà không mất dữ liệu.",
  crumb="Xoá bộ nhớ đệm",
  h1="Cách xoá bộ nhớ đệm trên MacBook mà không mất gì",
  tldr="Bộ nhớ đệm (cache) là file tạm app tự tạo lại, nên xoá được, nhưng không phải thư mục nào tên Caches cũng xoá hết được. Bài này chỉ cách xoá bộ nhớ đệm của Safari, Chrome và từng app trong <code>~/Library/Caches</code>, những thứ nên để yên, và cách để Tidymint chọn sẵn phần an toàn.",
  toc=[("la-gi","Bộ nhớ đệm là gì, xoá có sao không"),("trinh-duyet","Xoá bộ nhớ đệm trình duyệt"),("app","Xoá bộ nhớ đệm của app bằng tay"),
       ("de-yen","Những thứ nên để yên"),("tidymint","Cách nhanh hơn: để Tidymint chọn giúp"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="la-gi">Bộ nhớ đệm là gì, xoá có sao không</h2>
<p>Bộ nhớ đệm là file app lưu lại để lần sau mở nhanh hơn: ảnh trang web, bản xem trước, dữ liệu tải về. Theo tài liệu của Apple, thư mục <code>Caches</code> chứa dữ liệu <b>tạo lại được khi cần</b>, và app không được dựa vào việc file đệm còn đó. macOS cũng có thể tự xoá thư mục này khi ổ sắp đầy.</p>
<p>Vì vậy xoá bộ nhớ đệm không làm mất tài liệu của bạn. Đổi lại, lần mở app đầu tiên sau khi xoá có thể chậm hơn một chút, vì app phải tạo lại. Xoá cache giúp lấy lại dung lượng và gỡ lỗi app chạy sai, không phải cách làm máy nhanh hơn lâu dài.</p>

<h2 id="trinh-duyet">Xoá bộ nhớ đệm trình duyệt</h2>
<p><b>Safari:</b></p>
<ol class="steps">
<li>Mở Safari, chọn <b>Safari › Cài đặt</b> (Settings), sang tab <b>Nâng cao</b> (Advanced).</li>
<li>Bật <b>Hiển thị tính năng cho nhà phát triển web</b> (Show features for web developers). Menu <b>Phát triển</b> (Develop) hiện trên menu bar.</li>
<li>Chọn <b>Phát triển › Xoá bộ nhớ đệm</b> (Develop › Empty Caches). Apple ghi lệnh này xoá bộ nhớ đệm mạng và các bộ nhớ đệm khác của Safari.</li>
</ol>
<p><b>Chrome:</b></p>
<ol class="steps">
<li>Mở Chrome, bấm nút ba chấm ở góc trên phải, chọn <b>Xoá dữ liệu duyệt web</b> (Delete browsing data).</li>
<li>Chọn khoảng thời gian, ví dụ <b>Từ trước đến nay</b> (All time).</li>
<li>Chỉ tick <b>Hình ảnh và tệp được lưu trong bộ nhớ đệm</b> (Cached images and files), rồi bấm <b>Xoá dữ liệu</b>.</li>
</ol>
<div class="warn"><p>Nếu tick cả <b>Cookie</b>, bạn sẽ phải đăng nhập lại nhiều trang web. Chỉ muốn lấy lại dung lượng thì bỏ tick cookie.</p></div>

<h2 id="app">Xoá bộ nhớ đệm của app bằng tay</h2>
<ol class="steps">
<li><b>Thoát app</b> muốn dọn (Cmd+Q). Xoá đệm của app đang chạy có thể làm app lỗi.</li>
<li>Trong Finder chọn <b>Đi › Đi tới thư mục</b> (Go › Go to Folder, Shift+Cmd+G), gõ <code>~/Library/Caches</code>.</li>
<li>Tìm thư mục mang tên app hoặc mã app, ví dụ <code>com.spotify.client</code>. Chuột phải › <b>Lấy thông tin</b> (Get Info) để xem dung lượng.</li>
<li>Kéo đúng thư mục đó vào Thùng rác. Mở lại app kiểm tra chạy bình thường rồi mới đổ Thùng rác.</li>
</ol>
<p>Một số app lưu bộ nhớ đệm trong <code>~/Library/Application Support</code> (thư mục con tên <code>Cache</code>, <code>Code Cache</code>, <code>GPUCache</code>), nhất là Chrome, Slack, Notion, VS Code (riêng VS Code xem bài <a href="{HOME}xoa-cache-vscode-mac/">xoá cache VS Code trên Mac</a>). Chỉ xoá đúng các thư mục con đó, không xoá cả thư mục của app.</p>
<p>Adobe để bộ nhớ đệm ở nhiều chỗ (Media Cache, Camera Raw, Experimentation). Bài <a href="{HOME}adobe-chiem-dung-luong-mac/">Adobe chiếm bao nhiêu GB trên Mac</a> chỉ rõ thư mục nào xoá được.</p>

<h2 id="de-yen">Những thứ nên để yên</h2>
<div class="tbl"><table>
<tr><th>Đừng xoá</th><th>Vì sao</th></tr>
<tr><td>Cả thư mục <code>~/Library/Caches</code> hay <code>Library</code></td><td>Apple ghi rõ không nên xoá các thư mục con chuẩn của Library, hệ thống cần chúng tồn tại</td></tr>
<tr><td>Thư mục <code>com.apple.…</code></td><td>Bộ nhớ đệm của chính macOS; hệ thống tự quản lý</td></tr>
<tr><td><code>/Library/Caches</code>, <code>/System</code></td><td>Dùng chung cho cả máy, xoá nhầm dễ gây lỗi</td></tr>
<tr><td>Model AI trong Caches (<code>huggingface</code>, <code>llama.cpp</code>)</td><td>Mang tên cache nhưng là file vài GB, xoá là phải tải lại từ đầu</td></tr>
<tr><td><code>Application Support</code> (trừ các thư mục con Cache kể trên)</td><td>Đây là dữ liệu của app: tin nhắn, cài đặt, thư viện</td></tr>
</table></div>

<h2 id="tidymint">Cách nhanh hơn: để Tidymint chọn giúp</h2>
<figure class="fig-app"><img src="../cleanup.jpg" alt="Trang Dọn rác chi tiết của Tidymint: bộ nhớ đệm người dùng và bộ nhớ đệm trong app, app Slack đang mở nên không được chọn" width="1600" height="1079" loading="lazy"><figcaption>Dọn rác chi tiết: bộ nhớ đệm chia theo app, app đang mở không được chọn sẵn.</figcaption></figure>
<ul>
<li><b>Tidymint</b> (dọn dẹp miễn phí, lõi mã nguồn mở): mở <b>Dọn ngay</b>, bộ nhớ đệm người dùng và bộ nhớ đệm trong app (Chrome, Slack, Notion, VS Code) hiện theo từng app kèm dung lượng. App đang mở không được chọn sẵn. Bộ nhớ đệm của Apple (<code>com.apple.…</code>) không bao giờ được liệt kê, model AI không nằm trong danh sách dọn bộ nhớ đệm. Mọi thứ chỉ vào Thùng rác trước, dọn nhầm thì bấm Hoàn tác.</li>
<li>Muốn dọn riêng một app (Zalo, Telegram, Chrome) mà không đụng tin nhắn: dùng <b>Dọn theo ứng dụng</b>.</li>
</ul>
{CTA}
""",
  faq=[("Xoá bộ nhớ đệm có làm máy nhanh hơn không?", "Thường là không lâu dài. Bộ nhớ đệm giúp app mở nhanh hơn, nên ngay sau khi xoá app có thể chậm hơn một chút cho tới khi tạo lại. Xoá cache có ích khi cần lấy lại dung lượng hoặc khi một app chạy sai."),
       ("Xoá bộ nhớ đệm có mất mật khẩu, đăng nhập không?", "Không, nếu chỉ xoá bộ nhớ đệm. Đăng nhập trang web nằm trong cookie: trong Chrome, đừng tick Cookie khi xoá."),
       ("Bao lâu nên xoá một lần?", "Không cần theo lịch. Bộ nhớ đệm tự tạo lại và macOS cũng tự dọn khi ổ sắp đầy. Xoá khi ổ đầy hoặc khi một app chạy lỗi."),
       ("Xoá rồi lấy lại được không?", "Nếu bạn kéo vào Thùng rác thì lấy lại được cho tới khi đổ Thùng rác. Tidymint cũng chỉ chuyển vào Thùng rác và có Hoàn tác.")],
  sources=[("Apple Developer: thư mục Library trên macOS (Caches)", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/MacOSXDirectories/MacOSXDirectories.html"),
           ("Apple Developer: The Library Directory", "https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPFileSystem/Articles/LibraryDirectory.html"),
           ("Apple Developer: File System Basics", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html"),
           ("Apple Developer: bật tính năng cho nhà phát triển web trong Safari", "https://developer.apple.com/documentation/safari-developer-tools/enabling-developer-features"),
           ("Apple: menu Develop của Safari (Empty Caches)", "https://support.apple.com/guide/safari-developer/dev39df999c1/mac"),
           ("Google: Xoá bộ nhớ đệm và cookie", "https://support.google.com/accounts/answer/32050")],
  related=[("Cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/"), ("Dữ liệu hệ thống trên Mac là gì", "{HOME}du-lieu-he-thong-mac/"), ("Zalo chiếm dung lượng MacBook", "{HOME}zalo-chiem-dung-luong-macbook/")],
  alt="clear-cache-mac",
),
dict(
  lang="en", slug="clear-cache-mac", topic="disk", date="2026-11-17", read="5 min read",
  title="How to Clear Cache on Mac Without Losing Data | Tidymint",
  desc="How to clear cache on Mac: Safari, Chrome and app caches in ~/Library/Caches. What is safe to delete, what to leave alone, and how to undo a wrong clean.",
  crumb="Clear cache on Mac",
  h1="How to clear cache on Mac without losing anything",
  tldr="Cache files are temporary data apps rebuild, so you can delete them, but not every folder named Caches is fair game. This guide shows how to clear the cache in Safari, Chrome and individual apps in <code>~/Library/Caches</code>, what to leave alone, and how Tidymint pre-selects only the safe part.",
  toc=[("what","What cache is, and is it safe to clear"),("browser","Clear your browser cache"),("apps","Clear an app's cache by hand"),
       ("leave","What to leave alone"),("tidymint","Faster: let Tidymint pick"),("faq","FAQ")],
  body="""
<h2 id="what">What cache is, and is it safe to clear</h2>
<p>Cache is what apps keep so they open faster next time: web page images, previews, downloaded data. Apple's documentation says the <code>Caches</code> folder holds data that <b>can be regenerated as needed</b>, and that apps should never rely on cache files existing. macOS may also clear it on its own when the disk runs low.</p>
<p>So clearing cache doesn't delete your documents. The trade-off: the first launch after clearing may be a little slower while the app rebuilds it. Clearing cache gets space back and can fix an app that misbehaves; it is not a lasting speed-up.</p>

<h2 id="browser">Clear your browser cache</h2>
<p><b>Safari:</b></p>
<ol class="steps">
<li>Open Safari, choose <b>Safari › Settings</b> and go to <b>Advanced</b>.</li>
<li>Turn on <b>Show features for web developers</b>. A <b>Develop</b> menu appears in the menu bar.</li>
<li>Choose <b>Develop › Empty Caches</b>. Apple says it empties the network cache and other Safari caches.</li>
</ol>
<p><b>Chrome:</b></p>
<ol class="steps">
<li>Open Chrome, click the three dots at the top right and choose <b>Delete browsing data</b>.</li>
<li>Pick a time range, for example <b>All time</b>.</li>
<li>Tick only <b>Cached images and files</b>, then click <b>Delete data</b>.</li>
</ol>
<div class="warn"><p>Tick <b>Cookies</b> too and you'll be signed out of many sites. If you only want space back, leave cookies unticked.</p></div>

<h2 id="apps">Clear an app's cache by hand</h2>
<ol class="steps">
<li><b>Quit the app</b> (Cmd+Q). Clearing the cache of a running app can make it misbehave.</li>
<li>In Finder choose <b>Go › Go to Folder</b> (Shift+Cmd+G) and type <code>~/Library/Caches</code>.</li>
<li>Find the folder named after the app or its ID, for example <code>com.spotify.client</code>. Right-click › <b>Get Info</b> to see its size.</li>
<li>Drag that one folder to the Trash. Open the app to check it works, then empty the Trash.</li>
</ol>
<p>Some apps keep cache in <code>~/Library/Application Support</code> instead, in subfolders named <code>Cache</code>, <code>Code Cache</code> or <code>GPUCache</code> (Chrome, Slack, Notion, VS Code; for VS Code see <a href="{HOME}clear-vscode-cache-mac/">how to clear VS Code cache on Mac</a>). Remove only those subfolders, never the app's whole folder.</p>
<p>Adobe spreads its caches over several folders (Media Cache, Camera Raw, Experimentation). The guide <a href="{HOME}adobe-storage-mac/">how much space Adobe takes on a Mac</a> shows which ones can go.</p>

<h2 id="leave">What to leave alone</h2>
<div class="tbl"><table>
<tr><th>Don't delete</th><th>Why</th></tr>
<tr><td>The whole <code>~/Library/Caches</code> or <code>Library</code> folder</td><td>Apple says it is never a good idea to delete the standard subfolders of Library; the system expects them</td></tr>
<tr><td><code>com.apple.…</code> folders</td><td>macOS's own caches; the system manages them</td></tr>
<tr><td><code>/Library/Caches</code>, <code>/System</code></td><td>Shared by the whole Mac; a wrong delete can break things</td></tr>
<tr><td>AI models in Caches (<code>huggingface</code>, <code>llama.cpp</code>)</td><td>Called cache but several GB each; delete them and you download again from scratch</td></tr>
<tr><td><code>Application Support</code> (except the Cache subfolders above)</td><td>This is app data: messages, settings, libraries</td></tr>
</table></div>

<h2 id="tidymint">Faster: let Tidymint pick</h2>
<figure class="fig-app"><img src="../cleanup.jpg" alt="Tidymint's Cleanup Details page: user caches and app caches listed by app, with Slack unticked because it is open" width="1600" height="1079" loading="lazy"><figcaption>Cleanup Details: caches listed app by app; apps that are open are not pre-selected.</figcaption></figure>
<ul>
<li><b>Tidymint</b> (free to clean, open-source core): open <b>Clean Now</b> and user caches and app caches (Chrome, Slack, Notion, VS Code) are listed app by app with their size. Apps that are open are not pre-selected. Apple's own caches (<code>com.apple.…</code>) are never listed, and AI models are kept out of the cache list. Everything goes to the Trash first, and Undo puts a wrong clean back.</li>
<li>To clean one app (Telegram, Chrome) without touching its chats, use <b>Clean by App</b>.</li>
</ul>
{CTA}
""",
  faq=[("Does clearing cache make a Mac faster?", "Usually not for long. Cache helps apps open faster, so right after clearing an app can be a little slower until it rebuilds. Clearing helps when you need space back or an app misbehaves."),
       ("Will I lose passwords or logins?", "Not if you clear only the cache. Website logins live in cookies: in Chrome, leave Cookies unticked."),
       ("How often should I clear cache?", "There is no need for a schedule. Caches rebuild, and macOS clears them when the disk runs low. Clear them when your disk is full or an app acts up."),
       ("Can I get cleared files back?", "If you dragged them to the Trash, yes, until you empty it. Tidymint also moves everything to the Trash and has Undo.")],
  sources=[("Apple Developer: macOS Library directory details (Caches)", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/MacOSXDirectories/MacOSXDirectories.html"),
           ("Apple Developer: The Library Directory", "https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPFileSystem/Articles/LibraryDirectory.html"),
           ("Apple Developer: File System Basics", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html"),
           ("Apple Developer: Enabling features for web developers in Safari", "https://developer.apple.com/documentation/safari-developer-tools/enabling-developer-features"),
           ("Apple: Safari Develop menu (Empty Caches)", "https://support.apple.com/guide/safari-developer/dev39df999c1/mac"),
           ("Google: Clear cache and cookies", "https://support.google.com/accounts/answer/32050")],
  related=[("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("Why your Mac keeps filling up", "{HOME}mac-storage-keeps-filling-up/")],
  alt="xoa-bo-nho-dem-macbook",
),
dict(
  lang="en", slug="uninstall-apps-mac", topic="disk", date="2026-10-29", read="6 min read",
  title="How to Uninstall Apps on Mac Completely | Tidymint",
  desc="Dragging an app to the Trash leaves settings and caches behind. How to uninstall apps on Mac the right way, including macOS 26 Tahoe, and clean up leftovers.",
  crumb="Uninstall apps on Mac",
  h1="How to uninstall apps on Mac completely",
  tldr="Apple's way: quit the app, find it in <b>Finder › Applications</b>, run its own uninstaller if it has one, otherwise drag it to the <b>Trash</b> and empty the Trash. That usually <b>leaves settings, caches and data</b> behind in your Library folder. To remove an app completely, clean those folders too, or let Tidymint (free to clean) find them for you.",
  toc=[("finder","Way 1: Delete it in Finder (Apple's way)"),("uninstaller","Way 2: Use the app's own uninstaller"),
       ("tahoe","A note on macOS 26 Tahoe"),("leftovers","Clean up the leftovers"),("app","Way 3: Uninstall with Tidymint (free)"),
       ("stuck","When an app won't delete"),("faq","FAQ")],
  body="""
<h2 id="finder">Way 1: Delete it in Finder (Apple's way)</h2>
<ol class="steps">
<li><b>Quit the app</b> (Cmd+Q). If it has a menu bar icon, quit it there too.</li>
<li>Open <b>Finder</b> and click <b>Applications</b> in the sidebar.</li>
<li>Drag the app to the <b>Trash</b>, or select it and choose <b>File › Move to Trash</b>. Enter your Mac password if asked.</li>
<li><b>Empty the Trash</b> (Finder › Empty Trash) to actually get the space back.</li>
</ol>
<p>Apple notes that deleting an app <b>doesn't remove documents you created</b> with it, and <b>doesn't cancel subscriptions</b> you bought through it. Cancel those in the App Store or on the developer's website.</p>

<h2 id="uninstaller">Way 2: Use the app's own uninstaller</h2>
<p>Some big apps ship with their own uninstaller: Adobe apps, Microsoft Office, antivirus tools, printer drivers. Look for an app named <b>Uninstall</b> or <b>Uninstaller</b> in the app's folder, or a remove or reset option in the app's settings.</p>
<p>Apple calls this the best way when it exists, because the uninstaller also removes login items, extensions and data stored elsewhere. Step by step for two common apps: <a href="{HOME}uninstall-chrome-mac/">Google Chrome</a> and <a href="{HOME}uninstall-zoom-mac/">Zoom</a>.</p>

<h2 id="tahoe">A note on macOS 26 Tahoe</h2>
<p>On older macOS versions you could open Launchpad, hold an icon until it jiggles and click the X. In <b>macOS 26 Tahoe</b>, Launchpad is folded into Spotlight and that delete button is gone. On macOS 26, use Finder (way 1) or the app's uninstaller (way 2). To check your version, open <b>Apple menu › About This Mac</b>.</p>

<h2 id="leftovers">Clean up the leftovers</h2>
<p>Dragging an app to the Trash removes only the app itself. The files it created while you used it stay in your <b>Library</b> folder, and some apps leave several gigabytes behind.</p>
<p>To open it: in Finder choose <b>Go › Go to Folder</b> (Shift+Cmd+G) and type <code>~/Library</code>. Leftovers usually live in:</p>
<div class="tbl"><table>
<tr><th>Folder</th><th>What's inside</th></tr>
<tr><td><code>~/Library/Application Support</code></td><td>App data (often the largest)</td></tr>
<tr><td><code>~/Library/Caches</code></td><td>Caches</td></tr>
<tr><td><code>~/Library/Preferences</code></td><td>Settings files (.plist)</td></tr>
<tr><td><code>~/Library/Containers</code></td><td>Data for App Store apps</td></tr>
<tr><td><code>~/Library/Saved Application State</code></td><td>Saved window state</td></tr>
<tr><td><code>~/Library/LaunchAgents</code></td><td>Items that start with your Mac</td></tr>
</table></div>
<div class="warn"><p>Only move folders that carry <b>the app's name or the developer's name</b> (for example <code>com.spotify.client</code>). If you're not sure, leave it. Never delete the whole Library folder.</p></div>

<h2 id="app">Way 3: Uninstall with Tidymint (free)</h2>
<p>Checking every folder by hand takes time and it's easy to pick the wrong one. Tidymint finds the leftovers for you:</p>
<figure class="fig-app"><img src="../apps.jpg" alt="Tidymint's Uninstaller showing Slack together with its leftover files in Library" width="1600" height="1079" loading="lazy"><figcaption>Tidymint's Uninstaller: the app and every related file are listed first, and you review them before anything moves to the Trash.</figcaption></figure>
<ul>
<li><b>Tidymint</b> (free to clean, open-source core): the <b>Uninstaller</b> lists an app with its caches, settings, logs and saved state. Only files that match the app's bundle id are pre-selected; name-only matches and anything holding a database are left to you, so mailboxes and notes don't get removed by mistake. A separate tab finds <b>leftovers from apps you deleted long ago</b> and old installers. Apps from the App Store or installed for every user can be removed too: macOS asks for an administrator password in its own window, and Tidymint never sees it. Everything always goes to the Trash first, and Undo puts the app and its files back where they were. Prefer dragging apps to the Trash yourself? From 0.5.2 you can turn on <b>Hint when an app goes to the Trash</b> in Settings (off by default): Tidymint then lists what that app left in Library. Nothing is ticked or removed for you.</li>
<li><b>AppCleaner</b> (free) and <b>Pearcleaner</b> (free, source available): drop an app on the window and they list its related files for you to remove.</li>
</ul>
{CTA}

<h2 id="stuck">When an app won't delete</h2>
<ul>
<li><b>"The item is in use"</b>: quit the app completely, including its menu bar icon. If that fails, restart your Mac and try again.</li>
<li><b>Apple apps</b> such as Mail, Music, Books, Notes and Maps are part of macOS. You can't delete them, and you shouldn't.</li>
<li><b>The app still runs after you deleted it</b>: a startup item is left in <code>~/Library/LaunchAgents</code> or in <b>System Settings › General › Login Items</b>. Turn it off or remove it. Tidymint's Startup Items list shows every background item and flags odd names or locations. Each list is covered in <a href="{HOME}stop-apps-opening-at-startup-mac/">how to stop apps from opening at startup</a>.</li>
</ul>
""",
  faq=[
    ("Does dragging an app to the Trash delete everything?", "No. It removes only the app itself. Its settings, caches and data stay in your Library folder (~/Library) until you clean them up yourself or use an uninstaller."),
    ("Can I delete apps from Launchpad?", "On macOS 15 and earlier, yes, for apps from the App Store. In macOS 26 Tahoe, Launchpad is part of Spotlight and has no delete button, so use Finder instead."),
    ("Will I lose my documents if I delete an app?", "No. Documents you made with the app stay where they are. Only the app's own data in your Library folder goes away, and only if you clean up the leftovers."),
    ("Does deleting an app cancel my subscription?", "No. Cancel App Store subscriptions in App Store › your account › Subscriptions, and web subscriptions on the developer's website."),
    ("Is uninstalling with Tidymint safe?", "Tidymint moves the app and its leftovers to the Trash, so a mistake can be undone. Apps that are running are flagged and never pre-selected."),
  ],
  sources=[
    ("Apple: Uninstall apps on your Mac", "https://support.apple.com/en-us/102610"),
    ("Switching to Mac: uninstalling apps on macOS 26 Tahoe", "https://www.switchingtomac.com/how-to-uninstall-apps-on-mac/"),
  ],
  related=[("Free CleanMyMac alternative", "{HOME}cleanmymac-alternative/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Tidymint home", "{HOME}")],
  alt="xoa-ung-dung-macbook",
),
dict(
  lang="en", slug="time-machine-local-snapshots-mac", topic="disk", date="2026-10-29", read="6 min read",
  title="Time Machine Snapshots Filling Your Mac? | Tidymint",
  desc="What Time Machine local snapshots are, how long macOS keeps them, why your free space can look wrong, and how to remove them safely if you really need to.",
  crumb="Time Machine local snapshots",
  h1="Time Machine local snapshots: are they eating your storage?",
  tldr="When automatic backups are on, Time Machine saves a <b>local snapshot about every hour</b> on your Mac's own disk. Each one is kept for <b>up to 24 hours</b>, and macOS <b>removes them on its own when space is needed</b>. Apple counts that space as available. Most of the time you don't need to do anything. If an install or a big copy still fails for lack of space, turn <b>Back Up Automatically</b> off for a few minutes, or delete snapshots with <code>tmutil</code>.",
  toc=[("what","What local snapshots are"),("space","Do they really take up space?"),("see","How to see your snapshots"),
       ("remove","How to remove them"),("dont","What not to do"),("tidymint","Where Tidymint fits"),("faq","FAQ")],
  body="""
<h2 id="what">What local snapshots are</h2>
<p>Time Machine normally backs up to an external drive or a network disk. So that you can still restore files when that disk isn't connected, it also keeps <b>local snapshots</b> on your Mac. According to Apple:</p>
<ul>
<li>Time Machine saves one snapshot of your startup disk <b>about every hour</b>.</li>
<li>Each snapshot is kept for <b>up to 24 hours</b>. One extra snapshot of your last successful backup is kept until space is needed.</li>
<li>Another snapshot is saved <b>before a macOS update</b> is installed.</li>
<li>Snapshots are only made on disks formatted as <b>APFS</b>, and only when <b>Back Up Automatically</b> is on.</li>
</ul>
<p>Local snapshots are a convenience, not a backup. They live on the same disk as your files, so they don't help if that disk fails.</p>

<h2 id="space">Do they really take up space?</h2>
<p>They do use space on the disk, but Apple says <b>your Mac counts the space used by snapshots as available storage</b>, and Time Machine deletes them as they age or when other tasks need the room. That is why the free space in System Settings can look larger than what some other tools report.</p>
<p>In practice this rarely causes trouble. When it does, it's usually right after a large clean-up: you deleted gigabytes of files, but they are still held by a recent snapshot, so the space comes back only when that snapshot expires.</p>

<h2 id="see">How to see your snapshots</h2>
<p>Open <b>Terminal</b> (in Applications › Utilities) and run:</p>
<pre>tmutil listlocalsnapshots /</pre>
<p>Each line ends with a date, such as <code>2026-10-29-101500</code>. No output means there are no local snapshots on your startup disk.</p>

<h2 id="remove">How to remove them</h2>
<h3>The Apple way: pause automatic backups</h3>
<ol class="steps">
<li>Open <b>Apple menu › System Settings › General › Time Machine</b>.</li>
<li>Turn off automatic backups and wait a few minutes. macOS removes the local snapshots.</li>
<li>Turn automatic backups back on. Time Machine remembers your backup disks.</li>
</ol>
<h3>The Terminal way: delete one snapshot</h3>
<pre>sudo tmutil deletelocalsnapshots 2026-10-29-101500</pre>
<p>Replace the date with one from your list. Terminal asks for your Mac password and shows nothing while you type it. Backups on your external Time Machine disk are not affected.</p>

<h2 id="dont">What not to do</h2>
<ul>
<li><b>Don't turn Time Machine off for good</b> just to save space. You lose your backups, and snapshots go away on their own anyway.</li>
<li><b>Don't delete files inside</b> <code>/System</code> or <code>/private/var</code>. Use the steps above instead.</li>
<li><b>Don't rely on snapshots as your backup.</b> Keep regular backups on another disk.</li>
</ul>

<h2 id="tidymint">Where Tidymint fits</h2>
<p>We leave Time Machine snapshots to macOS on purpose: they expire on their own, and removing them is a backup decision, not a clean-up one. <a href="{HOME}">Tidymint</a> focuses on what macOS won't clear for you: app and browser caches, logs, old downloads, leftovers from deleted apps, large and duplicate files. Space Lens shows where the rest of your disk went. Everything always goes to the Trash first.</p>
{CTA}
""",
  faq=[
    ("Is it safe to delete Time Machine local snapshots?", "Yes. They are short-term copies on your Mac's own disk. Deleting them does not touch the backups on your Time Machine drive. You only lose the option to restore from that hour while the drive is disconnected."),
    ("How long does macOS keep local snapshots?", "Up to 24 hours each, plus one snapshot of your last successful backup until space is needed. macOS also deletes them early when the disk needs room."),
    ("Why didn't I get space back after deleting files?", "A recent local snapshot may still hold those files. The space returns when the snapshot expires, or right away if you remove local snapshots."),
    ("Do local snapshots show up as System Data?", "Apple says the space used by snapshots is counted as available storage. If System Data is large, the usual causes are caches, old iPhone backups and developer files."),
    ("Does Tidymint delete Time Machine snapshots?", "No. Tidymint leaves them to macOS and focuses on caches, logs, old downloads, app leftovers, large files and duplicates."),
  ],
  sources=[
    ("Apple: About Time Machine local snapshots", "https://support.apple.com/en-us/102154"),
    ("Apple Mac User Guide: About Time Machine local snapshots on Mac", "https://support.apple.com/guide/mac-help/about-time-machine-local-snapshots-mh35933/mac"),
    ("Apple Community: How to delete Time Machine local snapshots", "https://discussions.apple.com/docs/DOC-12803"),
  ],
  related=[("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("Why your Mac storage keeps filling up", "{HOME}mac-storage-keeps-filling-up/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/")],
),

dict(
  lang="en", slug="clean-developer-files-mac", topic="disk", date="2026-10-29", read="8 min read",
  title="Xcode, Docker, node_modules: Free Up Space on Mac | Tidymint",
  desc="Developer files can quietly take 50 GB or more. What Xcode, Docker, npm, Homebrew, pip and local AI models keep on your Mac, and what is safe to remove.",
  crumb="Clean developer files on Mac",
  h1="Xcode, Docker, node_modules: cleaning developer files on Mac",
  tldr="On a developer Mac, the biggest space users are usually <b>Xcode build data and simulators</b>, <b>Docker images and build cache</b>, <b>node_modules</b> in old projects, package caches (<b>npm, Homebrew, pip</b>) and <b>local AI models</b>. Most of it can be rebuilt or downloaded again. Measure first, clear what you can rebuild, and keep anything that is the only copy of your work, such as Xcode archives you shipped.",
  toc=[("measure","Measure before you delete"),("xcode","Xcode"),("docker","Docker"),("node","node_modules and npm"),
       ("brew","Homebrew and pip"),("ai","Local AI models"),("keep","What to keep"),("tidymint","Where Tidymint helps"),("faq","FAQ")],
  body="""
<h2 id="measure">Measure before you delete</h2>
<p>Open Terminal and check the usual suspects. Each line prints a size, or nothing if the folder doesn't exist:</p>
<pre>du -sh ~/Library/Developer/Xcode/DerivedData
du -sh ~/Library/Developer/CoreSimulator
du -sh ~/.npm ~/Library/Caches/Homebrew ~/.ollama
docker system df</pre>
<p>Write the numbers down. It keeps the clean-up focused on what is actually big on your Mac.</p>

<h2 id="xcode">Xcode</h2>
<ul>
<li><b>DerivedData</b> (<code>~/Library/Developer/Xcode/DerivedData</code>): build products and indexes. Everything in it is safe to delete; the next build takes longer because Xcode starts from scratch. You can remove one project's folder instead of all of it.</li>
<li><b>Unavailable simulators</b>: run <code>xcrun simctl delete unavailable</code> to remove simulators for runtimes you no longer have.</li>
<li><b>iOS DeviceSupport</b> (<code>~/Library/Developer/Xcode/iOS DeviceSupport</code>): debug symbols for each iPhone or iOS version you have connected. Old versions can go, but Xcode copies them again only from a device still running that version, and you need them to read crash reports from it.</li>
<li><b>Archives</b> (<code>~/Library/Developer/Xcode/Archives</code>): see <a href="#keep">What to keep</a>.</li>
</ul>

<h2 id="docker">Docker</h2>
<p><code>docker system df</code> shows how much space images, containers, volumes and build cache use. Then:</p>
<ul>
<li><code>docker system prune</code> removes stopped containers, networks not used by any container, dangling images and unused build cache.</li>
<li>Add <code>-a</code> to also remove every image not used by a container. You will download them again next time.</li>
<li><b>Volumes are kept</b> unless you add <code>--volumes</code>. Volumes often hold database data, so check before you add it.</li>
</ul>

<h2 id="node">node_modules and npm</h2>
<ul>
<li><b>node_modules</b> in projects you no longer work on can be deleted. <code>npm install</code> brings them back from <code>package.json</code> and the lock file.</li>
<li>The <b>npm cache</b> lives in <code>~/.npm</code>. npm's own docs say clearing it is usually unnecessary because the cache is self-healing, which is why <code>npm cache clean --force</code> needs the force flag. Clear it only to get the space back.</li>
</ul>
<h3>How to clear the npm cache</h3>
<p>npm doesn't remove cache data by itself: the cache grows as you install packages.</p>
<ol>
<li>See how big it is: <code class="cp">du -sh ~/.npm</code></li>
<li>To tidy it without emptying it, run <code class="cp">npm cache verify</code>. It checks the cache and garbage-collects data it no longer needs.</li>
<li>To empty it, run <code class="cp">npm cache clean --force</code>. The next install downloads packages again.</li>
</ol>

<h2 id="brew">Homebrew and pip</h2>
<ul>
<li><b>Homebrew</b> removes old versions when you upgrade and runs extra cleanup every 30 days. Its download cache is usually <code>~/Library/Caches/Homebrew</code>; <code>brew cleanup</code> clears what it no longer needs.</li>
<li><b>pip</b>: <code>pip cache dir</code> shows where the cache is and <code>pip cache purge</code> removes everything in it.</li>
</ul>

<h2 id="ai">Local AI models</h2>
<ul>
<li><b>Ollama</b> keeps models in <code>~/.ollama/models</code>. Run <code>ollama list</code>, then <code>ollama rm model-name</code> for the ones you don't use. LM Studio and Hugging Face are in our guide to <a href="{HOME}delete-local-ai-models-mac/">deleting local AI models on Mac</a>.</li>
<li><b>Hugging Face</b> downloads go to <code>~/.cache/huggingface</code>.</li>
</ul>
<p>A single model can be several gigabytes, so on an AI workstation this is often the biggest single win.</p>

<h2 id="keep">What to keep</h2>
<ul>
<li><b>Xcode archives of builds you shipped.</b> They are what you need to read crash reports from that version. Delete only archives of builds you never released.</li>
<li><b>Docker volumes</b> with data you care about.</li>
<li><b>Anything you can't rebuild</b>: local databases, generated datasets, model fine-tunes.</li>
</ul>

<h2 id="tidymint">Where Tidymint helps</h2>
<p><a href="{HOME}">Tidymint</a> is a Mac cleaner, free to clean, with an open-source core. For developers it:</p>
<ul>
<li>lists the <b>npm cache</b> and your user caches (including Homebrew and pip) in <b>Clean Now</b>, grouped and explained before you press Clean;</li>
<li>clears <code>_to_delete</code> and <code>_tmp</code> folders inside the <b>project folders</b> you add in Settings;</li>
<li>finds <b>libraries of projects left alone for 6 months</b> (node_modules, Python environments, build folders) in those project folders, plus Git working copies that Git or an AI coding tool left behind. They are never pre-selected, and Tidymint checks them again the moment you press Clean (from 0.5.2);</li>
<li>lists your <b>local AI models</b> (Ollama, Hugging Face, LM Studio) in <b>Clean by App</b>, one row per model. Files shared between models are shown apart and go only when every model using them is selected. Keys and sign-in tokens stay locked (from 0.5.2);</li>
<li>shows plain notes in <b>Space Lens</b> for folders like DerivedData, CoreSimulator, node_modules, iOS DeviceSupport, <code>.ollama</code> and Hugging Face, so you know what a big bubble is before you act;</li>
<li>checks your project folders before removing <a href="{HOME}remove-duplicate-files-mac/">duplicate files</a> a script still uses.</li>
</ul>
<p>It does not run <code>docker</code> or <code>xcrun</code> commands for you. Everything you select always goes to the Trash first.</p>
{CTA}
""",
  faq=[
    ("Is it safe to delete DerivedData?", "Yes. Xcode rebuilds it. Your next build takes longer, and deleting it is also a common fix for odd build errors."),
    ("Does docker system prune delete my volumes?", "No. Volumes are kept unless you add --volumes. By default it removes stopped containers, unused networks, dangling images and unused build cache."),
    ("Can I delete node_modules?", "Yes, in projects you are not working on. Running npm install in the project brings the folder back."),
    ("Should I clear the npm cache?", "Only to reclaim space. npm's documentation says the cache is self-healing, so clearing it rarely fixes anything."),
    ("Does Tidymint delete Xcode or Docker data?", "Only what you choose. Clean Now lists Xcode build data (DerivedData) per project, never pre-selected. System Data lists Xcode build files, simulator caches and old device support files, none pre-selected. Xcode archives are never offered: keep them for crash reports. Tidymint does not run Docker or Xcode commands, and everything goes to the Trash first."),
  ],
  sources=[
    ("Docker docs: docker system prune", "https://docs.docker.com/reference/cli/docker/system/prune/"),
    ("Docker docs: Prune unused objects", "https://docs.docker.com/engine/manage-resources/pruning/"),
    ("npm docs: npm cache", "https://docs.npmjs.com/cli/v11/commands/npm-cache"),
    ("Homebrew FAQ", "https://docs.brew.sh/FAQ"),
    ("pip docs: pip cache", "https://pip.pypa.io/en/stable/cli/pip_cache/"),
    ("Ollama FAQ: where models are stored", "https://docs.ollama.com/faq"),
    ("Apple Developer: Acquiring operating system symbol information", "https://developer.apple.com/documentation/xcode/acquiring-operating-system-symbol-information"),
    ("Apple Developer: Building your app to include debugging information", "https://developer.apple.com/documentation/xcode/building-your-app-to-include-debugging-information"),
    ("Kodeco: Understanding and managing Xcode space", "https://www.kodeco.com/19998365-understanding-and-managing-xcode-space"),
  ],
  related=[("How to clear System Data on Mac", "{HOME}clear-system-data-mac/"), ("Remove duplicate files safely", "{HOME}remove-duplicate-files-mac/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/")],
  alt="don-du-lieu-lap-trinh-mac",
),
dict(
  lang="vi", slug="don-du-lieu-lap-trinh-mac", topic="disk", date="2026-10-29", read="8 phút đọc",
  title="Xcode, Docker, node_modules ngốn ổ Mac: dọn sao | Tidymint",
  desc="Dữ liệu lập trình có thể âm thầm chiếm 50 GB hay hơn. Xcode, Docker, npm, Homebrew, pip và mô hình AI giữ gì trên Mac, phần nào xoá được an toàn.",
  crumb="Dọn dữ liệu lập trình trên Mac",
  h1="Xcode, Docker, node_modules ngốn ổ Mac: dọn sao cho an toàn",
  tldr="Trên máy lập trình, thứ chiếm chỗ nhiều nhất thường là <b>dữ liệu build và máy giả lập của Xcode</b>, <b>image và bộ nhớ build của Docker</b>, <b>node_modules</b> trong dự án cũ, bộ nhớ đệm gói (<b>npm, Homebrew, pip</b>) và <b>mô hình AI chạy trên máy</b>. Phần lớn tạo lại hoặc tải lại được. Đo trước, xoá thứ tạo lại được, giữ thứ là bản duy nhất của công việc, như bản archive Xcode đã phát hành.",
  toc=[("do","Đo trước khi xoá"),("xcode","Xcode"),("docker","Docker"),("node","node_modules và npm"),
       ("brew","Homebrew và pip"),("ai","Mô hình AI chạy trên máy"),("giu","Những thứ nên giữ"),("tidymint","Tidymint giúp được gì"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="do">Đo trước khi xoá</h2>
<p>Mở Terminal và kiểm các chỗ hay phình. Mỗi dòng in ra dung lượng, thư mục không có thì không in gì:</p>
<pre>du -sh ~/Library/Developer/Xcode/DerivedData
du -sh ~/Library/Developer/CoreSimulator
du -sh ~/.npm ~/Library/Caches/Homebrew ~/.ollama
docker system df</pre>
<p>Ghi lại các con số, để dọn đúng chỗ đang thật sự lớn trên máy bạn.</p>

<h2 id="xcode">Xcode</h2>
<ul>
<li><b>DerivedData</b> (<code>~/Library/Developer/Xcode/DerivedData</code>): sản phẩm build và chỉ mục. Xoá hết được an toàn; lần build sau lâu hơn vì Xcode build lại từ đầu. Có thể chỉ xoá thư mục của một dự án.</li>
<li><b>Máy giả lập không dùng được nữa</b>: chạy <code>xcrun simctl delete unavailable</code> để xoá máy giả lập của các bản runtime đã gỡ.</li>
<li><b>iOS DeviceSupport</b> (<code>~/Library/Developer/Xcode/iOS DeviceSupport</code>): file gỡ lỗi cho từng iPhone, từng bản iOS bạn từng cắm vào. Bản cũ xoá được, nhưng Xcode chỉ chép lại từ máy còn chạy đúng bản đó, và cần chúng để đọc báo cáo lỗi của bản đó.</li>
<li><b>Archives</b> (<code>~/Library/Developer/Xcode/Archives</code>): xem mục <a href="#giu">Những thứ nên giữ</a>.</li>
</ul>

<h2 id="docker">Docker</h2>
<p><code>docker system df</code> cho thấy image, container, volume và bộ nhớ build đang chiếm bao nhiêu. Sau đó:</p>
<ul>
<li><code>docker system prune</code> xoá container đã dừng, network không container nào dùng, image lơ lửng (dangling) và bộ nhớ build không dùng.</li>
<li>Thêm <code>-a</code> để xoá luôn mọi image không container nào dùng. Lần sau cần thì tải lại.</li>
<li><b>Volume được giữ nguyên</b> trừ khi thêm <code>--volumes</code>. Volume hay chứa dữ liệu cơ sở dữ liệu, kiểm kỹ trước khi thêm.</li>
</ul>

<h2 id="node">node_modules và npm</h2>
<ul>
<li><b>node_modules</b> trong dự án đã thôi làm xoá được. Chạy <code>npm install</code> là có lại, theo <code>package.json</code> và file lock.</li>
<li><b>Bộ nhớ đệm npm</b> nằm ở <code>~/.npm</code>. Tài liệu của npm nói thường không cần xoá vì bộ nhớ đệm tự sửa lỗi, nên lệnh <code>npm cache clean --force</code> mới bắt thêm cờ force. Chỉ xoá khi cần lấy lại chỗ.</li>
</ul>
<h3>Cách xoá bộ nhớ đệm npm</h3>
<p>npm không tự xoá dữ liệu trong bộ nhớ đệm: bộ nhớ đệm lớn dần theo số gói bạn cài.</p>
<ol>
<li>Xem nó nặng bao nhiêu: <code class="cp">du -sh ~/.npm</code></li>
<li>Muốn dọn gọn mà không xoá hết, chạy <code class="cp">npm cache verify</code>. Lệnh này kiểm bộ nhớ đệm và bỏ phần dữ liệu không còn cần.</li>
<li>Muốn xoá hết, chạy <code class="cp">npm cache clean --force</code>. Lần cài sau npm tải lại gói.</li>
</ol>

<h2 id="brew">Homebrew và pip</h2>
<ul>
<li><b>Homebrew</b> tự xoá bản cũ khi nâng cấp và dọn thêm mỗi 30 ngày. Bộ nhớ tải về thường ở <code>~/Library/Caches/Homebrew</code>; <code>brew cleanup</code> xoá phần không cần nữa.</li>
<li><b>pip</b>: <code>pip cache dir</code> cho biết bộ nhớ đệm ở đâu, <code>pip cache purge</code> xoá toàn bộ.</li>
</ul>

<h2 id="ai">Mô hình AI chạy trên máy</h2>
<ul>
<li><b>Ollama</b> lưu mô hình ở <code>~/.ollama/models</code>. Chạy <code>ollama list</code>, rồi <code>ollama rm tên-mô-hình</code> với mô hình không dùng. LM Studio và Hugging Face có trong bài <a href="{HOME}xoa-mo-hinh-ai-tren-mac/">xoá mô hình AI chạy tại máy trên Mac</a>.</li>
<li><b>Hugging Face</b> tải về <code>~/.cache/huggingface</code>.</li>
</ul>
<p>Một mô hình có thể nặng vài GB, nên trên máy làm AI đây thường là chỗ giải phóng được nhiều nhất.</p>

<h2 id="giu">Những thứ nên giữ</h2>
<ul>
<li><b>Archive Xcode của các bản đã phát hành.</b> Cần chúng để đọc báo cáo lỗi (crash) của bản đó. Chỉ xoá archive của bản chưa từng phát hành.</li>
<li><b>Volume Docker</b> có dữ liệu bạn cần.</li>
<li><b>Thứ không tạo lại được</b>: cơ sở dữ liệu trên máy, bộ dữ liệu tự tạo, mô hình đã tinh chỉnh.</li>
</ul>

<h2 id="tidymint">Tidymint giúp được gì</h2>
<p><a href="{HOME}">Tidymint</a> là app dọn Mac, dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt. Với dân lập trình, Tidymint:</p>
<ul>
<li>liệt kê <b>bộ nhớ đệm npm</b> và bộ nhớ đệm của bạn (gồm cả Homebrew, pip) trong <b>Dọn ngay</b>, chia nhóm, giải thích trước khi bạn bấm Dọn;</li>
<li>dọn thư mục <code>_to_delete</code>, <code>_tmp</code> trong các <b>thư mục dự án</b> bạn khai ở Cài đặt;</li>
<li>tìm <b>thư viện của dự án bỏ yên 6 tháng</b> (node_modules, môi trường Python, thư mục build) trong các thư mục dự án đó, cùng các bản sao làm việc Git do Git hoặc công cụ AI viết code bỏ lại. Không tick sẵn, và Tidymint kiểm lại ngay lúc bạn bấm Dọn (từ bản 0.5.2);</li>
<li>liệt kê <b>mô hình AI chạy trên máy</b> (Ollama, Hugging Face, LM Studio) trong <b>Dọn theo ứng dụng</b>, mỗi mô hình một dòng. File dùng chung giữa các mô hình hiện riêng và chỉ đi khi mọi mô hình dùng nó đều được chọn. Khoá và mã đăng nhập luôn bị khoá (từ bản 0.5.2);</li>
<li>ghi chú dễ hiểu trong <b>Bản đồ ổ đĩa</b> cho DerivedData, CoreSimulator, node_modules, iOS DeviceSupport, <code>.ollama</code>, Hugging Face, để biết bong bóng to là gì trước khi xử lý;</li>
<li>kiểm thư mục dự án trước khi xoá <a href="{HOME}xoa-file-trung-mac/">file trùng</a> mà script vẫn đang dùng.</li>
</ul>
<p>Tidymint không chạy lệnh <code>docker</code> hay <code>xcrun</code> thay bạn. Mọi thứ bạn chọn luôn vào Thùng rác trước.</p>
{CTA}
""",
  faq=[
    ("Xoá DerivedData có an toàn không?", "Có. Xcode tự tạo lại. Lần build sau lâu hơn, và xoá DerivedData cũng là cách hay dùng để chữa lỗi build lạ."),
    ("docker system prune có xoá volume không?", "Không. Volume được giữ trừ khi thêm --volumes. Mặc định lệnh xoá container đã dừng, network không dùng, image lơ lửng và bộ nhớ build không dùng."),
    ("Xoá node_modules được không?", "Được, với dự án bạn không làm nữa. Chạy npm install trong dự án là có lại."),
    ("Có nên xoá bộ nhớ đệm npm không?", "Chỉ khi cần lấy lại chỗ. Tài liệu npm nói bộ nhớ đệm tự sửa lỗi, xoá đi hiếm khi chữa được gì."),
    ("Tidymint có xoá dữ liệu Xcode, Docker không?", "Chỉ những gì bạn chọn. Dọn ngay liệt kê dữ liệu build Xcode (DerivedData) theo từng dự án, không chọn sẵn. Dữ liệu hệ thống liệt kê file build, bộ nhớ đệm máy ảo và file hỗ trợ thiết bị cũ, đều không chọn sẵn. Bản archive Xcode không bao giờ được đưa ra để xoá: giữ lại để đọc báo cáo lỗi. Tidymint không chạy lệnh Docker hay Xcode, mọi thứ vào Thùng rác trước."),
  ],
  sources=[
    ("Docker: docker system prune", "https://docs.docker.com/reference/cli/docker/system/prune/"),
    ("Docker: dọn đối tượng không dùng", "https://docs.docker.com/engine/manage-resources/pruning/"),
    ("npm: npm cache", "https://docs.npmjs.com/cli/v11/commands/npm-cache"),
    ("Homebrew FAQ", "https://docs.brew.sh/FAQ"),
    ("pip: pip cache", "https://pip.pypa.io/en/stable/cli/pip_cache/"),
    ("Ollama FAQ: nơi lưu mô hình", "https://docs.ollama.com/faq"),
    ("Apple Developer: lấy ký hiệu hệ điều hành để đọc báo cáo lỗi", "https://developer.apple.com/documentation/xcode/acquiring-operating-system-symbol-information"),
    ("Apple Developer: build app kèm thông tin gỡ lỗi (giữ archive)", "https://developer.apple.com/documentation/xcode/building-your-app-to-include-debugging-information"),
    ("Kodeco: hiểu và quản lý dung lượng Xcode", "https://www.kodeco.com/19998365-understanding-and-managing-xcode-space"),
  ],
  related=[("Dữ liệu hệ thống trên Mac là gì", "{HOME}du-lieu-he-thong-mac/"), ("Xoá file trùng an toàn", "{HOME}xoa-file-trung-mac/"), ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/")],
  alt="clean-developer-files-mac",
),
dict(
  lang="en", slug="remove-duplicate-files-mac", topic="disk", date="2026-10-29", read="7 min read",
  title="How to Remove Duplicate Files on Mac Safely | Tidymint",
  desc="Duplicate downloads, photos and exports waste gigabytes. How to find and remove them on Mac without breaking a project that still uses one copy.",
  crumb="Remove duplicate files on Mac",
  h1="How to remove duplicate files on Mac, safely",
  tldr="Duplicates pile up from downloading the same file twice, exporting again, and copying folders between projects. For photos, use <b>Photos › Utilities › Duplicates</b> and merge. For other files, compare by <b>content</b>, not by name, always <b>keep one copy</b>, and before deleting a copy inside a project, check that <b>no script points to that exact path</b>. Move duplicates to the Trash rather than deleting them outright.",
  toc=[("why","Why duplicates pile up"),("photos","Photos: use the built-in Duplicates"),("finder","Other files: find them by hand"),
       ("risk","The real risk: breaking a project"),("rules","Four rules for a safe clean-up"),("tidymint","Do it with Tidymint"),("faq","FAQ")],
  body="""
<h2 id="why">Why duplicates pile up</h2>
<ul>
<li>The same file downloaded twice: <code>report.pdf</code>, <code>report (1).pdf</code>, <code>report (2).pdf</code>.</li>
<li>Video and design exports saved again after a small change.</li>
<li>Folders copied between projects "just to be safe".</li>
<li>Photos imported from a phone and also saved from a chat app.</li>
</ul>

<h2 id="photos">Photos: use the built-in Duplicates</h2>
<p>If your pictures live in the Photos app, use Apple's own tool:</p>
<ol class="steps">
<li>Open <b>Photos</b> and click <b>Duplicates</b> under <b>Utilities</b> in the sidebar.</li>
<li>Select the duplicates to merge (Command-A selects all).</li>
<li>Click <b>Merge</b> and confirm. One original stays in your library; the rest go to <b>Recently Deleted</b>, where you can recover them for 30 days.</li>
</ol>
<p>Never delete files inside the Photos library package in Finder. Always work from the Photos app.</p>

<h2 id="finder">Other files: find them by hand</h2>
<ul>
<li>In Finder, search your Downloads for <code>(1)</code> and <code>copy</code> to catch the obvious ones.</li>
<li>Sort folders by <b>Size</b>: identical files often sit next to each other with the same size.</li>
<li>Before deleting, open both copies. Same name and size is a strong hint, not proof that two files are identical.</li>
</ul>
<p>This works for a few files. For a whole drive, Tidymint compares file contents for you, which is faster and more reliable.</p>

<h2 id="risk">The real risk: breaking a project</h2>
<p>Most duplicate finders only ask "are these two files the same?". For people who write scripts, automations or AI skills, a second question matters: <b>does something point to this exact copy?</b></p>
<p>A Python script that reads <code>data/prices.csv</code>, a shell script that copies <code>assets/logo.png</code>, a skill file that names a template: delete that copy and the script breaks, even though an identical file exists somewhere else. The file wasn't junk. Its location was the point.</p>

<h2 id="rules">Four rules for a safe clean-up</h2>
<ol class="steps">
<li><b>Match by content.</b> Same name does not mean same file, and the same file can have different names.</li>
<li><b>Always keep one copy</b>, preferably the one outside Downloads, Desktop and temp folders.</li>
<li><b>Check your projects</b> before removing a copy that lives inside one.</li>
<li><b>Use the Trash, not permanent delete</b>, so a mistake costs you a drag back, not a lost file.</li>
</ol>

<h2 id="tidymint">Do it with Tidymint</h2>
<figure class="fig-app"><img src="../dupes.jpg" alt="Tidymint's Duplicates page: groups of identical files with one copy kept" width="1600" height="1079" loading="lazy"><figcaption>Duplicates in Tidymint: identical files grouped, one copy always kept.</figcaption></figure>
<p><a href="{HOME}">Tidymint</a> is a Mac cleaner, free to clean, with an open-source core, built around those four rules:</p>
<ul>
<li>It scans Documents, Downloads, Desktop, Pictures, Movies and Music, plus any external drive or folder you add in Settings, for files of 1 MB or more and <b>matches them by content</b>, not by name. When a file is on both the Mac and a drive, you choose which copy to keep.</li>
<li>It skips folders like <code>.git</code>, <code>node_modules</code>, virtual environments, <code>build</code> and DerivedData.</li>
<li><b>One copy is always kept</b>: preferably one outside Downloads, Desktop and temp folders, then the one with the shorter path.</li>
<li>Before anything moves, it offers to <b>check your project folders</b> (set in Settings). It searches scripts and notes there for each file name, shows which script uses which copy, and offers to untick those and remove the rest.</li>
<li>Everything always goes to the Trash first, with Undo.</li>
</ul>
{CTA}
""",
  faq=[
    ("Is it safe to delete duplicate files on Mac?", "Yes, if you keep one copy, match files by content rather than name, and move them to the Trash so you can undo. Check first that no script or project points to the copy you remove."),
    ("Does macOS have a duplicate file finder?", "For photos and videos, yes: Photos › Utilities › Duplicates lets you merge them. For other files, macOS has no built-in duplicate finder."),
    ("Can two files with the same name be different?", "Yes. Name and size are only hints. Comparing the content (a checksum) is the reliable way to know two files are identical."),
    ("Which copy should I keep?", "Usually the one inside an organised folder rather than Downloads or Desktop. If a script or project uses one copy, keep that one."),
    ("How does Tidymint protect projects?", "Before removing duplicates, Tidymint can search the project folders you add in Settings for scripts and notes that mention each file, show you which ones are used, and leave them in place."),
  ],
  sources=[
    ("Apple: Remove duplicate photos and videos on Mac", "https://support.apple.com/guide/photos/remove-duplicates-pht5a3157c1d/mac"),
  ],
  related=[("Xcode, Docker, node_modules: cleaning developer files", "{HOME}clean-developer-files-mac/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Tidymint home", "{HOME}")],
  alt="xoa-file-trung-mac",
),
dict(
  lang="vi", slug="xoa-file-trung-mac", topic="disk", date="2026-10-29", read="7 phút đọc",
  title="Cách xoá file trùng trên Mac an toàn | Tidymint",
  desc="File tải về hai lần, ảnh lưu nhiều bản, file xuất lặp lại chiếm hàng GB. Cách tìm và xoá file trùng trên Mac mà không làm hỏng dự án vẫn đang dùng một bản.",
  crumb="Xoá file trùng trên Mac",
  h1="Cách xoá file trùng trên Mac an toàn",
  tldr="File trùng sinh ra khi tải một file hai lần, xuất lại sau khi sửa nhỏ, hay chép thư mục giữa các dự án. Với ảnh, dùng <b>Ảnh › Tiện ích › Bản trùng lặp</b> rồi gộp. Với file khác, so theo <b>nội dung</b> chứ không theo tên, luôn <b>giữ lại một bản</b>, và trước khi xoá bản nằm trong dự án, kiểm xem <b>có script nào trỏ tới đúng đường dẫn đó</b> không. Chuyển vào Thùng rác thay vì xoá thẳng.",
  toc=[("vi-sao","Vì sao file trùng nhiều"),("anh","Ảnh: dùng tính năng Bản trùng lặp sẵn có"),("tim-tay","File khác: tìm bằng tay"),
       ("rui-ro","Rủi ro thật: làm hỏng dự án"),("luat","Bốn luật dọn file trùng an toàn"),("tidymint","Làm bằng Tidymint"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="vi-sao">Vì sao file trùng nhiều</h2>
<ul>
<li>Một file tải hai lần: <code>bao-cao.pdf</code>, <code>bao-cao (1).pdf</code>, <code>bao-cao (2).pdf</code>.</li>
<li>Video, file thiết kế xuất lại sau một chỉnh sửa nhỏ.</li>
<li>Thư mục chép sang dự án khác "cho chắc".</li>
<li>Ảnh vừa nhập từ điện thoại, vừa lưu từ Zalo.</li>
</ul>

<h2 id="anh">Ảnh: dùng tính năng Bản trùng lặp sẵn có</h2>
<p>Nếu ảnh nằm trong app Ảnh (Photos), dùng luôn công cụ của Apple:</p>
<ol class="steps">
<li>Mở <b>Ảnh</b>, bấm <b>Bản trùng lặp</b> (Duplicates) trong mục <b>Tiện ích</b> (Utilities) ở thanh bên.</li>
<li>Chọn các bản trùng muốn gộp (Command-A để chọn hết).</li>
<li>Bấm <b>Gộp</b> (Merge) rồi xác nhận. Một bản gốc ở lại thư viện, các bản còn lại vào <b>Đã xoá gần đây</b>, lấy lại được trong 30 ngày.</li>
</ol>
<p>Đừng bao giờ xoá file bên trong gói thư viện Ảnh bằng Finder. Luôn làm trong app Ảnh.</p>

<h2 id="tim-tay">File khác: tìm bằng tay</h2>
<ul>
<li>Trong Finder, tìm <code>(1)</code> và <code>copy</code> trong thư mục Tải về để bắt các bản trùng dễ thấy.</li>
<li>Sắp xếp thư mục theo <b>Kích thước</b>: file giống nhau hay nằm cạnh nhau với cùng dung lượng.</li>
<li>Trước khi xoá, mở cả hai bản. Cùng tên, cùng dung lượng chỉ là dấu hiệu, chưa chắc hai file giống hệt.</li>
</ul>
<p>Cách này ổn với vài file. Với cả ổ, Tidymint so nội dung file giúp bạn, nhanh và chắc hơn.</p>

<h2 id="rui-ro">Rủi ro thật: làm hỏng dự án</h2>
<p>Phần lớn app tìm file trùng chỉ hỏi "hai file này có giống nhau không?". Với người viết script, tự động hoá hay skill cho AI, còn một câu nữa: <b>có thứ gì đang trỏ tới đúng bản này không?</b></p>
<p>Một script Python đọc <code>data/gia.csv</code>, một script shell chép <code>assets/logo.png</code>, một file skill gọi tên một mẫu: xoá bản đó là script hỏng, dù ở chỗ khác vẫn còn một bản y hệt. File đó không phải rác. Vị trí của nó mới là điều quan trọng.</p>

<h2 id="luat">Bốn luật dọn file trùng an toàn</h2>
<ol class="steps">
<li><b>So theo nội dung.</b> Cùng tên chưa chắc cùng file, và cùng một file có thể mang tên khác nhau.</li>
<li><b>Luôn giữ một bản</b>, ưu tiên bản nằm ngoài Tải về, Màn hình nền và thư mục tạm.</li>
<li><b>Kiểm dự án</b> trước khi xoá bản nằm trong dự án.</li>
<li><b>Chuyển vào Thùng rác, không xoá thẳng</b>, để lỡ nhầm chỉ mất một thao tác kéo lại.</li>
</ol>

<h2 id="tidymint">Làm bằng Tidymint</h2>
<figure class="fig-app"><img src="../dupes.jpg" alt="Trang File trùng của Tidymint: các nhóm file giống hệt nhau, luôn giữ một bản" width="1600" height="1079" loading="lazy"><figcaption>File trùng trong Tidymint: gom nhóm file giống hệt nhau, luôn giữ lại một bản.</figcaption></figure>
<p><a href="{HOME}">Tidymint</a> là app dọn Mac, dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt, làm theo đúng bốn luật trên:</p>
<ul>
<li>Quét Tài liệu, Tải về, Màn hình nền, Ảnh, Phim, Nhạc, cùng ổ ngoài hay thư mục bạn thêm ở Cài đặt, tìm file từ 1 MB trở lên và <b>so theo nội dung</b>, không theo tên. File có cả trên máy lẫn trên ổ ngoài thì bạn chọn giữ bản nào.</li>
<li>Bỏ qua các thư mục như <code>.git</code>, <code>node_modules</code>, môi trường ảo Python, <code>build</code>, DerivedData.</li>
<li><b>Luôn giữ một bản</b>: ưu tiên bản nằm ngoài Tải về, Màn hình nền và thư mục tạm, rồi tới bản có đường dẫn ngắn hơn.</li>
<li>Trước khi chuyển, Tidymint đề nghị <b>kiểm thư mục dự án</b> (khai ở Cài đặt): tìm tên từng file trong script và ghi chú ở đó, cho thấy script nào đang dùng bản nào, rồi đề nghị bỏ tick các bản đó và xoá phần còn lại.</li>
<li>Mọi thứ luôn vào Thùng rác trước, có thể hoàn tác.</li>
</ul>
{CTA}
""",
  faq=[
    ("Xoá file trùng trên Mac có an toàn không?", "An toàn nếu bạn giữ lại một bản, so file theo nội dung chứ không theo tên, và chuyển vào Thùng rác để còn hoàn tác. Kiểm trước xem có script hay dự án nào trỏ tới bản định xoá không."),
    ("macOS có sẵn công cụ tìm file trùng không?", "Với ảnh và video thì có: Ảnh › Tiện ích › Bản trùng lặp cho phép gộp. Với file khác, macOS không có công cụ tìm file trùng sẵn."),
    ("Hai file cùng tên có thể khác nhau không?", "Có. Tên và dung lượng chỉ là dấu hiệu. So nội dung (mã kiểm tra) mới chắc hai file giống hệt."),
    ("Nên giữ bản nào?", "Thường là bản trong thư mục đã sắp xếp, không phải trong Tải về hay Màn hình nền. Nếu một script hay dự án đang dùng một bản, giữ bản đó."),
    ("Tidymint bảo vệ dự án thế nào?", "Trước khi xoá file trùng, Tidymint có thể tìm trong các thư mục dự án bạn khai ở Cài đặt những script, ghi chú nhắc tới từng file, cho bạn thấy file nào đang được dùng và để nguyên các file đó."),
  ],
  sources=[
    ("Apple: Xoá ảnh và video trùng lặp trên Mac", "https://support.apple.com/guide/photos/remove-duplicates-pht5a3157c1d/mac"),
  ],
  related=[("Dọn dữ liệu lập trình trên Mac", "{HOME}don-du-lieu-lap-trinh-mac/"), ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="remove-duplicate-files-mac",
),
dict(
  lang="en", slug="free-up-ram-mac", topic="compare", date="2026-10-29", read="6 min read",
  title="Do Mac RAM Cleaners Help? What Actually Works | Tidymint",
  desc="Free RAM does not make a Mac faster. What memory pressure in Activity Monitor tells you, why RAM cleaners can backfire, and what actually helps.",
  crumb="Do RAM cleaners help?",
  h1="Do RAM cleaners help a Mac? What actually works",
  tldr="Usually not. macOS puts your memory <b>to work</b>, keeping recently used files cached so apps open faster. Apple says unused memory doesn't make a Mac faster. Check <b>memory pressure</b> in Activity Monitor instead: green is fine, yellow means you may eventually need more RAM, red means you need more. If it is red, quit the apps using the most memory or restart. A cleaner that empties memory throws away that cache.",
  toc=[("myth","The myth: free RAM is fast RAM"),("check","What to check instead"),("cleaners","Why RAM cleaners can backfire"),
       ("works","What actually helps"),("tidymint","What Tidymint does with memory"),("faq","FAQ")],
  body="""
<h2 id="myth">The myth: free RAM is fast RAM</h2>
<p>Open Activity Monitor on almost any Mac and "Memory Used" looks high. That looks like a problem, and memory cleaners promise to fix it by freeing memory with one click.</p>
<p>Apple's own guide says the opposite: macOS gets the best performance by using and managing all of your memory, and <b>having unused memory doesn't make your Mac faster</b>.</p>

<h2 id="check">What to check instead</h2>
<p>Open <b>Activity Monitor</b> (Applications › Utilities) and click <b>Memory</b>. Look at the <b>Memory Pressure</b> graph at the bottom, not at "Memory Used":</p>
<div class="tbl"><table>
<tr><th>Color</th><th>What Apple says it means</th></tr>
<tr><td>Green</td><td>Your Mac is using its RAM efficiently</td></tr>
<tr><td>Yellow</td><td>Your Mac might eventually need more RAM</td></tr>
<tr><td>Red</td><td>Your Mac needs more RAM</td></tr>
</table></div>
<p>Two other numbers help: <b>Cached Files</b> is memory holding recently used files so they open faster, and <b>Swap Used</b> is disk space macOS uses when RAM is full. A little swap is normal. Swap that keeps growing while pressure is red is the real sign of a memory shortage.</p>

<h2 id="cleaners">Why RAM cleaners can backfire</h2>
<p>Much of the memory a cleaner "frees" is that cache of recently used files. Apple describes it as memory that stays cached until it is overwritten, so reopening an app is quicker. Empty it, and the next app or file you open has to be read from disk again. The number in the menu bar looks better; the Mac feels the same or slower.</p>
<p>The other part, memory that apps are actively using, comes back as soon as you use those apps again.</p>

<h2 id="works">What actually helps</h2>
<ol class="steps">
<li><b>Find the heavy app.</b> In Activity Monitor › Memory, sort by the Memory column. Browsers with many tabs, video editors and local AI models are common at the top.</li>
<li><b>Quit what you don't need</b>, or close tabs. That frees memory that was really in use. If the same apps open every time you log in, <a href="{HOME}stop-apps-opening-at-startup-mac/">stop apps from opening at startup</a>.</li><li><b>Cap apps that reserve memory.</b> Some apps hold a set share of RAM on purpose. Photoshop takes 70% of available RAM by default; lower it in Photoshop › Settings › Performance if you run other heavy apps at the same time (<a href="{HOME}adobe-storage-mac/">details in our Adobe guide</a>).</li>
<li><b>Restart</b> if the Mac has been on for weeks or an app seems to leak memory.</li>
<li><b>Keep free disk space.</b> When RAM is short, macOS swaps to disk, which needs room on the drive.</li>
<li><b>If pressure is red every day</b>, your workload needs more memory. On Apple silicon Macs, memory can't be upgraded later, so this matters most when choosing your next Mac.</li>
</ol>

<h2 id="tidymint">What Tidymint does with memory</h2>
<p>We chose not to build a "free RAM" button, for the reasons above. <a href="{HOME}">Tidymint</a>'s menu bar monitor shows free memory next to free disk space and can alert you when memory use goes above 90 percent, so you know when to look at Activity Monitor. The rest of the app is about disk space: caches, logs, old downloads, app leftovers, large files and duplicates, and everything always goes to the Trash first.</p>
{CTA}
""",
  faq=[
    ("Does freeing RAM make a Mac faster?", "Usually not. Apple says unused memory doesn't make a Mac faster. macOS keeps recently used files in memory so apps open faster."),
    ("How do I know if my Mac needs more RAM?", "Open Activity Monitor › Memory and look at Memory Pressure. If it is red most of the time during your normal work, your Mac needs more RAM."),
    ("Is high Memory Used a problem?", "Not by itself. Part of it is cached files that macOS gives up as soon as another app needs the space. Memory pressure is the number to watch."),
    ("Should I use a RAM cleaner app?", "There is little reason to. Emptying the file cache makes the next app launch read from disk again. Quitting heavy apps or restarting frees memory that was really in use."),
    ("Does Tidymint free RAM?", "No. Tidymint shows free memory in the menu bar and can alert you when memory use goes above 90 percent, but it has no button that empties memory."),
  ],
  sources=[
    ("Apple: Check if your Mac needs more RAM in Activity Monitor", "https://support.apple.com/guide/activity-monitor/check-if-your-mac-needs-more-ram-actmntr34865/mac"),
    ("Apple: View memory usage in Activity Monitor on Mac", "https://support.apple.com/guide/activity-monitor/view-memory-usage-actmntr1004/mac"),
    ("Adobe: Configure Photoshop performance preferences (Memory Usage defaults to 70%, History States)", "https://helpx.adobe.com/photoshop/desktop/get-started/settings-and-preferences/configure-photoshop-performance-preferences.html"),
  ],
  related=[("Free CleanMyMac alternative", "{HOME}cleanmymac-alternative/"), ("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Tidymint home", "{HOME}")],
  alt="giai-phong-ram-mac",
),

dict(
  lang="vi", slug="giai-phong-ram-mac", topic="compare", date="2026-11-03", read="6 phút đọc",
  title="App giải phóng RAM cho Mac có tác dụng không? | Tidymint",
  desc="RAM trống không làm Mac nhanh hơn. Cách đọc Áp lực Bộ nhớ trong Giám sát hoạt động, vì sao app xả RAM có thể phản tác dụng, và việc nào có ích cho máy.",
  crumb="App giải phóng RAM",
  h1="App giải phóng RAM cho Mac có tác dụng không? Việc nào có ích",
  tldr="Thường là không. macOS chủ động <b>dùng</b> RAM: giữ sẵn file vừa dùng để mở app nhanh hơn. Apple ghi rõ bộ nhớ trống không nhất thiết làm máy nhanh hơn. Hãy xem <b>Áp lực Bộ nhớ</b> trong Giám sát hoạt động: xanh là ổn, vàng là máy có thể cần thêm RAM, đỏ là cần thêm RAM. Đỏ thì tắt app đang ngốn nhiều nhất hoặc khởi động lại. App xả RAM chỉ vứt đi phần bộ nhớ đệm đó.",
  toc=[("lam-tuong","Hiểu lầm: RAM trống là máy nhanh"),("xem-gi","Nên xem chỉ số nào"),("xa-ram","Vì sao xả RAM có thể phản tác dụng"),
       ("cach-dung","Việc có ích cho máy"),("tidymint","Tidymint làm gì với RAM"),("faq","Hỏi đáp")],
  body="""
<h2 id="lam-tuong">Hiểu lầm: RAM trống là máy nhanh</h2>
<p>Mở Giám sát hoạt động (Activity Monitor) trên gần như mọi máy Mac, ô "Bộ nhớ Được sử dụng" (Memory Used) đều cao. Nhìn thì giống có vấn đề, và các app giải phóng RAM hứa sửa bằng một cú bấm.</p>
<p>Hướng dẫn của Apple nói ngược lại: macOS đạt hiệu suất tối đa bằng cách dùng và quản lý hết bộ nhớ, và <b>có bộ nhớ trống không nhất thiết làm máy nhanh hơn</b>.</p>

<h2 id="xem-gi">Nên xem chỉ số nào</h2>
<p>Mở <b>Giám sát hoạt động</b> (Ứng dụng › Tiện ích), bấm <b>Bộ nhớ</b> (Memory). Nhìn đồ thị <b>Áp lực Bộ nhớ</b> (Memory Pressure) ở cuối cửa sổ, đừng nhìn "Bộ nhớ Được sử dụng":</p>
<div class="tbl"><table>
<tr><th>Màu</th><th>Apple giải thích</th></tr>
<tr><td>Xanh lục</td><td>Máy đang dùng RAM một cách hiệu quả</td></tr>
<tr><td>Vàng</td><td>Máy có thể cần thêm RAM</td></tr>
<tr><td>Đỏ</td><td>Máy cần thêm RAM</td></tr>
</table></div>
<p>Hai con số nữa cần lưu ý. <b>Tệp được ghi vào Bộ nhớ đệm</b> (Cached Files) là phần RAM giữ file vừa dùng để mở lại nhanh hơn. <b>Mức hoán đổi Được sử dụng</b> (Swap Used) là chỗ trên ổ khởi động macOS mượn khi RAM đầy. Có chút swap là bình thường, swap cứ tăng trong lúc Áp lực Bộ nhớ đỏ mới là dấu hiệu thiếu RAM thật.</p>

<h2 id="xa-ram">Vì sao xả RAM có thể phản tác dụng</h2>
<p>Phần lớn RAM mà các ứng dụng dọn dẹp khác nói "giải phóng" chính là bộ nhớ đệm file kể trên. Theo Apple, phần này nằm yên trong RAM tới khi bị ghi đè, nhờ vậy mở lại app nhanh hơn. Xả nó đi thì app hay file mở tiếp theo phải đọc lại từ ổ. Con số trên menu bar đẹp hơn, còn máy vẫn vậy, thậm chí còn chậm hơn.</p>
<p>Phần còn lại là bộ nhớ app đang dùng thật. Phần này quay lại ngay khi bạn dùng tiếp các app đó.</p>

<h2 id="cach-dung">Việc có ích cho máy</h2>
<ol class="steps">
<li><b>Tìm app nặng.</b> Trong Giám sát hoạt động › Bộ nhớ, bấm cột Bộ nhớ để xếp từ cao xuống. Trình duyệt mở nhiều tab, app dựng video, mô hình AI chạy trên máy hay nằm đầu danh sách.</li>
<li><b>Tắt app không dùng</b> hoặc đóng bớt tab. Cách này trả lại phần RAM đang dùng thật. App nào cứ tự mở mỗi lần bật máy thì xem <a href="{HOME}tat-app-tu-mo-khi-khoi-dong-mac/">cách tắt app tự mở khi khởi động MacBook</a>.</li>
<li><b>Giới hạn app tự giữ RAM.</b> Vài app cố ý giữ sẵn một phần RAM. Photoshop mặc định giữ 70% RAM khả dụng; hay chạy thêm app nặng cùng lúc thì giảm ở Photoshop › Settings › Performance (<a href="{HOME}adobe-chiem-dung-luong-mac/">cách làm trong bài Adobe</a>).</li>
<li><b>Khởi động lại</b> khi máy đã chạy nhiều tuần liền, hoặc một app có vẻ ngốn RAM tăng dần.</li>
<li><b>Giữ ổ cứng còn chỗ trống.</b> Thiếu RAM thì macOS hoán đổi ra ổ cứng, khuyến nghị dọn dẹp ổ cứng cùng Tidymint.</li>
<li><b>Ngày nào Áp lực Bộ nhớ cũng đỏ</b> có nghĩa là công việc của bạn cần nhiều RAM hơn.</li>
</ol>

<h2 id="tidymint">Tidymint làm gì với RAM</h2>
<p>Chúng tôi chọn không làm nút giải phóng RAM, vì những lý do trên. Menu bar của <a href="{HOME}">Tidymint</a> hiện RAM còn trống cạnh dung lượng ổ còn trống, và báo khi RAM dùng trên 90% (tối đa 1 giờ một lần, tắt được ở Cài đặt › Cảnh báo RAM cao), để bạn biết lúc nào nên mở Giám sát hoạt động. Phần còn lại của app lo dung lượng ổ: bộ nhớ đệm, nhật ký, file tải về cũ, phần sót lại của app đã gỡ, file lớn và file trùng. Mọi thứ luôn vào Thùng rác trước.</p>
{CTA}""",
  faq=[
    ("Giải phóng RAM có làm Mac nhanh hơn không?", "Thường là không. Apple ghi rõ bộ nhớ trống không nhất thiết làm máy nhanh hơn. macOS giữ file vừa dùng trong RAM để mở app nhanh hơn."),
    ("Làm sao biết Mac có cần thêm RAM không?", "Mở Giám sát hoạt động › Bộ nhớ, xem đồ thị Áp lực Bộ nhớ. Nếu nó đỏ phần lớn thời gian trong lúc bạn làm việc bình thường, máy cần thêm RAM."),
    ("Bộ nhớ Được sử dụng cao có sao không?", "Tự nó thì không. Một phần là file được giữ trong bộ nhớ đệm, macOS nhả ra ngay khi app khác cần chỗ. Chỉ số cần theo dõi là Áp lực Bộ nhớ."),
    ("Có nên cài app giải phóng RAM không?", "Không có nhiều lý do để cài. Xả bộ nhớ đệm file khiến lần mở app sau phải đọc lại từ ổ. Tắt app nặng hoặc khởi động lại mới trả lại phần RAM đang dùng thật."),
    ("Photoshop chiếm 8 GB RAM dù đang rảnh có sao không?", "Bình thường. Photoshop mặc định giữ 70% RAM khả dụng cho riêng nó. Hay chạy thêm app nặng thì giảm ô Let Photoshop Use trong Photoshop › Settings › Performance, rồi mở lại app."),
    ("Tidymint có giải phóng RAM không?", "Không. Tidymint hiện RAM còn trống trên menu bar và báo khi RAM dùng trên 90%, nhưng không có nút xả bộ nhớ."),
  ],
  sources=[
    ("Apple: Kiểm tra xem máy Mac có cần thêm RAM không trong Giám sát hoạt động", "https://support.apple.com/vi-vn/guide/activity-monitor/actmntr34865/mac"),
    ("Apple: Xem mức sử dụng bộ nhớ trong Giám sát hoạt động trên máy Mac", "https://support.apple.com/vi-vn/guide/activity-monitor/actmntr1004/mac"),
    ("Adobe: Cấu hình Performance trong Photoshop (Memory Usage mặc định 70%)", "https://helpx.adobe.com/photoshop/desktop/get-started/settings-and-preferences/configure-photoshop-performance-preferences.html"),
  ],
  related=[("CleanMyMac miễn phí? Lựa chọn hợp pháp", "{HOME}cleanmymac-mien-phi/"), ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="free-up-ram-mac",
),
dict(
  lang="vi", slug="capcut-chiem-dung-luong-mac", topic="apps", date="2026-10-29", read="6 phút đọc",
  title="CapCut chiếm dung lượng Mac: dọn sao an toàn | Tidymint",
  desc="CapCut trên Mac cất bộ nhớ đệm và dự án trong Movies/CapCut. Thư mục nào phình to, phần nào xoá được an toàn, phần nào là bản dựng của bạn không được đụng.",
  crumb="CapCut chiếm dung lượng Mac",
  h1="CapCut chiếm dung lượng Mac: dọn sao cho không mất dự án",
  tldr="CapCut trên Mac cất mọi thứ trong <code>~/Movies/CapCut/User Data</code>. Phần phình nhanh nhất là <b>Cache</b>. Phần lớn trong đó là file tạm CapCut tự tạo lại (ảnh thu nhỏ, sóng âm, bản dựng sẵn, proxy), nhưng có thư mục chứa hiệu ứng, nhạc đã tải và cả file bạn nhập vào dự án. <b>Chỉ xoá đúng thư mục tạm.</b> Thư mục <b>Projects</b> là các bản dựng của bạn, <b>không được xoá</b>. Cách dọn: dùng nút thùng rác trong <b>Cài đặt › Draft</b> và <b>Performance</b> của CapCut, bật tự xoá, hoặc để Tidymint chọn sẵn đúng phần tạm.",
  toc=[("o-dau","CapCut trên Mac lưu dữ liệu ở đâu?"),("cong-dong","Người dùng CapCut đang gặp gì?"),("ben-trong","Bên trong có gì, phần nào xoá được?"),
       ("trong-capcut","Dọn bằng chính CapCut"),("don-tay","Dọn bộ nhớ đệm CapCut bằng tay"),("khong-xoa","Những thứ không được xoá"),("tidymint","Dọn CapCut bằng Tidymint"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="o-dau">CapCut trên Mac lưu dữ liệu ở đâu?</h2>
<p>Khác với nhiều app, CapCut không cất dữ liệu trong thư mục Thư viện mà trong thư mục <b>Phim</b> (Movies) của bạn:</p>
<pre>~/Movies/CapCut/User Data</pre>
<p>Để mở: trong Finder bấm <b>Shift+Cmd+G</b>, dán đường dẫn trên rồi nhấn Return. Đường dẫn này chúng tôi đã kiểm trên máy Mac thật với bản CapCut tải từ App Store (tháng 10/2026). CapCut không có trang hướng dẫn chính thức về chỗ lưu dữ liệu trên Mac.</p>

<h2 id="cong-dong">Người dùng CapCut đang gặp gì?</h2>
<p>Gom từ các diễn đàn, blog hướng dẫn và nhóm dựng video (số do người dùng tự báo, không phải số chính thức của CapCut):</p>
<ul>
<li><b>Bộ nhớ đệm lên hàng chục GB.</b> Một hướng dẫn chuyên về CapCut ghi người dựng thường xuyên hay thấy bộ nhớ đệm khoảng <b>15–30 GB</b>. Trong một diễn đàn CapCut, người trả lời cảnh báo nếu không dọn, bộ nhớ đệm có thể lên tới <b>hàng trăm GB</b>.</li>
<li><b>Không chuyển được sang ổ ngoài.</b> Một người dùng Mac báo CapCut từ chối lưu vào ổ cứng ngoài với lỗi <i>"External device is not supported. Select a local path."</i>, nên mọi thứ dồn vào ổ trong của máy.</li>
<li><b>File proxy.</b> CapCut tạo bản sao độ phân giải thấp của video gốc để dựng mượt hơn. Mỗi video lớn kéo theo một bản proxy.</li>
<li><b>Sợ xoá nhầm dự án.</b> Câu hỏi hay gặp nhất là "xoá bộ nhớ đệm có mất dự án không". Câu trả lời: không, nếu chỉ xoá bộ nhớ đệm. Dự án nằm ở chỗ khác (xem bảng dưới).</li>
<li><b>Ngại bật tự xoá.</b> Một blog Việt khuyên cân nhắc trước khi bật tự xoá theo thời gian, sợ ảnh hưởng dự án đang làm dở. Trên bản Mac chúng tôi kiểm, tuỳ chọn tự xoá nằm ở mục <b>Cache</b> và chỉ áp cho bộ nhớ đệm.</li>
</ul>
<p>Trên máy chúng tôi kiểm (Mac mini, CapCut bản App Store, tháng 10/2026), chỉ vài phút dựng thử một video ngắn, bộ nhớ đệm đã khoảng <b>500 MB</b>.</p>

<h2 id="ben-trong">Bên trong có gì, phần nào xoá được?</h2>
<div class="tbl"><table>
<tr><th>Thư mục</th><th>Chứa gì</th><th>Xoá được không?</th></tr>
<tr><td><code>Cache/frameThumbnail</code></td><td>Ảnh thu nhỏ khung hình trên dòng thời gian</td><td class="y">Được, CapCut tạo lại</td></tr>
<tr><td><code>Cache/audioWave</code></td><td>Hình sóng âm của các đoạn nhạc, giọng nói</td><td class="y">Được, CapCut tạo lại</td></tr>
<tr><td><code>Cache/recognize</code>, <code>AlgorithmCache</code></td><td>Dữ liệu nhận diện, phân tích video</td><td class="y">Được, CapCut tạo lại</td></tr>
<tr><td><code>Cache/ttsTemp</code></td><td>File tạm của giọng đọc chữ thành tiếng</td><td class="y">Được</td></tr>
<tr><td><code>Cache/prerender</code></td><td>Bản dựng sẵn để xem trước mượt hơn (Rendering cache)</td><td class="y">Được, xoá bằng nút trong CapCut</td></tr>
<tr><td><code>Cache/agencycache</code></td><td>File proxy, bản sao độ phân giải thấp của video gốc</td><td class="y">Được, xoá bằng nút trong CapCut</td></tr>
<tr><td><code>Cache/RemuxCache</code></td><td>File CapCut chuyển định dạng để phát mượt (Auto remux)</td><td class="y">Được, xoá bằng nút trong CapCut</td></tr>
<tr><td>Các thư mục khác trong <code>Cache</code></td><td>Hiệu ứng, mẫu, nhạc tải về, file đã nhập</td><td>Để yên nếu không chắc</td></tr>
<tr><td><code>Projects/com.lveditor.draft</code></td><td><b>Các dự án (bản nháp) bạn đang dựng</b></td><td class="n">Không</td></tr>
</table></div>
<p>Trong <code>Cache</code> có vài chục thư mục con. Một số chứa bản sao của đoạn video bạn kéo vào hoặc bản dựng sẵn để xem trước. Vì vậy chúng tôi chỉ khuyên xoá đúng các thư mục tạm đã nêu tên ở trên, không xoá cả <code>Cache</code>.</p>

<h2 id="trong-capcut">Dọn bằng chính CapCut</h2>
<p>CapCut có sẵn nút xoá trong phần Cài đặt (biểu tượng bánh răng ở màn hình chính). Trên máy chúng tôi kiểm, CapCut hiện bằng tiếng Anh với các mục sau:</p>
<div class="tbl"><table>
<tr><th>Tab</th><th>Mục</th><th>Làm gì</th></tr>
<tr><td><b>Draft</b></td><td><b>Cache size</b> + nút thùng rác</td><td>Xem và xoá ngay bộ nhớ đệm chung</td></tr>
<tr><td><b>Draft</b></td><td><b>Cache</b>: Don't delete / Auto delete cache from 30 days ago</td><td>Mặc định là không tự xoá. Chọn dòng dưới để CapCut tự xoá bộ nhớ đệm cũ hơn số ngày bạn đặt</td></tr>
<tr><td><b>Performance</b></td><td><b>Rendering cache size</b> + nút thùng rác</td><td>Xoá bản dựng sẵn để xem trước</td></tr>
<tr><td><b>Performance</b></td><td><b>Auto clear</b>: 10 GB</td><td>Bản dựng sẵn cũ tự xoá khi vượt mức này. Máy ổ nhỏ có thể hạ xuống</td></tr>
<tr><td><b>Performance</b></td><td><b>Proxy size</b>, <b>File size</b> (Auto remux) + nút thùng rác</td><td>Xoá file proxy và file đã chuyển định dạng</td></tr>
</table></div>
<p>Các nút này chỉ xoá bộ nhớ đệm, không đụng tới dự án. Tab <b>Draft</b> còn có dòng <b>Save to</b> cho biết dự án đang lưu ở đâu.</p>

<h2 id="don-tay">Dọn bộ nhớ đệm CapCut bằng tay</h2>
<p>Nút <b>Cache size</b> xoá bộ nhớ đệm của CapCut. Nếu chỉ muốn bỏ phần tạo lại nhanh mà giữ hiệu ứng, mẫu, nhạc đã tải:</p>
<ol class="steps">
<li><b>Thoát hẳn CapCut</b> (Cmd+Q).</li>
<li>Trong Finder bấm <b>Shift+Cmd+G</b>, mở <code>~/Movies/CapCut/User Data/Cache</code>.</li>
<li>Chuyển các thư mục <code>frameThumbnail</code>, <code>audioWave</code>, <code>recognize</code>, <code>AlgorithmCache</code>, <code>ttsTemp</code> vào Thùng rác.</li>
<li>Mở lại CapCut và một dự án để kiểm tra mọi thứ bình thường, rồi mới đổ Thùng rác.</li>
</ol>
<p>Lần mở dự án đầu tiên sau khi dọn có thể chậm hơn một chút, vì CapCut tạo lại ảnh thu nhỏ và sóng âm.</p>

<h2 id="khong-xoa">Những thứ không được xoá</h2>
<ul>
<li><b>Thư mục <code>Projects</code></b> (dòng <b>Save to</b> trong tab Draft): chứa dòng thời gian, hiệu ứng, chỉnh sửa của từng dự án. Xoá là mất bản dựng. Muốn bỏ dự án cũ, xoá ngay trong danh sách Projects của CapCut.</li>
<li><b>Video đã xuất</b>: CapCut lưu ở chỗ bạn chọn khi xuất (xem trong phần cài đặt xuất của CapCut). Đó là thành phẩm của bạn, không phải rác.</li>
<li><b>Cả thư mục <code>User Data</code></b>: đừng xoá cả cụm. Chỉ chọn đúng phần tạm.</li>
</ul>

<h2 id="tidymint">Dọn CapCut bằng Tidymint</h2>
<figure class="fig-app"><img src="../byapp.jpg" alt="Trang Dọn theo ứng dụng của Tidymint: bộ nhớ đệm chọn sẵn, dữ liệu của bạn để bạn tự quyết" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: mỗi app chia theo loại, phần an toàn chọn sẵn, phần quan trọng được khoá.</figcaption></figure>
<p><a href="{HOME}">Tidymint</a> là app dọn Mac, dọn dẹp miễn phí, lõi mã nguồn mở, có tiếng Việt. Mục <b>Dọn theo ứng dụng › CapCut</b>:</p>
<ul>
<li>nhóm <b>File tạm khi dựng video</b> (ảnh thu nhỏ, sóng âm, dữ liệu phân tích, nhật ký) được chọn sẵn, ghi rõ dung lượng;</li>
<li>nhóm <b>File tạm phụ đề và giọng đọc</b> và nhóm <b>Bản dựng sẵn và proxy</b> hiện ra để bạn tự chọn, không chọn sẵn, vì dự án đang dựng có thể còn dùng;</li>
<li>nhóm <b>Dự án</b> hiện ra để bạn thấy nó nặng bao nhiêu, nhưng <b>bị khoá</b>, Tidymint không bao giờ đụng vào;</li>
<li>Tidymint không đụng tới các thư mục khác trong <code>Cache</code>, ví dụ <code>ImportMedias</code> nơi có thể chứa file bạn nhập vào dự án.</li>
</ul>
<p>Mọi thứ luôn vào Thùng rác trước, có thể hoàn tác.</p>
{CTA}
""",
  faq=[
    ("CapCut lưu file ở đâu trên Mac?", "Trong ~/Movies/CapCut/User Data. Thư mục Cache chứa bộ nhớ đệm, thư mục Projects chứa các dự án bạn đang dựng."),
    ("Xoá Cache của CapCut có mất dự án không?", "Dự án nằm riêng ở thư mục Projects, không nằm trong Cache. Nhưng dự án có thể trỏ tới file trong Cache (ví dụ file nhập vào nằm ở Cache/ImportMedias), và CapCut chưa có trang chính thức nói rõ xoá Cache an toàn tới đâu. Nên xuất bản sao dự án quan trọng trước, và chỉ xoá các thư mục tạm."),
    ("Có nên bật tự xoá bộ nhớ đệm trong CapCut không?", "Nên, nếu ổ máy nhỏ. Trong Cài đặt › Draft, mục Cache chọn Auto delete cache from 30 days ago. Trong tab Performance, Auto clear giới hạn bản dựng sẵn ở 10 GB, có thể hạ xuống."),
    ("Vì sao CapCut chiếm nhiều dung lượng vậy?", "Mỗi lần dựng, CapCut tạo ảnh thu nhỏ khung hình, sóng âm, dữ liệu phân tích và tải hiệu ứng, mẫu, nhạc về máy. Dựng càng nhiều, Cache càng lớn."),
    ("Dọn xong CapCut có chậm không?", "Lần mở dự án đầu tiên sau khi dọn có thể chậm hơn một chút vì CapCut tạo lại ảnh thu nhỏ và sóng âm. Sau đó trở lại bình thường."),
    ("Tidymint dọn CapCut có an toàn không?", "Tidymint chỉ chọn sẵn các thư mục tạm CapCut tự tạo lại. Phụ đề, giọng đọc, bản dựng sẵn và proxy hiện ra để bạn tự chọn. Thư mục Dự án bị khoá. Mọi thứ vào Thùng rác trước, lỡ tay vẫn lấy lại được."),
  ],
  sources=[
    ("Ultimate Systems Blog: thư mục và bộ nhớ đệm của CapCut trên Mac, PC", "https://blog.usro.net/2025/08/capcut-folders-cache-mac-and-pc-paths/"),
    ("CapEditCut Community: CapCut is eating all my hard drive (Mac)", "https://www.capeditcut.com/community/capcut/capcut-is-eating-all-my-hard-drive-how-do-i-get-files-to-store-on-an-external-hard-drive/"),
    ("EditLogic: Clear CapCut cache without deleting projects", "https://editlogic.io/how-to-clear-capcut-cache-safely-without-deleting-projects-the-ultimate-performance-guide/"),
    ("Đỗ Văn Phương: CapCut đã làm đầy ổ đĩa máy tính của bạn như thế nào?", "https://dovanphuong.com/capcut-lam-full-o-cung.html"),
  ],
  related=[("Zalo chiếm bao nhiêu GB trên MacBook", "{HOME}zalo-chiem-dung-luong-macbook/"), ("Adobe chiếm bao nhiêu GB trên Mac", "{HOME}adobe-chiem-dung-luong-mac/"), ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/")],
),
]

GUIDES.append(dict(
  lang="vi", slug="quyen-rieng-tu-tidymint", topic="start", date="2026-12-14", read="6 phút đọc",
  title="Tidymint có gửi dữ liệu của bạn đi không? | Tidymint",
  desc="App dọn máy được đọc cả ổ đĩa. Tidymint quét và dọn không cần mạng, không tài khoản. Xem app gửi gì, lúc nào, và Plus cần biết gì.",
  crumb="Quyền riêng tư",
  h1="Tidymint làm gì với dữ liệu của bạn? File ở lại trên máy",
  tldr="Tidymint quét và dọn <b>ngay trên máy bạn</b>, giống người thợ dọn nhà làm việc trong nhà bạn, không mang món đồ nào về. App không có tài khoản, không quảng cáo, và <b>tắt mạng vẫn quét, dọn bình thường</b>. Tidymint không nhận file, tên file hay nội dung file của bạn. App lên mạng để <b>kiểm tra bản mới</b> (kèm vài số liệu sử dụng nếu bạn đồng ý), khi <b>bạn gửi góp ý</b>, và khi bạn dùng <b>Tidymint Plus</b>: dùng thử, key, đồng bộ iCloud. Mã phần dọn dẹp công khai, ai cũng kiểm được.",
  toc=[("vi-sao-can-quyen","Vì sao app dọn máy cần quyền đọc cả ổ"),("chay-tren-may","Tidymint làm việc thế nào"),
       ("khi-nao-len-mang","Lúc nào Tidymint kết nối mạng"),("tu-kiem","Tự kiểm chứng trong 2 phút"),
       ("web","Còn trang web tidymint.app?"),("faq","Câu hỏi thường gặp")],
  body="""
<h2 id="vi-sao-can-quyen">Vì sao app dọn máy cần quyền đọc cả ổ</h2>
<p>Để biết chỗ nào đang chiếm dung lượng, app dọn dẹp phải nhìn được các thư mục macOS giấu đi: bộ nhớ đệm, nhật ký, dữ liệu của Zalo, Chrome, Mail. macOS khoá các thư mục này, chỉ mở khi bạn cấp quyền <b>Truy cập toàn bộ ổ đĩa</b> (Full Disk Access) trong <b>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật</b>.</p>
<p>Theo Apple, quyền này cho app <b>truy cập mọi tệp trên máy</b>, kể cả dữ liệu của Mail, Tin nhắn, Safari và bản sao lưu Time Machine. Nói cách khác: <b>chọn app dọn máy cũng là chọn ai được nhìn vào máy mình</b>. Vì vậy câu hỏi \"app này có gửi gì đi không\" rất đáng hỏi.</p>

<p>Từ bản 0.5.0 có thêm một quyền tuỳ chọn: <b>Trợ năng</b> (Accessibility), chỉ dành cho Mintangle (xếp cửa sổ). Mintangle tắt sẵn, bạn không bật thì Tidymint không bao giờ hỏi quyền này. Bật lên, app chỉ dùng quyền để dời và đổi cỡ cửa sổ, không đọc nội dung, không ghi phím gõ.</p>
<p>Từ bản 0.6.0, <b>Mintbar</b> (menu bar gọn) cũng tắt sẵn. Trên macOS 27, khi bạn bật, Mintbar xin quyền <b>Trợ năng</b> để biết app nào có icon trên menu bar và mở icon bạn chọn trong nhóm (có thể bấm chuột hộ vào icon đó rồi đưa con trỏ về chỗ cũ), và quyền <b>Ghi màn hình</b> để chụp hình icon menu bar của các app trong nhóm. Chỉ chụp đúng ô của icon đó, hình lưu trên máy và bị xoá khi app rời nhóm hoặc khi bạn tắt Mintbar. Trên macOS 14 đến 26, Mintbar không cần quyền nào.</p>
<p><b>Mintclip</b> (lịch sử copy) cũng tắt sẵn. Khi bạn bật, Mintclip đọc những gì bạn copy và lưu trên máy. macOS hỏi quyền dán từ app khác, và muốn bấm là dán thẳng thì cần thêm quyền <b>Trợ năng</b>. Trình quản lý mật khẩu và app bạn chọn được bỏ qua.</p>
<h2 id="chay-tren-may">Tidymint làm việc thế nào: mọi thứ chạy ngay trên máy bạn</h2>
<p>Hình dung Tidymint như <b>người thợ dọn nhà làm việc ngay trong nhà bạn</b>: đi từng phòng, ghi lại thứ gì to, thứ gì cũ, đưa bạn tờ danh sách. Bạn đánh dấu thứ muốn bỏ, thợ mang ra Thùng rác. Thợ không chụp ảnh đồ đạc gửi về công ty, và không mang món đồ nào về.</p>
<ol class="steps">
<li><b>Quét:</b> Tidymint đọc <b>tên, kích thước, ngày</b> của các tệp trong những thư mục nó biết là hay đầy. Việc tính toán dùng chính bộ xử lý của máy bạn, không cần internet.</li>
<li><b>Tìm file trùng:</b> app so nội dung từng file bằng một phép tính ra \"dấu vân tay\" của file, cũng ngay trên máy. Ảnh thu nhỏ do macOS tạo sẵn.</li>
<li><b>Dọn:</b> thứ bạn chọn được chuyển vào <b>Thùng rác</b> của macOS. Không có gì bị gửi lên mạng, cũng không có gì bị xoá thẳng. Đổi ý thì bấm Hoàn tác.</li>
</ol>
<p>Hai tính năng thêm ở bản 0.5.2 đọc thêm một chút, vẫn chỉ trên máy bạn:</p>
<ul>
<li><b>Gợi ý khi bỏ app vào Thùng rác</b> (tắt sẵn): khi bạn bật, Tidymint theo dõi thư mục Thùng rác trong lúc app đang chạy. Có app rơi vào đó thì Tidymint tìm trong Library các thư mục mang mã định danh của app ấy. Thông báo chỉ hiện tên app và nằm trên máy bạn. Không tick sẵn, không chuyển, không gửi đi đâu.</li>
<li><b>Thư viện dự án cũ:</b> Tidymint đọc tên và ngày của tệp trong các thư mục dự án bạn khai ở Cài đặt, cùng thư mục bản sao làm việc của Codex và Cursor trong thư mục cá nhân, và hỏi macOS xem chương trình đang chạy làm việc ở thư mục nào, để dự án đang dùng được giữ nguyên.</li>
</ul>
<p>Tidymint <b>không có tài khoản</b> và <b>không quảng cáo</b>. Không máy chủ nào nhận file hay tên file của bạn.</p>

<h2 id="khi-nao-len-mang">Lúc nào Tidymint kết nối mạng</h2>
<p>Chỉ có các trường hợp dưới đây, và bạn biết rõ từng cái:</p>
<div class="tbl sends"><table>
<tr><th>Khi nào</th><th>Tidymint làm gì</th><th>Gửi đi thông tin gì</th></tr>
<tr><td>Kiểm tra bản mới</td><td>Hỏi update.tidymint.app số phiên bản mới nhất (dự phòng: tidymint.app, GitHub). Việc kiểm tự chạy, không có nút tắt. Số liệu sử dụng chỉ đi kèm, mỗi ngày một lần, khi bạn đồng ý: từ 1.0.3, Tidymint hỏi một lần ở Dọn ngay, đổi được trong Cài đặt › Cập nhật và thông tin › Chia sẻ số liệu sử dụng. Chưa đồng ý thì app chỉ hỏi tidymint.app (hoặc GitHub, nếu web không trả lời) số bản mới nhất, không đếm gì. Yêu cầu gửi tới máy chủ của Tidymint được lưu kèm địa chỉ IP trong tối đa ba tháng. Mã nguồn phần nhận công khai trong kho</td><td>Phiên bản app và macOS, quốc gia, ngôn ngữ, app cài được bao lâu, công cụ nào đang bật, có mở cùng máy không, có hiện trên menu bar không, có phải lần gửi đầu không, có phải app tự gửi theo giờ không, số lần dùng (từng kiểu dọn, gỡ app, Hoàn tác, Đổ Thùng rác), màn giới thiệu công cụ Mint đã hiện chưa và bật được mấy công cụ từ đó, trang nào trong app được mở, công cụ nào được dùng, cửa sổ Plus có hiện không và có bấm link xem các gói không, lượt quét nào chạy xong, lượng rác quét thấy (chia ba mức), số phút dùng cửa sổ, số mục không dọn được, từ 1.0.2 kèm lý do (macOS không cho phép, nằm ngoài vùng an toàn, file đã mất, hoặc lý do khác), và số lần Finder báo lỗi (đếm theo ngày trên lịch của máy, từ 1.0.1), dung lượng đã dọn, đã cấp quyền Truy cập toàn bộ ổ đĩa, Trợ năng, Ghi màn hình chưa, chủ đề màu, có tự cài bản mới khi thoát không, chip Apple hay Intel, bản miễn phí, dùng thử hay đã mua, và một số ngẫu nhiên của bản cài. Không có tệp, tên tệp hay thứ bạn gõ</td></tr>
<tr><td>Bạn trả lời "Tidymint có giúp ích cho bạn không?" ở trang Dọn ngay</td><td>Gửi câu trả lời (hữu ích, bình thường, chưa hữu ích), lý do bạn tick và dòng bạn gõ thêm nếu có</td><td>Những thứ đó, cùng phiên bản app, ngôn ngữ và công cụ đang bật. Không email, không đời máy. Hỏi tối đa hai lần</td></tr>
<tr><td>Bạn bấm Gửi trong mục Liên hệ</td><td>Gửi góp ý cho người làm app, lưu trong một Google Sheet riêng</td><td>Email và nội dung bạn tự gõ. Nếu bạn tick ô kèm thông tin máy: phiên bản app, phiên bản macOS, đời máy</td></tr>
<tr><td>Bạn đăng ký nhận bản tin</td><td>Ghi lại đăng ký của bạn</td><td>Email và câu đồng ý bạn đã bấm. Không ô nào tick sẵn</td></tr>
<tr><td>Bạn dùng thử hoặc dùng key Plus</td><td>Kiểm quyền dùng Plus với máy chủ của Tidymint, lúc bạn bấm và định kỳ sau đó</td><td>Key nếu có và mã máy. Polar kiểm key. Ngày dùng thử giữ không thời hạn, danh sách máy giữ tới khi bạn gỡ. Mã thêm máy gửi tới email qua Resend, lưu ở Mỹ 30 ngày.</td></tr>
<tr><td>Bạn mua Plus</td><td>Mở trang thanh toán của Polar trong trình duyệt. Polar xử lý thanh toán</td><td>Tidymint thấy thông tin đơn hàng như email, tên, địa chỉ và món bạn mua, không thấy đủ số thẻ. Dùng để hỗ trợ và thống kê.</td></tr>
<tr><td>Bạn bật đồng bộ iCloud của Plus (tắt sẵn)</td><td>Ghi cài đặt, hoặc lịch sử Mintclip, vào iCloud Drive của bạn</td><td>Dữ liệu đó đi tới iCloud của bạn, không qua máy chủ của Tidymint</td></tr>
<tr><td>Bạn bấm một đường link hay nút Tải về</td><td>Mở trình duyệt tới trang web, GitHub, mạng xã hội</td><td>Như mọi lần bạn tự mở web. Nút Tải về kèm số phiên bản đang dùng</td></tr>
</table></div>
<p>Ngoài các trường hợp trên, Tidymint không tự kết nối đi đâu. Script hay Phím tắt bạn tự thêm vào app thì làm đúng việc bạn viết trong đó. <b>Rút mạng, tắt Wi-Fi, quét và dọn vẫn chạy bình thường.</b></p>

<h2 id="tu-kiem">Tự kiểm chứng trong 2 phút</h2>
<p>Không cần tin lời, bạn tự kiểm được:</p>
<ol class="steps">
<li><b>Tắt Wi-Fi</b> rồi mở Tidymint, bấm Quét và dọn thử. Mọi thứ chạy như lúc có mạng.</li>
<li>Mở <b>Giám sát hoạt động</b> (Activity Monitor), chọn thẻ <b>Mạng</b> (Network). Danh sách hiện từng app kèm lượng dữ liệu đã gửi đi (Sent Bytes). Dùng Tidymint một lúc rồi nhìn dòng Tidymint: con số gần như không đổi.</li>
<li><b>Đọc mã nguồn</b>: mã phần dọn dẹp của Tidymint công khai trên <a href=\"https://github.com/HaiTrung-Workspace/tidymint\">GitHub</a>, giấy phép MIT. Bạn không đọc code cũng không sao: ai rành đọc được, và có chuyện gì thì cộng đồng sẽ thấy.</li>
<li><b>Thu hồi quyền bất cứ lúc nào</b>: vào Quyền riêng tư &amp; Bảo mật › Truy cập toàn bộ ổ đĩa, tắt Tidymint. App vẫn chạy, chỉ thấy ít thư mục hơn.</li>
</ol>
<p><b>Từ bản 1.0.0, Tidymint được Apple công chứng</b>: Apple quét app tìm mã độc trước khi phát hành. Công chứng không phải kiểm toán quyền riêng tư.</p>

<h2 id="web">Còn trang web tidymint.app thì sao?</h2>
<p>Nói rõ cho minh bạch: <b>trang web</b> dùng Google Analytics để đếm lượt xem, và <b>chỉ khi bạn bấm Đồng ý</b> ở ô cookie. Bấm Từ chối thì không lưu cookie đo lường.</p>
<p>Bản crack của các app dọn máy trả phí là đường lây mã độc đánh cắp mật khẩu khá phổ biến. Đọc thêm ở bài <a href=\"{HOME}cleanmymac-mien-phi/\">CleanMyMac miễn phí: cách thay bản crack hợp pháp</a>.</p>
""",
  faq=[("Tidymint có đọc nội dung file của tôi không?", "Khi dọn, phần lớn chỉ đọc tên, kích thước, ngày. Hai chỗ đọc nội dung: tìm file trùng (so nội dung để biết hai file giống hệt nhau) và kiểm script trong thư mục dự án bạn tự khai. Các công cụ Mint đọc nội dung để làm việc bạn giao: Mintclip đọc thứ bạn copy và chữ trong ảnh, Mintdrop đọc file để xem trước hay đổi định dạng, Mintsort đọc ảnh và PDF nếu bạn bật. Việc đọc đều diễn ra trên máy."),
       ("Có bắt buộc cấp quyền Truy cập toàn bộ ổ đĩa không?", "Không. Không cấp thì Tidymint vẫn chạy, chỉ thấy ít thư mục hơn nên tìm được ít dung lượng hơn. Bạn bật, tắt quyền này lúc nào cũng được trong Cài đặt hệ thống."),
       ("Gỡ Tidymint thì còn lại gì?", "Trên máy còn cài đặt, lịch sử dọn và dữ liệu của các công cụ Mint bạn đã bật, trong thư mục Library của bạn. Trên máy chủ còn những gì app đã gửi theo bảng ở trên, và thông tin key nếu bạn đã dùng thử hoặc mua. Không có file hay tên file."),
       ("Vì sao miễn phí mà không bán dữ liệu?", "Dọn dẹp miễn phí, còn Tidymint Plus là phần trả tiền. Tidymint không có quảng cáo và không bán dữ liệu. Mã phần dọn dẹp công khai để ai cũng kiểm được.")],
  sources=[("Apple: Thay đổi cài đặt Quyền riêng tư & Bảo mật trên máy Mac (Truy cập toàn bộ ổ đĩa)", "https://support.apple.com/vi-vn/guide/mac-help/mchl211c911f/mac"),
           ("Apple: Xem hoạt động mạng trong Giám sát hoạt động", "https://support.apple.com/vi-vn/guide/activity-monitor/actmntr1006/mac"),
           ("Mã nguồn Tidymint trên GitHub (giấy phép MIT)", "https://github.com/HaiTrung-Workspace/tidymint")],
  related=[("Cài Tidymint trên Mac: từng bước có ảnh", "{HOME}cai-dat/"), ("CleanMyMac miễn phí? Cách thay bản crack hợp pháp", "{HOME}cleanmymac-mien-phi/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="tidymint-privacy",
))

GUIDES.append(dict(
  lang="en", slug="tidymint-privacy", topic="start", date="2026-12-14", read="6 min read",
  title="Does Tidymint Send Your Data Anywhere? | Tidymint",
  desc="A Mac cleaner can read your whole disk. Tidymint scans and cleans offline, with no account. See what the app sends, when, and what Plus needs to know.",
  crumb="Privacy",
  h1="What Does Tidymint Do With Your Data? Your Files Stay on Your Mac",
  tldr="Tidymint scans and cleans <b>right on your Mac</b>, like a cleaner who works inside your home and takes none of your things. There is no account and there are no ads, and <b>scanning and cleaning work with Wi-Fi off</b>. Tidymint never receives your files, their names or what is in them. The app goes online to <b>check for a new version</b> (with a few usage statistics if you say yes), when <b>you send feedback</b>, and when you use <b>Tidymint Plus</b>: the trial, a key, iCloud sync. The cleaning code is public, so anyone can check.",
  toc=[("why-access","Why a cleaner needs to read your whole disk"),("on-your-mac","How Tidymint works"),
       ("when-online","When Tidymint goes online"),("check-yourself","Check it yourself in 2 minutes"),
       ("website","What about the tidymint.app website?"),("faq","FAQ")],
  body="""
<h2 id="why-access">Why a cleaner needs to read your whole disk</h2>
<p>To find what is taking up space, a cleaner has to look inside folders macOS keeps hidden: caches, logs, and data from Chrome, Slack or Mail. macOS locks these folders until you grant <b>Full Disk Access</b> in <b>System Settings › Privacy &amp; Security</b>.</p>
<p>Apple describes this permission as letting an app <b>access all files on your computer</b>, including data from Mail, Messages and Safari, and Time Machine backups. In other words, <b>choosing a cleaner means choosing who gets to look inside your Mac</b>. So \"does this app send anything out?\" is exactly the right question to ask.</p>

<p>From 0.5.0 there is one more optional permission: <b>Accessibility</b>, used only by Mintangle (window tiling). Mintangle is off by default, and Tidymint never asks for this permission unless you turn it on. When on, the app uses it only to move and resize windows. It does not read their content or record your keystrokes.</p>
<p>From 0.6.0, <b>Mintbar</b> (tidy menu bar) is off by default too. On macOS 27, when you turn it on, Mintbar asks for <b>Accessibility</b>, to see which apps have a menu bar icon and to open the one you pick from a group (it may click that icon for you, then puts the pointer back), and for <b>Screen Recording</b>, to take a picture of the menu bar icon of each app in a group. Only that icon's own slot is captured; the pictures stay on your Mac and are deleted when the app leaves the group or when you turn Mintbar off. On macOS 14 to 26, Mintbar needs no permission.</p>
<p><b>Mintclip</b> (clipboard history) is off by default too. When you turn it on, Mintclip reads what you copy and keeps it on your Mac. macOS asks to allow pasting from other apps, and pasting straight in with a click also needs <b>Accessibility</b>. Password managers and the apps you choose are skipped.</p>
<h2 id="on-your-mac">How Tidymint works: everything happens on your Mac</h2>
<p>Think of Tidymint as <b>a cleaner working inside your home</b>: it walks through each room, notes what is big or old, and hands you a list. You mark what to throw out, and it carries those things to the Trash. It doesn't photograph your belongings for head office, and it takes none of your things.</p>
<ol class="steps">
<li><b>Scan:</b> Tidymint reads the <b>name, size and date</b> of files in the folders that usually fill up. The work runs on your Mac's own processor, with no internet needed.</li>
<li><b>Find duplicates:</b> the app compares file contents by computing a \"fingerprint\" for each file, also on your Mac. Thumbnails come from macOS itself.</li>
<li><b>Clean:</b> whatever you select moves to the macOS <b>Trash</b>. Nothing is uploaded, and nothing is deleted outright. Changed your mind? Click Undo.</li>
</ol>
<p>Two features added in 0.5.2 read a little more, still only on your Mac:</p>
<ul>
<li><b>Hint when an app goes to the Trash</b> (off by default): when you turn it on, Tidymint watches the Trash folder while it is running. When an app lands there, it looks in your Library for folders named after that app's identifier. The notification shows the app's name and stays on your Mac. Nothing is ticked, moved or sent anywhere.</li>
<li><b>Old project libraries:</b> Tidymint reads file names and dates inside the project folders you set in Settings, plus the working-copy folders of Codex and Cursor in your home folder, and asks macOS which folders running programs are working in, so a project in use is left alone.</li>
</ul>
<p>Tidymint has <b>no account</b> and <b>no ads</b>. No server receives your files or their names.</p>

<h2 id="when-online">When Tidymint goes online</h2>
<p>Only in these cases, and you know about each one:</p>
<div class="tbl sends"><table>
<tr><th>When</th><th>What Tidymint does</th><th>What it sends</th></tr>
<tr><td>Checking for updates</td><td>Asks update.tidymint.app for the latest version number (backup: tidymint.app, GitHub). The check runs by itself and has no off switch. Usage statistics go with it, once a day, only if you say yes: from 1.0.3, Tidymint asks once on Clean Now, and Settings › Updates and about › Share usage data changes your answer. Until you say yes, the app asks only tidymint.app (or GitHub, if the website does not answer) for the latest version number, and counts nothing. Requests to our servers are kept with their IP address for up to three months. The code that receives it is public in the repository</td><td>App version and macOS version, country, language, how long ago the app was installed, which tools are switched on, whether it opens at login, whether it shows in the menu bar, whether this is the first report, whether it was sent on a timer, how often they were used (each kind of clean, uninstalls, Undo, Empty Trash), whether the Mint tools introduction was shown and how many tools were switched on from it, which pages of the app were opened, which tools were used, whether the Plus window was shown and a link to the plans was clicked, which scans finished, how much junk a scan found (as one of three sizes), minutes the window was in use, items a clean could not move, from 1.0.2 with the reason (macOS refused, outside the safe area, already gone, or another reason), and Finder steps that failed (counted per day by the Mac's own calendar, from 1.0.1), how much was cleaned, whether Full Disk Access, Accessibility and Screen Recording are on, the color theme, whether updates install on quit, whether the Mac has an Apple or Intel chip, whether the copy is free, on trial or paid, and a random number for this copy of the app. Never files, file names or anything you type</td></tr>
<tr><td>You answer "Is Tidymint helping you?" on Clean Now</td><td>Sends your answer (helpful, okay, not yet), the reasons you tick and the optional line you type</td><td>Those, plus app version, language and which tools are switched on. No email, no Mac model. Asked at most twice</td></tr>
<tr><td>You click Send in Contact</td><td>Sends your feedback to the developer, who keeps it in a private Google Sheet</td><td>The email and message you typed. If you tick the box: app version, macOS version and Mac model</td></tr>
<tr><td>You sign up for the newsletter</td><td>Records your sign-up</td><td>Your email and the consent text you clicked. Nothing is pre-ticked</td></tr>
<tr><td>You use the trial or a Plus key</td><td>Checks your right to use Plus with our server, when you click and from time to time after that</td><td>Your key, if any, and a code for your Mac. Polar checks the key. The trial date is kept with no time limit, the list of Macs until you remove them. Codes to add a Mac are emailed through Resend and stored in the US for 30 days.</td></tr>
<tr><td>You buy Plus</td><td>Opens Polar's checkout in your browser. Polar handles the payment</td><td>Tidymint sees order details such as email, name, address and what you bought, never your full card number. Used for support and statistics.</td></tr>
<tr><td>You turn on iCloud sync in Plus (off by default)</td><td>Writes your settings, or your Mintclip history, to your iCloud Drive</td><td>That data goes to your own iCloud, not through Tidymint's servers</td></tr>
<tr><td>You click a link or the Download button</td><td>Opens the website, GitHub or social pages in your browser</td><td>The same as opening any website yourself. The Download button adds the version you are using</td></tr>
</table></div>
<p>Beyond these, Tidymint doesn't connect anywhere by itself. A script or Shortcut you add to the app does what you wrote in it. <b>Unplug, turn off Wi-Fi, and scanning and cleaning still work.</b></p>

<h2 id="check-yourself">Check it yourself in 2 minutes</h2>
<p>You don't have to take our word for it:</p>
<ol class="steps">
<li><b>Turn off Wi-Fi</b>, open Tidymint, then scan and clean something. It all works the same.</li>
<li>Open <b>Activity Monitor</b> and choose the <b>Network</b> tab. It lists each app with the data it has sent (Sent Bytes). Use Tidymint for a while and look at its row: the number barely moves.</li>
<li><b>Read the code</b>: the source of Tidymint's cleaning core is public on <a href=\"https://github.com/HaiTrung-Workspace/tidymint\">GitHub</a> under the MIT license. You don't need to read code yourself: people who can, do, and anything odd would be visible.</li>
<li><b>Revoke access any time</b>: go to Privacy &amp; Security › Full Disk Access and turn Tidymint off. The app still runs; it just sees fewer folders.</li>
</ol>
<p><b>From 1.0.0 Tidymint is notarized by Apple</b>, which scans it for malware before release. Notarization is not a privacy audit.</p>

<h2 id="website">What about the tidymint.app website?</h2>
<p>To be fully transparent: <b>the website</b> uses Google Analytics to count visits, <b>only if you click Accept</b> on the cookie banner. Click Decline and no analytics cookies are stored.</p>
<p>Cracked copies of paid cleaners are a known way password-stealing malware spreads. More on that in <a href=\"{HOME}cleanmymac-alternative/\">Free CleanMyMac alternatives</a>.</p>
""",
  faq=[("Does Tidymint read the contents of my files?", "When cleaning, mostly it reads only names, sizes and dates. It reads contents in two places: finding duplicates (to confirm two files are identical) and checking scripts in project folders you add yourself. The Mint tools read contents to do what you ask: Mintclip what you copy and text in images, Mintdrop a file to preview or convert it, Mintsort images and PDFs if you turn that on. All of that reading happens on your Mac."),
       ("Do I have to grant Full Disk Access?", "No. Without it Tidymint still runs, it just sees fewer folders, so it finds less space. You can turn the permission on or off at any time in System Settings."),
       ("What's left after I uninstall Tidymint?", "On your Mac: its settings, cleaning history and the data of the Mint tools you turned on, in your Library folder. On our servers: what the app sent, as in the table above, and key details if you started a trial or bought. Never files or their names."),
       ("It's free. Is my data the product?", "No. Cleaning is free and Tidymint Plus is the paid part. Tidymint has no ads and does not sell your data. The cleaning code is public, so anyone can check.")],
  sources=[("Apple: Change Privacy & Security settings on Mac (Full Disk Access)", "https://support.apple.com/guide/mac-help/mchl211c911f/mac"),
           ("Apple: View network activity in Activity Monitor", "https://support.apple.com/guide/activity-monitor/actmntr1006/mac"),
           ("Tidymint source code on GitHub (MIT license)", "https://github.com/HaiTrung-Workspace/tidymint")],
  related=[("Install Tidymint on Mac, step by step", "{HOME}install/"), ("Free CleanMyMac alternative", "{HOME}cleanmymac-alternative/"), ("Tidymint home", "{HOME}")],
  alt="quyen-rieng-tu-tidymint",
))

GUIDES.append(dict(
  lang="vi", slug="an-toan", topic="start", date="2026-11-22", read="7 phút đọc",
  title="Tidymint có an toàn không? Bằng chứng và cách tự kiểm",
  desc="Tidymint dọn vào Thùng rác, file không rời máy, lõi mã nguồn mở. Xem ai đã kiểm, mỗi bản mới qua bước nào, và cách bạn tự kiểm tra.",
  crumb="An toàn và minh bạch",
  h1="Tidymint có an toàn không? Đây là bằng chứng, và cách bạn tự kiểm",
  tldr="App dọn máy được đọc cả ổ đĩa, nên bạn cần biết nó làm gì. Bài này gom đủ: <b>5 lời hứa</b> kèm cách tự kiểm, <b>ai đã kiểm Tidymint</b> (trên VirusTotal, 66 phần mềm diệt virus cùng quét, không phần mềm nào báo vấn đề) và <b>các bước mỗi bản cập nhật phải đi qua</b>. Không cần rành công nghệ, mỗi mục đều có hướng dẫn từng bước.",
  toc=[("loi-hua", "5 lời hứa của Tidymint, và cách kiểm tra"), ("ai-da-kiem", "Những ai đã kiểm tra Tidymint"), ("quy-trinh", "Một bản mới phải qua những bước nào"), ("tu-kiem-file", "Cách bạn tự kiểm file vừa tải về"), ("khong-dung", "Những thứ Tidymint không bao giờ đụng"), ("chua-co", "Tidymint chưa có gì?"), ("nhat-ky", "Nhật ký minh bạch"), ("bao-loi", "Thấy lỗi bảo mật?"), ("faq", "Câu hỏi thường gặp")],
  body="""
<h2 id="loi-hua">5 lời hứa của Tidymint, và cách kiểm tra</h2>
<p>Không chỉ nghe lời nói, hãy nhìn vào hành động.</p>
<div class="tbl"><table>
<tr><th>Lời hứa</th><th>Tidymint làm thế nào</th><th>Bạn tự kiểm thế nào</th></tr>
<tr><td><b>Dọn nhầm vẫn lấy lại được</b></td><td>Dọn không xoá thẳng thứ gì: mọi dữ liệu chỉ vào Thùng rác của macOS. Nút Hoàn tác trả lần dọn gần nhất về đúng chỗ cũ (trừ khi bạn đã xoá trong đó, tất nhiên rồi). Đổ Thùng rác, Tidymint luôn xác nhận lại trước. <b>Một ngoại lệ, tắt sẵn:</b> Tự dọn Thùng rác của Plus trọn gói. Khi bạn bật, nó tự xoá hẳn món cũ trong Thùng rác, không lấy lại được. Lúc bật, app hỏi trước nếu có món bị xoá ngay. Nó chừa món vào Thùng rác chưa đủ một ngày và món của lần dọn còn Hoàn tác được.</td><td>Dọn thử một mục nhỏ, kiểm tra Thùng rác trong Finder. Bấm Hoàn tác: mọi thứ về chỗ cũ.</td></tr>
<tr><td><b>Không đụng đồ riêng tư</b></td><td>Thư viện Ảnh, Mail, mật khẩu (Keychain), iCloud Drive và thư mục đám mây không bao giờ được đưa ra dọn. Trong Dọn theo ứng dụng, tin nhắn và đăng nhập bị khoá, Tidymint tuyệt đối không đọc hay đụng tới.</td><td>Danh sách thư mục cấm nằm công khai trong mã nguồn (biến <code>neverBase</code>). Mục bị khoá hiện biểu tượng ổ khoá trong app.</td></tr>
<tr><td><b>File không rời máy</b></td><td>Quét và dọn chạy ngay trên máy, tắt mạng vẫn chạy. App tự kiểm bản mới. Vài số liệu sử dụng chỉ đi kèm, mỗi ngày một lần, khi bạn đồng ý. Dùng thử, key và đồng bộ iCloud của Plus cũng cần mạng. Góp ý chỉ đi khi bạn tự gửi.</td><td>Tắt Wi-Fi rồi quét thử. Chi tiết và cách xem lưu lượng mạng: <a href="{HOME}quyen-rieng-tu-tidymint/">Tidymint có gửi dữ liệu đi không</a>.</td></tr>
<tr><td><b>Không chạy ngầm quyền quản trị</b></td><td>Tidymint không cài tiến trình chạy ngầm với quyền cao nhất của máy. Khi gỡ app cài cho mọi tài khoản (ví dụ app từ App Store), chính macOS hỏi mật khẩu trong cửa sổ của hệ thống, Tidymint không thấy mật khẩu.</td><td>Trang đánh giá độc lập <a href="https://arewecleanyet.org/apps/tidymint/">AreWeCleanYet</a> ghi Tidymint ở mục chạy quyền cao: <b>Never</b> (không bao giờ).</td></tr>
<tr><td><b>Dọn dẹp miễn phí, lõi mã nguồn mở</b></td><td>Không tài khoản, không quảng cáo. Mã phần dọn dẹp công khai theo giấy phép MIT. Các công cụ Mint và Tidymint Plus là mã đóng.</td><td>Mã phần dọn dẹp công khai trên <a href="https://github.com/HaiTrung-Workspace/tidymint">GitHub</a>. Bạn không đọc code cũng không sao: ai rành đọc được, có gì bất thường cộng đồng sẽ thấy.</td></tr>
</table></div>

<h2 id="ai-da-kiem">Những ai đã kiểm tra Tidymint</h2>
<p>Đây là những nơi độc lập, không do Tidymint điều hành. Bấm vào để xem tận nơi.</p>
<div class="tbl"><table>
<tr><th>Nơi</th><th>Họ làm gì</th><th>Kết quả</th></tr>
<tr><td><a href="https://www.virustotal.com/gui/file/9513bbaf290815fc5970c8cd3ac75bed988201617db6815dc9993f60b19ab70d">VirusTotal</a></td><td>Dịch vụ của Google, cho hơn 60 phần mềm diệt virus cùng quét một file</td><td>File cài bản 1.0.5: <b>0/64</b>, không phần mềm nào phát hiện bất kì thứ gì gây hại cho Mac của bạn (quét 17/12/2026)</td></tr>
<tr><td><a href="https://arewecleanyet.org/apps/tidymint/">AreWeCleanYet</a></td><td>Trang độc lập chấm các app dọn dẹp theo từng tiêu chí</td><td>Chạy quyền cao: Never. Mã công khai: Yes</td></tr>
<tr><td><a href="https://support.apple.com/vi-vn/102445">Apple công chứng</a></td><td>Apple quét tự động tìm mã độc. Đây không phải Apple duyệt hay bảo chứng tính năng</td><td>Từ 1.0.0, app được ký Developer ID và được Apple công chứng</td></tr>
<tr><td><a href="https://github.com/jaywcjlove/awesome-mac">awesome-mac</a></td><td>Danh sách app Mac chọn lọc trên GitHub, người duyệt xem từng đề cử</td><td>Đã nhận Tidymint (26/10/2026)</td></tr>
<tr><td>Danh bạ phần mềm</td><td><a href="https://alternativeto.net/software/tidymint/about/">AlternativeTo</a>, <a href="https://www.opensourcealternatives.to/item/tidymint">Open Source Alternatives</a>, <a href="https://macnative.io/apps/tidymint">MacNative</a>, <a href="https://www.saashub.com/tidymint">SaaSHub</a>, <a href="https://openmacapps.com/apps/tidymint/">OpenMacApps</a></td><td>Đã duyệt và đăng Tidymint (26/10 tới 06/11/2026)</td></tr>
</table></div>

<h2 id="quy-trinh">Một bản Tidymint mới phải qua những bước nào</h2>
<ol class="steps">
<li><b>Không để người dùng "thử nghiệm" tính năng chưa hoàn thiện.</b></li>
<li><b>Mỗi file cài có một "dấu vân tay"</b> (mã SHA-256) ghi trên trang phát hành. File bị sửa dù chỉ một chút thì dấu vân tay đổi hẳn. So dấu vân tay của file bạn tải với dòng ghi trên trang (cách làm ở mục dưới) là biết file có đúng bản gốc không.</li>
<li><b>Quét VirusTotal</b> và đưa link kết quả lên trang phát hành (đã áp dụng từ bản 0.3.6).</li>
<li><b>Ký Developer ID và gửi Apple công chứng</b> (áp dụng từ bản 1.0.0).</li>
<li><b>Ghi chú thay đổi bằng lời dễ hiểu</b> trên trang <a href="{HOME}lich-su-cap-nhat/">Lịch sử cập nhật</a>. Nhãn của mỗi bản đã phát hành được khoá trên GitHub, không xoá hay dời được.</li>
</ol>

<h2 id="tu-kiem-file">Cách bạn tự kiểm file vừa tải về (4 bước)</h2>
<ol class="steps">
<li><b>Chỉ tải Tidymint từ duy nhất hai nguồn</b>: <a href="{HOME}">tidymint.app</a> hoặc <a href="https://github.com/HaiTrung-Workspace/tidymint/releases">trang phát hành trên GitHub</a>. Trang web khác đều không phải của chúng tôi.</li>
<li><b>So mã kiểm tra</b>: bấm <b>Cmd + Space</b>, gõ <b>Terminal</b>, nhấn Enter. Dán dòng dưới rồi nhấn Enter:<br><code>shasum -a 256 ~/Downloads/Tidymint.zip</code><br>Máy in ra một dãy 64 ký tự. So với dòng <b>SHA-256</b> trên trang phát hành: khớp từng ký tự là file không bị ai sửa.</li>
<li><b>Xem kết quả quét virus</b>: mở link VirusTotal trên trang phát hành, hoặc tự kéo file vào <a href="https://www.virustotal.com/">virustotal.com</a> để tự kiểm chứng.</li>
<li><b>Kiểm chữ ký Apple</b>: kéo app vào Ứng dụng, dán dòng dưới vào Terminal rồi nhấn Enter:<br><code>spctl -a -vv /Applications/Tidymint.app</code><br>Kết quả cần có <b>accepted</b> và <b>Notarized Developer ID</b>.</li>
</ol>

<h2 id="khong-dung">Những thứ Tidymint không bao giờ đụng, đọc thẳng từ code</h2>
{SAFETY_RULES}

<h2 id="chua-co">Tidymint chưa có gì?</h2>
<ul>
<li><b>Tidymint do một người làm.</b> Email báo lỗi được trả lời trong 24 giờ.</li>
<li><b>Hoàn tác có giới hạn.</b> Chỉ trả lần dọn gần nhất, và chỉ khi đồ còn trong Thùng rác. Đã đổ Thùng rác thì không lấy lại được.</li>
</ul>

<h2 id="nhat-ky">Nhật ký minh bạch</h2>
<p>Mỗi bước làm Tidymint đáng tin hơn đều được ghi ở đây, mới nhất trên cùng.</p>
<ul>
<li><b>17/12/2026</b>: Phát hành 1.0.5, VirusTotal quét 0/64. Ký Developer ID, được Apple công chứng, build trên máy của nhà phát triển.</li>
<li><b>14/12/2026</b>: Phát hành 1.0.4, VirusTotal quét 0/66. Ký Developer ID, được Apple công chứng, build trên máy của nhà phát triển.</li>
<li><b>14/12/2026</b>: Phát hành 1.0.3, VirusTotal quét 0/65. Ký Developer ID, được Apple công chứng, build trên máy của nhà phát triển.</li>
<li><b>11/12/2026</b>: Phát hành 1.0.2, VirusTotal quét 0/65. Ký Developer ID, được Apple công chứng, build trên máy của nhà phát triển.</li>
<li><b>05/12/2026</b>: Phát hành 1.0.1, VirusTotal quét 0/66. Thêm cập nhật một chạm: trước khi thay app, Tidymint kiểm chữ ký Developer ID và công chứng Apple của file tải về. Ký Developer ID, được Apple công chứng, build trên máy của nhà phát triển.</li>
<li><b>22/11/2026</b>: Phát hành 1.0.0, VirusTotal quét 0/66. Đây là bản đầu tiên ký Developer ID và được Apple công chứng. Build trên máy của nhà phát triển.</li>
<li><b>15/11/2026</b>: Phát hành 0.6.0, VirusTotal quét 0/66. Thêm Mintbar (gom icon menu bar vào nhóm, tắt sẵn), diện mạo mới và phím chuyển trang. Trước khi phát hành, phần thay đổi được rà theo 7 nhóm, mỗi nhóm kiểm hai lượt độc lập: 17 điểm được nêu, 10 điểm sửa ngay trong bản này (trong đó có Hoàn tác xoá sổ ghi cả khi một mục chưa trả về được), các điểm còn lại để bản sau.</li>
<li><b>15/11/2026</b>: Mã các công cụ Mint (Mintangle, Mintdrop, Mintbar) không còn nằm trong kho công khai, kể cả trong lịch sử các bản 0.5.0 đến 0.5.2. Lõi dọn dẹp vẫn mở. App và file tải của các phiên bản không đổi, mã SHA-256 giữ nguyên. Mã commit của các bản này trong kho thay đổi do việc gỡ.</li>
<li><b>12/11/2026</b>: Gỡ mã một tính năng chưa phát hành khỏi kho công khai. Phần mã của tính năng sắp xếp thư mục được gỡ khỏi kho mã, kể cả trong lịch sử các bản 0.3.6 đến 0.5.2. Tính năng này luôn bị ẩn trong mọi bản đã phát hành, nên app và file tải của các phiên bản không đổi, mã SHA-256 giữ nguyên. Mã commit của các bản này trong kho thay đổi do việc gỡ.</li>
<li><b>10/11/2026</b>: Phát hành 0.5.2, VirusTotal quét 0/66. Thêm mô hình AI chạy trên máy vào Dọn theo ứng dụng, thư viện của dự án bỏ yên vào Dọn ngay, và gợi ý (tắt sẵn) khi kéo app vào Thùng rác. Trước khi phát hành, phần thay đổi được rà theo 7 nhóm, mỗi nhóm kiểm độc lập: 39 điểm được nêu, 28 điểm sửa ngay trong bản này (trong đó có lỗi Gỡ app tick sẵn thư mục của app khác có mã gần giống, và Hoàn tác thiếu mục khi thư mục cha và con cùng được dọn), các điểm nhỏ còn lại để bản sau. Dựng trên máy của GitHub, tự quét VirusTotal và tự cập nhật Homebrew trong quy trình phát hành.</li>
<li><b>06/11/2026</b>: Phát hành 0.5.1, VirusTotal quét 0/66. Bản vá 2 lỗi hiển thị (nút Chọn mọi bản thừa ở File trùng, Thùng rác trống vẫn báo vài KB); phần thay đổi được kiểm độc lập trước khi phát hành, lỗi duy nhất tìm thấy nằm ở chế độ chụp ảnh minh hoạ và đã sửa. Dựng trên máy của GitHub, tự quét VirusTotal và tự cập nhật Homebrew trong quy trình phát hành.</li>
<li><b>06/11/2026</b>: Phát hành 0.5.0, VirusTotal quét 0/67. Bản này được rà code theo 7 nhóm file trước khi khoá, rồi kiểm độc lập lại từng mục (34 mục báo, không mục nào bị bác; sửa 13 mục mức cao và vừa, các mục nhẹ còn lại để bản sau). Dựng trên máy của GitHub và tự quét VirusTotal trong quy trình phát hành. Mintangle cần quyền Trợ năng, chỉ khi bạn tự bật; chi tiết trong Chính sách quyền riêng tư. Thêm một lớp chặn: Bản đồ ổ đĩa luôn từ chối chuyển vào Thùng rác các thư mục chuẩn của máy (như Library, Documents) và gốc iCloud Drive.</li>
<li><b>05/11/2026</b>: Phát hành 0.4.0, VirusTotal quét 0/65. Bản này được rà mã độc lập trước khi khoá (tìm 9 lỗi, sửa 7 lỗi mức vừa và nhẹ, không lỗi nào phạm lời hứa của app). Máy build của GitHub quá tải nên bản này được build trên máy của nhà phát triển, từ đúng nhãn v0.4.0 trong kho mã, rồi tải lên VirusTotal để quét trước khi công khai. Sửa lỗi có từ bản trước: trang Thùng rác có thể đếm cả một thư mục trên ổ rời mà Finder không coi là Thùng rác.</li>
<li><b>04/11/2026</b>: Phát hành 0.3.8, VirusTotal quét 0/66. Bản này được rà mã độc lập trước khi khoá (ba lượt, tìm và sửa 5 lỗi mức vừa và nhẹ ở lượt cuối), dựng trên máy của GitHub và tự quét VirusTotal trong quy trình phát hành. Sửa lỗi có từ bản trước: file đã Bỏ qua ở Gỡ app và File trùng vẫn có thể bị đưa vào Thùng rác.</li>
<li><b>03/11/2026</b>: Phát hành 0.3.7, VirusTotal quét 0/65. Bản này sửa một lỗi có từ 0.3.6: mục Telegram trong Dọn theo ứng dụng có thể liệt kê lẫn vài file cơ sở dữ liệu của chính Telegram (không có đuôi file) cùng ảnh, video. Không file nào được chọn sẵn và mọi thứ chỉ vào Thùng rác nên vẫn hoàn tác được; 0.3.7 chặn hẳn.</li>
<li><b>01/11/2026</b>: VirusTotal quét bản 0.3.6, 0/66. Thêm chính sách bảo mật, nút báo lỗi kín trên GitHub, tệp security.txt. SaaSHub duyệt Tidymint. AreWeCleanYet có trang đánh giá Tidymint.</li>
<li><b>31/10/2026</b>: Open Source Alternatives duyệt Tidymint.</li>
<li><b>30/10/2026</b>: Phát hành 0.3.6, bản đầu tiên do máy GitHub dựng từ mã công khai. Khoá nhánh chính và nhãn phiên bản trên GitHub. MacNative duyệt Tidymint.</li>
<li><b>26/10/2026</b>: awesome-mac nhận Tidymint. AlternativeTo đăng Tidymint.</li>
</ul>

<h2 id="bao-loi">Thấy lỗi bảo mật? Báo cho chúng tôi</h2>
<p>Gửi email tới <b>hello@tidymint.app</b> (tiêu đề "Security"), hoặc bấm <b>Report a vulnerability</b> trong thẻ Security của <a href="https://github.com/HaiTrung-Workspace/tidymint/security">kho GitHub</a>. Bạn sẽ nhận phản hồi trong 24 giờ.</p>
""",
  faq=[("Dọn dẹp miễn phí thì kiếm tiền từ đâu?", "Tidymint không bán dữ liệu và không chạy quảng cáo. Phần trả tiền là Tidymint Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. Ngoài ra có tiền ủng hộ tự nguyện qua GitHub Sponsors. Dọn dẹp vẫn miễn phí."),
       ("Phần mềm diệt virus trên máy tôi báo Tidymint thì sao?", "Hãy gửi email cho chúng tôi kèm tên phần mềm và ảnh chụp thông báo. Bạn cũng có thể so mã SHA-256 và xem kết quả VirusTotal như hướng dẫn ở trên để biết file có đúng là bản chính thức không."),
       ("Vì sao macOS báo không thể xác minh nhà phát triển?", "Bản 0.6.0 trở về trước chưa được công chứng. Hãy tải bản mới nhất. Bản mới vẫn báo như vậy thì đừng mở: tải lại từ tidymint.app và làm mục Cách bạn tự kiểm file vừa tải về."),
       ("Tidymint có đọc nội dung file của tôi không?", "Khi dọn, phần lớn chỉ đọc tên, kích thước, ngày. Nội dung chỉ được đọc khi tìm file trùng và khi kiểm script trong thư mục dự án bạn tự khai. Các công cụ Mint đọc nội dung khi làm việc bạn giao, ví dụ tìm chữ trong ảnh hay đổi định dạng. Việc đọc đều diễn ra trên máy."),
       ("Mintangle xin quyền Trợ năng để làm gì?", "Để dời và đổi cỡ cửa sổ khi bạn bấm phím tắt hoặc kéo cửa sổ vào mép màn hình. Mintangle tắt sẵn, chỉ khi bạn bật thì macOS mới hỏi quyền. Tidymint không đọc nội dung cửa sổ, không ghi phím bạn gõ. Vị trí và cỡ cửa sổ không rời máy. Tắt Mintangle, hoặc tắt Tidymint trong Quyền riêng tư & Bảo mật › Trợ năng, lúc nào cũng được."),
       ("Mintbar xin quyền Trợ năng và Ghi màn hình để làm gì?", "Chỉ trên macOS 27, và chỉ khi bạn bật Mintbar. Trợ năng để biết app nào có icon trên menu bar và mở icon bạn chọn trong nhóm. Ghi màn hình để chụp đúng ô icon menu bar của các app trong nhóm; hình lưu trên máy, bị xoá khi app rời nhóm hoặc khi bạn tắt Mintbar. Hình icon không rời máy.")],
  sources=[("VirusTotal: kết quả quét Tidymint.zip 1.0.5", "https://www.virustotal.com/gui/file/9513bbaf290815fc5970c8cd3ac75bed988201617db6815dc9993f60b19ab70d"),
           ("AreWeCleanYet: trang đánh giá Tidymint", "https://arewecleanyet.org/apps/tidymint/"),
           ("Chính sách bảo mật của Tidymint (SECURITY.md)", "https://github.com/HaiTrung-Workspace/tidymint/security/policy"),
           ("Apple: Mở app an toàn trên máy Mac", "https://support.apple.com/vi-vn/102445"),
           ("Mã nguồn Tidymint trên GitHub (giấy phép MIT)", "https://github.com/HaiTrung-Workspace/tidymint")],
  related=[("Tidymint có gửi dữ liệu của bạn đi không?", "{HOME}quyen-rieng-tu-tidymint/"), ("Cài Tidymint trên Mac: từng bước có ảnh", "{HOME}cai-dat/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="safety",
))

GUIDES.append(dict(
  lang="en", slug="safety", topic="start", date="2026-11-22", read="6 min read",
  title="Is Tidymint safe? The evidence, and how to check it",
  desc="Tidymint cleans into the Trash, files stay on your Mac, and the cleaning code is public. See who has checked it, what every update goes through, and how to verify it.",
  crumb="Safety and transparency",
  h1="Is Tidymint safe? Here is the evidence, and how you can check it yourself",
  tldr="A Mac cleaner can read your whole disk, so you should know what it does. This page has it all: <b>5 promises</b> with a way to check each one, <b>who has checked Tidymint</b> (on VirusTotal, 66 antivirus engines scanned it and none found a problem) and <b>the steps every update goes through</b>. No technical knowledge needed: each part walks you through it.",
  toc=[("promises", "Tidymint's 5 promises, and how to check them"), ("checked-by", "Who has checked Tidymint"), ("release-steps", "What every new version goes through"), ("verify-download", "How to check the file you downloaded"), ("never", "What Tidymint never touches, read from the code"), ("not-yet", "What Tidymint doesn't have yet"), ("log", "Transparency log"), ("report", "Found a security issue?"), ("faq", "FAQ")],
  body="""
<h2 id="promises">Tidymint's 5 promises, and how to check them</h2>
<p>Don't just listen to what we say. Look at what we do.</p>
<div class="tbl"><table>
<tr><th>Promise</th><th>How Tidymint does it</th><th>How you can check</th></tr>
<tr><td><b>A wrong clean can be undone</b></td><td>Cleaning deletes nothing outright: everything only goes to the macOS Trash. The Undo button puts the most recent clean back where it was (unless you've already deleted it from the Trash, of course). Before emptying the Trash, Tidymint always asks you to confirm. <b>One exception, off by default:</b> Trash rules in the full Plus set. Once you turn them on, they delete old Trash items for good, with no way back. When you turn one on, the app asks first if anything would be deleted right away. They spare items in their first day in the Trash and the last clean while it can be undone.</td><td>Clean one small item, then look in the Trash in Finder. Press Undo: everything goes back.</td></tr>
<tr><td><b>Your private data is off limits</b></td><td>Your Photos library, Mail, passwords (Keychain), iCloud Drive and cloud folders are never offered for cleaning. In Clean by App, messages and logins are locked: Tidymint never reads or touches them.</td><td>The list of protected folders is public in the source code (<code>neverBase</code>). Locked items show a lock icon in the app.</td></tr>
<tr><td><b>Your files stay on your Mac</b></td><td>Scanning and cleaning run on your Mac and work offline. The app checks for updates by itself. It adds a few usage numbers once a day only if you say yes. The trial, a key and iCloud sync in Plus need the internet too. Feedback goes only when you send it.</td><td>Turn off Wi-Fi and run a scan. Details, and how to watch network traffic: <a href="{HOME}tidymint-privacy/">Does Tidymint send your data anywhere?</a></td></tr>
<tr><td><b>No hidden admin-level process</b></td><td>Tidymint installs no background process with full system privileges. When you remove an app installed for every user (an App Store app, for example), macOS itself asks for your password in its own window. Tidymint never sees it.</td><td>The independent review site <a href="https://arewecleanyet.org/apps/tidymint/">AreWeCleanYet</a> lists Tidymint as runs elevated: <b>Never</b>.</td></tr>
<tr><td><b>Free to clean, open-source core</b></td><td>No account, no ads. The code of the cleaning core is public under the MIT license. The Mint tools and Tidymint Plus are closed source.</td><td>The source code of the cleaning core is public on <a href="https://github.com/HaiTrung-Workspace/tidymint">GitHub</a>. You don't need to read code yourself: people who can read it can, and anything unusual would be noticed.</td></tr>
</table></div>

<h2 id="checked-by">Who has checked Tidymint</h2>
<p>These are independent places, not run by Tidymint. Click through and see for yourself.</p>
<div class="tbl"><table>
<tr><th>Where</th><th>What they do</th><th>Result</th></tr>
<tr><td><a href="https://www.virustotal.com/gui/file/9513bbaf290815fc5970c8cd3ac75bed988201617db6815dc9993f60b19ab70d">VirusTotal</a></td><td>A Google service that runs a file through more than 60 antivirus engines at once</td><td>Tidymint 1.0.5 installer: <b>0/64</b>, none of the engines found anything harmful to your Mac (scanned 17 Dec 2026)</td></tr>
<tr><td><a href="https://arewecleanyet.org/apps/tidymint/">AreWeCleanYet</a></td><td>An independent site that rates disk cleaners on a set of checks</td><td>Runs elevated: Never. Source published: Yes</td></tr>
<tr><td><a href="https://support.apple.com/102445">Apple notarization</a></td><td>An automatic malware scan by Apple. It is not a review or endorsement of features</td><td>From 1.0.0 the app is signed with Developer ID and notarized by Apple</td></tr>
<tr><td><a href="https://github.com/jaywcjlove/awesome-mac">awesome-mac</a></td><td>A curated list of Mac apps on GitHub, where maintainers review each submission</td><td>Accepted Tidymint (26 Oct 2026)</td></tr>
<tr><td>Software directories</td><td><a href="https://alternativeto.net/software/tidymint/about/">AlternativeTo</a>, <a href="https://www.opensourcealternatives.to/item/tidymint">Open Source Alternatives</a>, <a href="https://macnative.io/apps/tidymint">MacNative</a>, <a href="https://www.saashub.com/tidymint">SaaSHub</a>, <a href="https://openmacapps.com/apps/tidymint/">OpenMacApps</a></td><td>Reviewed and listed Tidymint (26 Oct to 6 Nov 2026)</td></tr>
</table></div>

<h2 id="release-steps">What every new version goes through</h2>
<ol class="steps">
<li><b>You are never asked to "test" unfinished features.</b></li>
<li><b>Every installer has a "fingerprint"</b> (a SHA-256 checksum) listed on the release page. If the file is changed even slightly, the fingerprint changes completely. Compare the fingerprint of your download with the one on the page (how-to below) to know it's the original.</li>
<li><b>A VirusTotal scan</b> is linked on the release page (since version 0.3.6).</li>
<li><b>Signed with Developer ID and notarized by Apple</b> (since version 1.0.0).</li>
<li><b>Changes are explained in plain words</b> on the <a href="{HOME}changelog/">Changelog</a>. Each release tag is locked on GitHub and can't be deleted or moved.</li>
</ol>

<h2 id="verify-download">How to check the file you downloaded (4 steps)</h2>
<ol class="steps">
<li><b>Download Tidymint from only two places</b>: <a href="{HOME}">tidymint.app</a> or the <a href="https://github.com/HaiTrung-Workspace/tidymint/releases">releases page on GitHub</a>. Any other site is not ours.</li>
<li><b>Compare the fingerprint</b>: press <b>Cmd + Space</b>, type <b>Terminal</b>, press Return. Paste the line below and press Return:<br><code>shasum -a 256 ~/Downloads/Tidymint.zip</code><br>You'll see a 64-character string. Compare it with the <b>SHA-256</b> line on the release page: if every character matches, the file hasn't been changed.</li>
<li><b>See the virus scan</b>: open the VirusTotal link on the release page, or drop the file on <a href="https://www.virustotal.com/">virustotal.com</a> to check it yourself.</li>
<li><b>Check the Apple signature</b>: move the app to Applications, paste the line below into Terminal and press Return:<br><code>spctl -a -vv /Applications/Tidymint.app</code><br>The result should contain <b>accepted</b> and <b>Notarized Developer ID</b>.</li>
</ol>

<h2 id="never">What Tidymint never touches, read from the code</h2>
{SAFETY_RULES}

<h2 id="not-yet">What Tidymint doesn't have yet</h2>
<ul>
<li><b>Tidymint is made by one person.</b> Emailed reports get a reply within 24 hours.</li>
<li><b>Undo has limits.</b> It restores the most recent clean only, and only while the items are still in the Trash. Once you empty the Trash, they're gone.</li>
</ul>

<h2 id="log">Transparency log</h2>
<p>Every step that makes Tidymint more trustworthy is recorded here, newest first.</p>
<ul>
<li><b>17 Dec 2026</b>: Released 1.0.5, VirusTotal scan 0/64. Signed with Developer ID, notarized by Apple, built on the developer's Mac.</li>
<li><b>14 Dec 2026</b>: Released 1.0.4, VirusTotal scan 0/66. Signed with Developer ID, notarized by Apple, built on the developer's Mac.</li>
<li><b>14 Dec 2026</b>: Released 1.0.3, VirusTotal scan 0/65. Signed with Developer ID, notarized by Apple, built on the developer's Mac.</li>
<li><b>11 Dec 2026</b>: Released 1.0.2, VirusTotal scan 0/65. Signed with Developer ID, notarized by Apple, built on the developer's Mac.</li>
<li><b>5 Dec 2026</b>: Released 1.0.1, VirusTotal scan 0/66. Adds one-click updates: before replacing the app, Tidymint checks the Developer ID signature and Apple notarization of the download. Signed with Developer ID, notarized by Apple, built on the developer's Mac.</li>
<li><b>22 Nov 2026</b>: Released 1.0.0, VirusTotal scan 0/66. It is the first version signed with Developer ID and notarized by Apple. Built on the developer's Mac.</li>
<li><b>15 Nov 2026</b>: Released 0.6.0, VirusTotal scan 0/66. Adds Mintbar (menu bar icons gathered into groups, off by default), a new look and page shortcuts. Before release the changes were reviewed in 7 groups, each checked in two independent passes: 17 points were raised and 10 were fixed in this version (among them Undo dropping its record even when an item could not be put back); the rest are left for the next version.</li>
<li><b>15 Nov 2026</b>: The code of the Mint tools (Mintangle, Mintdrop, Mintbar) is no longer in the public repository, including the history of versions 0.5.0 to 0.5.2. The cleaning core stays open. The app and the download of every version are unchanged and their SHA-256 values stay the same. The commit IDs of those versions changed because of the removal.</li>
<li><b>12 Nov 2026</b>: Removed the code of an unreleased feature from the public repository. The folder organizing code was taken out, including from the history of versions 0.3.6 to 0.5.2. The feature was always hidden in released versions, so the app and the download of every version are unchanged and their SHA-256 values stay the same. The commit IDs of those versions changed because of the removal.</li>
<li><b>10 Nov 2026</b>: Released 0.5.2, VirusTotal scan 0/66. Adds local AI models to Clean by App, libraries of projects left alone to Clean Now, and a hint (off by default) when an app is dragged to the Trash. Before release the changes were reviewed in 7 groups, each checked independently: 39 points were raised and 28 were fixed in this version (among them the Uninstaller ticking folders of another app with a similar identifier, and Undo missing items when a folder and something inside it were cleaned together); the remaining minor ones are left for the next version. Built on GitHub's machines, scanned on VirusTotal and pushed to Homebrew as part of the release workflow.</li>
<li><b>6 Nov 2026</b>: Released 0.5.1, VirusTotal scan 0/66. A patch for 2 display issues (Select all extra copies in Duplicates, an empty Trash still showing a few KB). The changes were reviewed independently before release; the only issue found was in the screenshot demo mode and was fixed. Built on GitHub's machines, scanned on VirusTotal and pushed to Homebrew as part of the release workflow.</li>
<li><b>6 Nov 2026</b>: Released 0.5.0, VirusTotal scan 0/67. Before it was locked, the code was reviewed in 7 groups of files, then every finding was re-checked independently (34 reported, none rejected; 13 high and medium ones fixed, the remaining low ones planned for a later version). Built on GitHub's machines and scanned on VirusTotal as part of the release workflow. Mintangle needs the Accessibility permission, only if you turn it on; details in the Privacy Policy. New safeguard: Space Lens always refuses to move standard folders of your Mac (such as Library or Documents) or the root of iCloud Drive to the Trash.</li>
<li><b>5 Nov 2026</b>: Released 0.4.0, VirusTotal scan 0/65. This version's code was reviewed independently before it was locked (9 issues found, 7 medium and low ones fixed, none breaking a promise of the app). GitHub's build machines were overloaded, so this version was built on the developer's Mac from the v0.4.0 tag in the repository, then uploaded to VirusTotal and scanned before going public. Fixes an issue from the previous version: the Trash page could count a folder on an external drive that Finder does not treat as Trash.</li>
<li><b>4 Nov 2026</b>: Released 0.3.8, VirusTotal scan 0/66. This version's code was reviewed independently before it was locked (three passes; the last one found and fixed 5 medium and low issues), built on GitHub's machines and scanned on VirusTotal as part of the release workflow. Fixes an issue from the previous version: files marked Ignore in the Uninstaller and in Duplicates could still be sent to the Trash.</li>
<li><b>3 Nov 2026</b>: Released 0.3.7, VirusTotal scan 0/65. This version fixes an issue present since 0.3.6: the Telegram section of Clean by App could list a few of Telegram's own database files (they have no file extension) next to photos and videos. None were pre-selected and everything goes to the Trash, so it could be undone; 0.3.7 blocks them for good.</li>
<li><b>1 Nov 2026</b>: VirusTotal scanned version 0.3.6: 0/66. Added a security policy, private vulnerability reporting on GitHub, and a security.txt file. SaaSHub approved Tidymint. AreWeCleanYet published a review page for Tidymint.</li>
<li><b>31 Oct 2026</b>: Open Source Alternatives approved Tidymint.</li>
<li><b>30 Oct 2026</b>: Released 0.3.6, the first version built by GitHub from the public source. Locked the main branch and release tags on GitHub. MacNative approved Tidymint.</li>
<li><b>26 Oct 2026</b>: awesome-mac accepted Tidymint. AlternativeTo listed Tidymint.</li>
</ul>

<h2 id="report">Found a security issue? Tell us</h2>
<p>Email <b>hello@tidymint.app</b> (subject "Security"), or click <b>Report a vulnerability</b> on the Security tab of the <a href="https://github.com/HaiTrung-Workspace/tidymint/security">GitHub repository</a>. You'll get a reply within 24 hours.</p>
""",
  faq=[("If it's free, how does Tidymint make money?", "Tidymint doesn't sell data and shows no ads. The paid part is Tidymint Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. There is also voluntary support through GitHub Sponsors. Cleaning stays free."),
       ("My antivirus flags Tidymint. What now?", "Email us with the name of the antivirus and a screenshot of the warning. You can also compare the SHA-256 and check the VirusTotal result as shown above, to confirm the file is the official one."),
       ("Why does macOS say it can't verify the developer?", "Version 0.6.0 and earlier are not notarized. Download the latest version instead. If the latest version says the same, don't open it: download it again from tidymint.app and follow How to check the file you downloaded."),
       ("Does Tidymint read the contents of my files?", "When cleaning, mostly it reads only names, sizes and dates, and contents only when finding duplicates and when checking scripts in project folders you add yourself. The Mint tools read contents to do what you ask, like finding text in an image or converting it. All of that reading happens on your Mac."),
       ("Why does Mintangle ask for Accessibility permission?", "To move and resize windows when you press a shortcut or drag a window to a screen edge. Mintangle is off by default, and macOS asks only when you turn it on. Tidymint does not read what is inside windows and does not record the keys you type. Window positions and sizes never leave your Mac. Turn Mintangle off, or switch Tidymint off in Privacy & Security › Accessibility, at any time."),
       ("Why does Mintbar ask for Accessibility and Screen Recording?", "Only on macOS 27, and only when you turn Mintbar on. Accessibility is used to see which apps have a menu bar icon and to open the one you pick from a group. Screen Recording is used to capture just the menu bar slot of each app in a group; the pictures stay on your Mac and are deleted when the app leaves the group or when you turn Mintbar off. They are never sent.")],
  sources=[("VirusTotal: scan of Tidymint.zip 1.0.5", "https://www.virustotal.com/gui/file/9513bbaf290815fc5970c8cd3ac75bed988201617db6815dc9993f60b19ab70d"),
           ("AreWeCleanYet: Tidymint review page", "https://arewecleanyet.org/apps/tidymint/"),
           ("Tidymint security policy (SECURITY.md)", "https://github.com/HaiTrung-Workspace/tidymint/security/policy"),
           ("Apple: Safely open apps on your Mac", "https://support.apple.com/102445"),
           ("Tidymint source code on GitHub (MIT license)", "https://github.com/HaiTrung-Workspace/tidymint")],
  related=[("Does Tidymint send your data anywhere?", "{HOME}tidymint-privacy/"), ("Install Tidymint on Mac, step by step", "{HOME}install/"), ("Tidymint home", "{HOME}")],
  alt="an-toan",
))

# --- 0.5.0 tools: Mintdrop and Mintangle (linked from the app's own pages) ---

GUIDES.append(dict(
  lang="vi", slug="mintdrop-ke-tha-file-mac", topic="start", date="2026-11-22", read="4 phút đọc",
  title="Gom file từ nhiều nơi về một kệ nổi: Mintdrop | Tidymint",
  desc="Mintdrop là kệ thả file nổi trên Mac: lắc chuột khi kéo file hoặc nhấn ⌃⌥S, gom file từ nhiều thư mục về một chỗ rồi kéo từng file ra nơi cần, có Hoàn tác.",
  crumb="Mintdrop",
  h1="Gom file từ nhiều nơi về một kệ, kéo ra đúng chỗ cần",
  tldr="Mintdrop là kệ nhỏ nổi trên màn hình. Bạn thả file từ nhiều thư mục vào, rồi <b>kéo từng file ra</b> đúng chỗ cần, hoặc kéo cả nhóm với Plus. Thả lên kệ <b>không chép file nào</b>, kệ chỉ nhớ đường dẫn. Có trong Tidymint từ bản 0.5.0, mặc định tắt, không cần cấp quyền.",
  toc=[("khi-nao","Dùng khi nào"),("bat","Bật Mintdrop"),("mo-ke","Mở kệ"),("chon","Chọn nhiều file"),("xu-ly","Kéo file ra"),
       ("chuyen-hay-chep","Kéo ra là chuyển hay chép?"),("hoan-tac","Hoàn tác"),("rieng-tu","Quyền riêng tư"),("faq","Câu hỏi thường gặp")],
  body="""<h2 id="khi-nao">Dùng khi nào</h2>
<ul><li><b>Gom ảnh để gửi</b>: vài ảnh ở Downloads, vài ảnh ở Desktop, một file trong thư mục dự án. Thả lên kệ, mở Zalo hay Mail rồi kéo từng ảnh vào.</li>
<li><b>Chuyển file giữa hai thư mục xa nhau</b>: thả file lên kệ, mở thư mục đích, kéo ra. Không cần mở hai cửa sổ Finder cạnh nhau. Lỡ tay thì Hoàn tác. Kéo thả hay hỏng? Xem <a href="{HOME}keo-tha-khong-duoc-mac/">cách sửa kéo thả không được trên Mac</a>.</li>
<li><b>Giữ tạm file</b> trong lúc bạn đổi cửa sổ hay đổi màn hình làm việc.</li></ul>
<h2 id="bat">Bật Mintdrop</h2>
<ol class="steps"><li>Mở Tidymint, ở thanh bên chọn nhóm <b>CÔNG CỤ › Mintdrop</b>.</li><li>Bấm <b>Bật Mintdrop</b>. Không cần cấp quyền gì thêm.</li></ol>
<figure class="fig-app"><img src="../mintdrop.jpg" alt="Trang Mintdrop của Tidymint với chiếc kệ nổi đang giữ bốn file: một ảnh chụp, một ảnh, một PDF và một file chữ" width="1600" height="891" loading="lazy"><figcaption>Kệ nổi phía trên các cửa sổ. Trang Mintdrop cho biết kệ đang giữ bao nhiêu file.</figcaption></figure>
<h2 id="mo-ke">Mở kệ: 3 cách</h2>
<ul><li><b>Lắc chuột khi đang kéo file</b>: kéo một hay nhiều file trong Finder, lắc qua lại vài lần, kệ hiện ngay dưới con trỏ. Thả tay là file nằm trên kệ. Tắt được trong trang Mintdrop.</li>
<li><b>Phím tắt ⌃⌥S</b> (Control, Option, S): mở hoặc ẩn kệ.</li>
<li>Nút <b>Mở kệ</b> trong trang Mintdrop.</li></ul>
<p>Ảnh, video và PDF hiện ảnh thu nhỏ. Nhấn <b>Space</b> để xem nhanh, bấm đúp để mở file. <b>⌘W</b> ẩn kệ, file vẫn còn trên kệ.</p>
<p>Xem từng thao tác này trong clip ngắn ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<h2 id="chon">Chọn nhiều file (giống Finder)</h2>
<ul><li>Bấm một file: chọn file đó. Giữ <b>⌘</b> rồi bấm: thêm hoặc bớt từng file. Giữ <b>Shift</b> rồi bấm: chọn cả dải.</li>
<li>Kéo chuột ở chỗ trống của danh sách: hiện khung chọn, chạm dòng nào chọn dòng đó.</li>
<li><b>⌘A</b> chọn tất cả, <b>Esc</b> bỏ chọn.</li></ul>
<p>Chọn nhiều dòng rồi nhấn <b>⌘⌫</b> để bỏ chúng khỏi kệ cùng lúc. File không bị xoá.</p>
<h2 id="xu-ly">Kéo file ra</h2>
<ul><li><b>Kéo ra</b>: kéo từng file (Plus kéo được cả nhóm) tới chỗ cần đặt: một thư mục trong Finder, Desktop, hay cửa sổ một app.</li>
<li>Dấu trừ cạnh mỗi dòng và nút X trên đầu kệ chỉ <b>bỏ file khỏi kệ</b>, file không bị xoá.</li></ul>
<h2 id="chuyen-hay-chep">Kéo ra là chuyển hay chép?</h2>
<p>Kệ không tự quyết. Nơi bạn thả file quyết định, đúng như khi kéo file trong Finder:</p>
<div class="tbl"><table><tr><th>Thả vào đâu</th><th>Kết quả</th></tr>
<tr><td>Thư mục trên cùng ổ đĩa</td><td><b>Chuyển</b> (như cắt rồi dán). File rời chỗ cũ, kệ tự bỏ dòng đó</td></tr>
<tr><td>Thư mục trên ổ khác (ổ rời, USB)</td><td><b>Chép</b>. File gốc vẫn ở chỗ cũ và vẫn trên kệ</td></tr>
<tr><td>Giữ phím Option khi thả vào Finder</td><td><b>Chép</b></td></tr>
<tr><td>Một app (Mail, Zalo, ô tải lên của trình duyệt)</td><td>App lấy một bản để đính kèm hoặc tải lên, file gốc không đổi</td></tr></table></div>
<h2 id="hoan-tac">Hoàn tác</h2>
<p>Sau khi bạn kéo một file ra một thư mục cùng ổ, dòng trạng thái cuối kệ có nút <b>Hoàn tác</b>: file về đúng chỗ cũ và quay lại kệ.</p>
<p>Bấm tiếp để lùi thêm các lần trước đó. Bản miễn phí nhớ tới khi bạn tắt app, Plus giữ cả sau khi tắt. Hoàn tác không bao giờ ghi đè: nếu chỗ cũ đã có file cùng tên, file đó được bỏ qua và kệ báo rõ.</p>
<h2 id="rieng-tu">Quyền riêng tư</h2>
<p>Mintdrop không cần quyền nào của macOS. Khi bạn giữ chuột, kệ chỉ xem có file đang được kéo hay không, và chỉ khi đó mới theo dõi chuột để nhận ra cú lắc. Kệ chỉ đọc nội dung file để hiện ảnh xem trước hoặc làm việc bạn bấm, ngay trên máy. File không rời máy. Chi tiết: <a href="{HOME}quyen-rieng-tu-tidymint/">Tidymint có gửi dữ liệu đi không</a>.</p>
""",
  faq=[("Mintdrop có chép file của tôi không?", "Thả lên kệ thì không: kệ chỉ nhớ đường dẫn. File được chép khi bạn kéo sang ổ khác hoặc giữ Option khi thả, như Finder. Các việc Làm nhanh của Plus, như đổi định dạng ảnh, tạo file mới."),
       ("Lắc chuột không mở được kệ?", "Kiểm tra Mintdrop đang bật và mục Lắc chuột khi kéo file đang bật trong trang Mintdrop. Phải lắc trong lúc vẫn đang giữ chuột kéo file. Cách chắc ăn nhất là nhấn ⌃⌥S."),
       ("Phím ⌃⌥S không chạy?", "Một app khác có thể đang giữ tổ hợp này, trang Mintdrop sẽ báo. Khi đó bạn mở kệ bằng cách lắc chuột, hoặc tắt phím đó ở app kia.")],
  sources=[("Apple: Kéo và thả mục trên Mac (giữ Option để chép)", "https://support.apple.com/guide/mac-help/mh35852/mac"),
           ("Chính sách quyền riêng tư của Tidymint (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mẹo Mintdrop, có clip ngắn", "{HOME}meo-mintdrop/"), ('So sánh app kệ thả file', '{HOME}app-ke-tha-file-mac/'), ("Cách chia đôi màn hình MacBook", "{HOME}mintangle-xep-cua-so-mac/"), ("Tidymint có an toàn không?", "{HOME}an-toan/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="mintdrop-drop-shelf-mac",
))

GUIDES.append(dict(
  lang="en", slug="mintdrop-drop-shelf-mac", topic="start", date="2026-11-22", read="4 min read",
  title="Gather Files From Anywhere on One Floating Shelf | Tidymint",
  desc="Mintdrop is a floating drop shelf for Mac: shake while dragging or press ⌃⌥S, gather files from several folders, then drag each one where it goes, with Undo.",
  crumb="Mintdrop",
  h1="Gather Files From Anywhere on One Shelf, Then Drag Them Where They Belong",
  tldr="Mintdrop is a small shelf that floats on your screen. Drop files from several folders onto it, then <b>drag each one out</b> where it belongs, or all at once with Plus. Dropping on the shelf <b>copies nothing</b>: it only remembers paths. Part of Tidymint since 0.5.0, off by default, no permission needed.",
  toc=[("when","When to use it"),("turn-on","Turn on Mintdrop"),("open","Open the shelf"),("select","Select several files"),("handle","Drag files out"),
       ("move-or-copy","Does dragging out move or copy?"),("undo","Undo"),("privacy","Privacy"),("faq","FAQ")],
  body="""<h2 id="when">When to use it</h2>
<ul><li><b>Gather photos to send</b>: a few in Downloads, a few on the Desktop, one in a project folder. Drop them on the shelf, open Mail or a chat app, then drag each one in.</li>
<li><b>Move a file between two distant folders</b>: drop it on the shelf, open the destination, drag it out. No need for two Finder windows side by side. Changed your mind? Undo. Dragging keeps failing? See <a href="{HOME}drag-and-drop-not-working-mac/">drag and drop not working on Mac</a>.</li>
<li><b>Hold a file for a moment</b> while you switch windows or desktops.</li></ul>
<h2 id="turn-on">Turn on Mintdrop</h2>
<ol class="steps"><li>Open Tidymint and choose <b>TOOLS › Mintdrop</b> in the sidebar.</li><li>Click <b>Turn on</b>. No extra permission is needed.</li></ol>
<figure class="fig-app"><img src="../mintdrop.jpg" alt="The Mintdrop page in Tidymint with the floating shelf holding four files: a photo, an image, a PDF and a text file" width="1600" height="891" loading="lazy"><figcaption>The shelf floats above your windows. The Mintdrop page shows how many files it holds.</figcaption></figure>
<h2 id="open">Open the shelf: 3 ways</h2>
<ul><li><b>Shake while dragging files</b>: drag one or more files in Finder and shake the pointer a few times. The shelf appears under the pointer; let go and the files land on it. You can turn this off on the Mintdrop page.</li>
<li><b>Shortcut ⌃⌥S</b> (Control, Option, S) shows or hides the shelf.</li>
<li>The <b>Open shelf</b> button on the Mintdrop page.</li></ul>
<p>Photos, videos and PDFs show a thumbnail. Press <b>Space</b> for Quick Look, double-click to open. <b>⌘W</b> hides the shelf and keeps its files.</p>
<p>See each of these in a short clip on <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<h2 id="select">Select several files (like Finder)</h2>
<ul><li>Click selects one file. <b>⌘</b>-click adds or removes one. <b>Shift</b>-click selects a range.</li>
<li>Drag on the empty part of the list to draw a selection box.</li>
<li><b>⌘A</b> selects all, <b>Esc</b> clears the selection.</li></ul>
<p>Select several rows and press <b>⌘⌫</b> to take them off the shelf at once. The files are not deleted.</p>
<h2 id="handle">Drag files out</h2>
<ul><li><b>Drag out</b>: drag each file (or all at once with Plus) to where it belongs: a folder in Finder, the Desktop, or an app window.</li>
<li>The minus next to each row and the X at the top only <b>take files off the shelf</b>; the files are not deleted.</li></ul>
<h2 id="move-or-copy">Does dragging out move or copy?</h2>
<p>The shelf does not decide. Where you drop decides, exactly as when you drag in Finder:</p>
<div class="tbl"><table><tr><th>Drop onto</th><th>Result</th></tr>
<tr><td>A folder on the same disk</td><td><b>Move</b> (like cut and paste). The file leaves its old place and drops off the shelf</td></tr>
<tr><td>A folder on another disk (external drive, USB)</td><td><b>Copy</b>. The original stays where it was, and on the shelf</td></tr>
<tr><td>Holding Option while dropping in Finder</td><td><b>Copy</b></td></tr>
<tr><td>An app (Mail, a chat app, a browser upload box)</td><td>The app takes a copy to attach or upload; the original is unchanged</td></tr></table></div>
<h2 id="undo">Undo</h2>
<p>After you drag a file out to a folder on the same disk, the status line at the bottom of the shelf offers <b>Undo</b>: the file goes back where it was and back on the shelf.</p>
<p>Click again to step further back. The free version remembers until you quit, Plus keeps it after that. Undo never overwrites: if a file with the same name now sits in the old place, that file is skipped and the shelf says so.</p>
<h2 id="privacy">Privacy</h2>
<p>Mintdrop needs no macOS permission. While a mouse button is held, it only checks whether files are being dragged, and only then follows the pointer to notice a shake. It reads a file only to show its preview or to do what you click, right on your Mac. Files never leave your Mac. Details: <a href="{HOME}tidymint-privacy/">Does Tidymint send your data anywhere?</a></p>
""",
  faq=[("Does Mintdrop copy my files?", "Not when you drop on it: the shelf only remembers where files are. A file is copied when you drag it to another disk or hold Option while dropping, as in Finder. Quick actions in Plus, like converting an image, make a new file."),
       ("Shaking does not open the shelf?", "Check that Mintdrop and Shake while dragging are both on, on the Mintdrop page. Shake while still holding the files. The sure way is ⌃⌥S."),
       ("⌃⌥S does nothing?", "Another app may hold that shortcut; the Mintdrop page says so. Open the shelf by shaking, or free the shortcut in the other app.")],
  sources=[("Apple: Drag and drop items on Mac (hold Option to copy)", "https://support.apple.com/guide/mac-help/mh35852/mac"),
           ("Tidymint privacy policy (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mintdrop tips, with short clips", "{HOME}mintdrop-tips/"), ('Drop shelf apps compared', '{HOME}drop-shelf-apps-mac/'), ("How to split screen on Mac", "{HOME}mintangle-window-tiling-mac/"), ("Is Tidymint safe?", "{HOME}safety/"), ("Tidymint home", "{HOME}")],
  alt="mintdrop-ke-tha-file-mac",
))

# --- Mintclip (clipboard history). Drafted 21/11/2026, approved text in content-drafts/2026-11-21_mintclip-trang-web.md.
# NOT to be published before Mintclip ships in the downloadable app.

GUIDES.append(dict(
  lang="vi", slug="mintclip-lich-su-clipboard-mac", topic="start", date="2026-11-22", read="5 phút đọc",
  title="Lịch sử clipboard Mac: xem và dán lại thứ đã copy | Tidymint",
  desc="Xem lịch sử clipboard trên Mac (clipboard history mac): Spotlight có sẵn từ macOS 26, hoặc Mintclip giữ chữ, link, ảnh đã copy, gõ để tìm, bấm là dán.",
  crumb="Mintclip",
  h1="Copy rồi vẫn tìm lại được: lịch sử clipboard trên Mac",
  tldr="Copy cái mới là cái cũ trên clipboard bị thay, nên thứ vừa copy hôm qua thường khó tìm lại. Từ macOS 26, Spotlight có sẵn lịch sử clipboard. Bài này chỉ cách dùng nó, rồi tới <b>Mintclip</b>, phần lưu lịch sử copy của Tidymint: giữ 100 mục gần nhất (Plus 500), tìm cả chữ trong ảnh, <b>bấm là dán thẳng</b>, bỏ qua app bạn chọn, lưu trên máy.",
  toc=[("spotlight","Cách có sẵn: Spotlight"),("hon-gi","Mintclip làm thêm được gì"),("khi-nao","Khi nào nên dùng Mintclip"),("bat","Bật Mintclip"),("mo","Mở danh sách"),("tim","Tìm và lọc"),
       ("dan","Dán"),("keo","Kéo ra ngoài"),("giu-bo","Giữ gì, bỏ qua gì"),("xoa","Xoá"),("rieng-tu","Quyền riêng tư"),("faq","Câu hỏi thường gặp")],
  body="""<h2 id="spotlight">Cách có sẵn: lịch sử clipboard trong Spotlight (macOS 26 trở lên)</h2>
<ol class="steps"><li>Nhấn <b>⌘Space</b> mở Spotlight.</li><li>Bấm nút <b>Clipboard</b> cạnh ô tìm, hoặc nhấn <b>⌘4</b>. Lần đầu có thể phải bấm <b>Enable</b> để bật.</li><li>Chọn một mục rồi nhấn <b>⌘C</b> (hoặc bấm nút chép cạnh mục), sau đó dán như thường.</li><li>Xoá lịch sử: nút <b>More</b> cạnh ô tìm › <b>Clear History</b>.</li></ol>
<p>Apple cũng nhắc: thông tin nhạy cảm có thể nằm trong clipboard. Máy chạy macOS 15 trở xuống thì không có mục này.</p>
<h2 id="hon-gi">Mintclip làm thêm được gì</h2>
<p>Spotlight đủ khi bạn chỉ cần lấy lại một đoạn chữ vừa copy. Mintclip dành cho lúc bạn copy dán cả ngày:</p>
<div class="tbl"><table><tr><th></th><th>Spotlight (có sẵn)</th><th>Mintclip</th></tr>
<tr><td>Máy chạy được</td><td>macOS 26 trở lên</td><td><b>macOS 14 trở lên</b></td></tr>
<tr><td>Dán</td><td>Chọn mục, ⌘C, bấm vào chỗ cần dán rồi ⌘V</td><td><b>Bấm là dán thẳng</b> vào app đang dùng, giữ định dạng</td></tr>
<tr><td>Mật khẩu, thứ nhạy cảm</td><td>Apple ghi: thông tin nhạy cảm có thể nằm trong lịch sử</td><td><b>Bỏ qua</b> trình quản lý mật khẩu và app bạn chọn</td></tr>
<tr><td>Xoá</td><td>Clear History: xoá cả lịch sử</td><td>Xoá <b>từng mục</b>, <b>15 phút</b> hay <b>1 giờ gần nhất</b>, hoặc tất cả</td></tr>
<tr><td>Giữ bao lâu</td><td>Tối đa 7 ngày (theo MacRumors, macOS 26.1)</td><td><b>100 mục gần nhất</b> (Plus 500), hoặc tự xoá sau 1 giờ, 24 giờ, 7 ngày</td></tr>
<tr><td>Ảnh</td><td>Apple ghi: tìm chữ và file đã copy</td><td>Giữ ảnh, <b>tìm cả chữ trong ảnh</b></td></tr>
<tr><td>Tìm và lọc</td><td>Ô tìm của Spotlight</td><td>Gõ để tìm, lọc theo loại, theo app, Hôm nay, 7 ngày qua</td></tr>
<tr><td>Đi cùng việc khác</td><td>Dùng trong Spotlight</td><td>Kéo ảnh, file sang <b>kệ Mintdrop</b>; ghim danh sách cạnh chỗ làm</td></tr></table></div>
<h2 id="khi-nao">Khi nào nên dùng Mintclip</h2>
<ul><li><b>Lấy lại đoạn vừa bị đè</b>: copy một địa chỉ, rồi lỡ copy thứ khác. Mở Mintclip, địa chỉ cũ vẫn ở đó.</li>
<li><b>Điền form nhiều ô</b>: copy tên, số điện thoại, mã đơn từ một nơi, rồi dán từng thứ vào ô của nó.</li>
<li><b>Tìm lại ảnh chụp màn hình</b> đã copy hôm qua: gõ một chữ có trong ảnh là thấy.</li></ul>
<h2 id="bat">Bật Mintclip</h2>
<ol class="steps"><li>Mở Tidymint, ở thanh bên chọn <b>CÔNG CỤ › Mintclip</b>.</li><li>Bấm <b>Bật Mintclip</b>. Icon kẹp giấy hiện trên menu bar (thanh menu).</li><li>Lần đầu Mintclip đọc clipboard, macOS hỏi có cho Tidymint dán từ app khác không. Chọn cho phép. Đổi lại sau ở <code>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật</code> (mục Paste from Other Apps); trang Mintclip có nút mở thẳng chỗ này.</li></ol>
<figure class="fig-app"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" loading="lazy"><figcaption>Danh sách Mintclip: mới nhất ở trên cùng, khung xem trước bên dưới.</figcaption></figure>
<h2 id="mo">Mở danh sách: 2 cách</h2>
<ul><li>Bấm <b>icon kẹp giấy</b> trên menu bar.</li>
<li>Nhấn <b>⌃⌥V</b> (Control, Option, V). Muốn phím khác: trang Mintclip, mục Phím tắt, bấm vào ô phím rồi gõ phím mới.</li></ul>
<p>Danh sách mới nhất ở trên cùng. Bấm ra ngoài, nhấn <b>Esc</b> hay <b>⌘W</b> là đóng. Cần mở lâu khi điền form: bấm <b>nút ghim</b> cạnh ô tìm, danh sách ở yên cạnh chỗ làm. Nắm gạch nhỏ ở mép trên để dời danh sách đi chỗ khác. Xem từng thao tác trong clip ngắn ở <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>
<h2 id="tim">Tìm và lọc</h2>
<ul><li><b>Gõ để tìm</b> ngay khi danh sách mở. Tìm cả chữ trong ảnh: macOS đọc chữ ngay trên máy (tiếng Việt và tiếng Anh).</li>
<li><b>Lọc theo loại</b>: Tất cả, Chữ, Link, File, Ảnh.</li>
<li><b>Nút lọc</b> cạnh ô tìm: theo app đã copy, Hôm nay, 7 ngày qua.</li>
<li><b>Mũi tên lên xuống</b> để chọn, khung xem trước bên dưới hiện đủ nội dung, app nguồn và giờ copy.</li></ul>
<h2 id="dan">Dán</h2>
<ul><li><b>Bấm một mục</b> (hoặc chọn rồi nhấn Return): Mintclip dán thẳng vào app bạn đang dùng, giữ nguyên định dạng (chữ đậm, link, màu chữ). Có Plus: giữ <b>⌥</b> rồi bấm để dán không kèm định dạng. Cách có sẵn của macOS: <a href="{HOME}dan-khong-dinh-dang-mac/">dán không định dạng trên Mac</a>.</li>
<li>Dán thẳng cần quyền <b>Trợ năng (Accessibility)</b> cho Tidymint. Chưa cấp thì mục được đưa lên clipboard, bạn nhấn <b>⌘V</b> như thường.</li>
<li>Mục là mã màu (vd <code>#33AA77</code>) có chấm màu bên cạnh để nhận ra nhanh.</li></ul>
<h2 id="keo">Kéo ra ngoài</h2>
<p>Kéo một mục ra khỏi danh sách để thả vào chỗ khác:</p>
<ul><li>Ảnh thành một <b>file PNG</b>: thả vào Finder, thư email, hay <a href="{HOME}mintdrop-ke-tha-file-mac/">kệ Mintdrop</a>.</li>
<li>Link và chữ: thả vào ô soạn thảo của app khác.</li>
<li>Mục file: thả lên <b>kệ Mintdrop</b> để gom cùng file khác.</li></ul>
<h2 id="giu-bo">Mintclip giữ gì, bỏ qua gì</h2>
<div class="tbl"><table><tr><th>Mintclip giữ</th><th>Mintclip bỏ qua</th></tr>
<tr><td>Chữ, kèm định dạng, tối đa 10.000 ký tự mỗi mục (phần dài hơn bị cắt)</td><td>Nội dung app đánh dấu là bí mật hay tạm (quy ước nspasteboard.org mà trình quản lý mật khẩu hay dùng)</td></tr>
<tr><td>Link</td><td>Thứ copy trong lúc bạn đang dùng Mật khẩu, 1Password, Bitwarden, KeePassXC và vài trình quản lý mật khẩu khác</td></tr>
<tr><td>Đường dẫn file đã copy trong Finder</td><td>App bạn thêm vào danh sách <b>App bỏ qua</b></td></tr>
<tr><td>Ảnh (có công tắc tắt), mỗi ảnh một file chỉ tài khoản của bạn đọc được</td><td>Chữ trống</td></tr></table></div>
<p>Không phải app nào cũng đánh dấu nội dung bí mật. Copy thứ nhạy cảm từ app lạ thì xoá mục đó đi, hoặc thêm app đó vào App bỏ qua.</p>
<h2 id="xoa">Xoá</h2>
<ul><li>Dấu <b>X</b> cạnh mỗi mục: xoá mục đó.</li>
<li>Menu <b>Xoá</b> cuối danh sách: <b>15 phút gần nhất</b>, <b>1 giờ gần nhất</b>, hoặc <b>Tất cả</b> (hỏi lại một lần).</li>
<li>Trang Mintclip: <b>Tự xoá sau</b> 1 giờ, 24 giờ hay 7 ngày; mặc định không tự xoá theo giờ, chỉ bỏ mục cũ nhất khi đủ số mục được giữ.</li>
<li><b>Chỉ giữ trong bộ nhớ</b>: không ghi gì xuống ổ, tắt Tidymint là hết.</li></ul>
<p>Trang Mintclip cũng cho biết lịch sử đang chiếm bao nhiêu dung lượng.</p>
<h2 id="rieng-tu">Quyền riêng tư</h2>
<p>Lịch sử nằm trong một file trên máy, chỉ tài khoản của bạn đọc được. Những gì bạn copy không rời máy, trừ khi bạn bật đồng bộ iCloud của Plus (tắt sẵn): khi đó chúng nằm trong iCloud Drive của bạn. Không cần tài khoản Tidymint. Lịch sử không nằm trong file Sao lưu cài đặt. Chi tiết: <a href="{HOME}quyen-rieng-tu-tidymint/">Tidymint có gửi dữ liệu đi không</a>.</p>
""",
  faq=[("Mintclip có lưu mật khẩu không?", "Mintclip bỏ qua nội dung trình quản lý mật khẩu đánh dấu bí mật, và mọi thứ copy trong lúc bạn đang dùng các trình quản lý mật khẩu phổ biến. App không đánh dấu thì Mintclip không phân biệt được, nên bạn có thêm App bỏ qua và nút xoá 15 phút gần nhất."),
       ("Vì sao macOS hỏi quyền dán từ app khác?", "Từ macOS 15.4, app đọc clipboard mà bạn không bấm Dán thì macOS hỏi trước. Mintclip cần đọc mỗi lần bạn copy, nên cần quyền này."),
       ("Phím ⌃⌥V không chạy?", "Một app khác có thể đang giữ tổ hợp này, trang Mintclip sẽ báo. Đổi sang phím khác ở mục Phím tắt.")],
  sources=[("Apple: Tìm trong lịch sử clipboard (macOS 26)", "https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26"),
           ("MacRumors: macOS 26.1 thêm lựa chọn thời gian giữ lịch sử clipboard (04/11/2025)", "https://www.macrumors.com/2025/11/04/more-spotlight-clipboard-settings-macos-26-1/"),
           ("Apple: NSPasteboard accessBehavior (macOS 15.4 hỏi quyền đọc clipboard)", "https://developer.apple.com/documentation/appkit/nspasteboard/accessbehavior-86972"),
           ("nspasteboard.org: quy ước đánh dấu nội dung bí mật và tạm", "http://nspasteboard.org/"),
           ("Chính sách quyền riêng tư của Tidymint (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mẹo Mintclip, có clip ngắn", "{HOME}meo-mintclip/"), ('So sánh app lịch sử clipboard', '{HOME}app-lich-su-clipboard-mac/'), ("Mintdrop: kệ thả file", "{HOME}mintdrop-ke-tha-file-mac/"), ("Tidymint có gửi dữ liệu đi không?", "{HOME}quyen-rieng-tu-tidymint/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="mintclip-clipboard-history-mac",
))

GUIDES.append(dict(
  lang="en", slug="mintclip-clipboard-history-mac", topic="start", date="2026-11-22", read="5 min read",
  title="Clipboard History on Mac: Find What You Copied | Tidymint",
  desc="See your clipboard history on Mac: Spotlight has one since macOS 26, or Mintclip keeps the text, links and images you copied, type to find, click to paste.",
  crumb="Mintclip",
  h1="Copied Once, Found Again: Clipboard History on Mac",
  tldr="Copy something new and the old one on the clipboard is replaced, so what you copied yesterday is hard to get back. Since macOS 26, Spotlight has a clipboard history. This guide shows how to use it, then <b>Mintclip</b>, the part of Tidymint that keeps your copy history: your last 100 items (500 with Plus), text in images searchable, <b>one click pastes straight in</b>, apps you choose skipped, all on your Mac.",
  toc=[("spotlight","The built-in way: Spotlight"),("more","What Mintclip adds"),("when","When Mintclip helps"),("turn-on","Turn on Mintclip"),("open","Open the list"),("search","Search and filter"),
       ("paste","Paste"),("drag","Drag it out"),("keeps","What it keeps, what it skips"),("delete","Delete"),("privacy","Privacy"),("faq","FAQ")],
  body="""<h2 id="spotlight">The built-in way: clipboard history in Spotlight (macOS 26 and later)</h2>
<ol class="steps"><li>Press <b>⌘Space</b> to open Spotlight.</li><li>Click the <b>Clipboard</b> button next to the search field, or press <b>⌘4</b>. The first time, you may need to click <b>Enable</b>.</li><li>Select an item and press <b>⌘C</b> (or click the copy button next to it), then paste as usual.</li><li>To erase it: the <b>More</b> button next to the search field › <b>Clear History</b>.</li></ol>
<p>Apple also notes that sensitive information may appear on the clipboard. Macs on macOS 15 or earlier don't have this.</p>
<h2 id="more">What Mintclip adds</h2>
<p>Spotlight is enough when you just need back a bit of text you copied. Mintclip is for days spent copying and pasting:</p>
<div class="tbl"><table><tr><th></th><th>Spotlight (built in)</th><th>Mintclip</th></tr>
<tr><td>Runs on</td><td>macOS 26 and later</td><td><b>macOS 14 and later</b></td></tr>
<tr><td>Pasting</td><td>Select, ⌘C, click where it goes, then ⌘V</td><td><b>One click pastes</b> into the app you're using, formatting kept</td></tr>
<tr><td>Passwords, sensitive items</td><td>Apple notes sensitive information may appear in it</td><td><b>Skips</b> password managers and apps you choose</td></tr>
<tr><td>Deleting</td><td>Clear History: the whole history</td><td><b>One item</b>, the <b>last 15 minutes</b> or <b>last hour</b>, or everything</td></tr>
<tr><td>How long it keeps</td><td>Up to 7 days (per MacRumors, macOS 26.1)</td><td><b>Your last 100 items</b> (500 with Plus), or on its own after 1 hour, 24 hours, 7 days</td></tr>
<tr><td>Images</td><td>Apple says it searches text and files you copied</td><td>Keeps images, <b>finds text inside them</b></td></tr>
<tr><td>Search and filters</td><td>Spotlight's search field</td><td>Type to search, filter by kind, by app, Today, Last 7 days</td></tr>
<tr><td>Works with</td><td>Used inside Spotlight</td><td>Drag images and files to the <b>Mintdrop shelf</b>; pin the list beside your work</td></tr></table></div>
<h2 id="when">When Mintclip helps</h2>
<ul><li><b>Get back what you just copied over</b>: you copy an address, then copy something else by mistake. Open Mintclip and the address is still there.</li>
<li><b>Fill in a long form</b>: copy a name, a phone number and an order number from one place, then paste each into its field.</li>
<li><b>Find yesterday's screenshot</b>: type a word that appears in the picture.</li></ul>
<h2 id="turn-on">Turn on Mintclip</h2>
<ol class="steps"><li>Open Tidymint and choose <b>TOOLS › Mintclip</b> in the sidebar.</li><li>Click <b>Turn on Mintclip</b>. A paperclip icon appears in the menu bar.</li><li>The first time Mintclip reads the clipboard, macOS asks whether Tidymint may paste from other apps. Allow it. Change it later in <code>System Settings › Privacy &amp; Security</code> (Paste from Other Apps); the Mintclip page has a button that opens it.</li></ol>
<figure class="fig-app"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint's Mintclip page, holding text, links, an image and a colour code" width="1600" height="1050" loading="lazy"><figcaption>The Mintclip list: newest at the top, a preview below.</figcaption></figure>
<h2 id="open">Open the list: 2 ways</h2>
<ul><li>Click the <b>paperclip icon</b> in the menu bar.</li>
<li>Press <b>⌃⌥V</b> (Control, Option, V). Want other keys? On the Mintclip page, under Shortcut, click the keycap and type new keys.</li></ul>
<p>The newest item is at the top. Click outside, press <b>Esc</b> or <b>⌘W</b> to close it. Filling in a long form? Click the <b>pin button</b> next to the search field and the list stays beside your work. Grab the small bar at the top edge to move it. See each trick in a short clip on <a href="{HOME}mintclip-tips/">Mintclip tips</a>.</p>
<h2 id="search">Search and filter</h2>
<ul><li><b>Type to search</b> as soon as the list opens, text in images included: macOS reads it right on your Mac (English and Vietnamese).</li>
<li><b>Filter by kind</b>: All, Text, Link, File, Image.</li>
<li>The <b>filter button</b> next to the search field: by the app you copied from, Today, Last 7 days.</li>
<li><b>Up and down arrows</b> select; the preview below shows the full content, the source app and when you copied it.</li></ul>
<h2 id="paste">Paste</h2>
<ul><li><b>Click an item</b> (or select it and press Return): Mintclip pastes it straight into the app you're using, formatting kept (bold, links, text colour). With Plus, hold <b>⌥</b> and click to paste without formatting. The built-in ways: <a href="{HOME}paste-without-formatting-mac/">how to paste without formatting on Mac</a>.</li>
<li>Pasting directly needs <b>Accessibility</b> permission for Tidymint. Without it the item goes on the clipboard and you press <b>⌘V</b> as usual.</li>
<li>A colour code (like <code>#33AA77</code>) shows a colour dot beside it.</li></ul>
<h2 id="drag">Drag it out</h2>
<p>Drag an item out of the list and drop it somewhere else:</p>
<ul><li>An image becomes a <b>PNG file</b>: drop it in Finder, an email, or on the <a href="{HOME}mintdrop-drop-shelf-mac/">Mintdrop shelf</a>.</li>
<li>Links and text: drop them into another app's text field.</li>
<li>A file item: drop it on the <b>Mintdrop shelf</b> to gather it with other files.</li></ul>
<h2 id="keeps">What Mintclip keeps, what it skips</h2>
<div class="tbl"><table><tr><th>Mintclip keeps</th><th>Mintclip skips</th></tr>
<tr><td>Text, with its formatting, up to 10,000 characters an item (longer text is cut)</td><td>Content an app marks as secret or temporary (the nspasteboard.org convention password managers often use)</td></tr>
<tr><td>Links</td><td>Anything copied while you're using Passwords, 1Password, Bitwarden, KeePassXC and a few other password managers</td></tr>
<tr><td>Paths of files you copied in Finder</td><td>Apps you add to <b>Ignored apps</b></td></tr>
<tr><td>Images (there's a switch to turn this off), each in a file only your user account can read</td><td>Empty text</td></tr></table></div>
<p>Not every app marks its secrets. If you copy something sensitive from an unfamiliar app, delete that item, or add the app to Ignored apps.</p>
<h2 id="delete">Delete</h2>
<ul><li>The <b>X</b> next to an item deletes it.</li>
<li>The <b>Delete</b> menu at the bottom of the list: <b>Last 15 minutes</b>, <b>Last hour</b>, or <b>Everything</b> (asks once more).</li>
<li>On the Mintclip page: <b>Delete items after</b> 1 hour, 24 hours or 7 days; by default nothing is deleted by age, only the oldest items once the list is full.</li>
<li><b>Keep in memory only</b>: nothing is written to disk, and it's gone when Tidymint quits.</li></ul>
<p>The Mintclip page also shows how much space the history takes.</p>
<h2 id="privacy">Privacy</h2>
<p>The history sits in one file on your Mac that only your user account can read. What you copy never leaves your Mac unless you turn on iCloud sync in Plus (off by default), which keeps it in your own iCloud Drive. No Tidymint account needed. The history is not part of the settings backup file. Details: <a href="{HOME}tidymint-privacy/">Does Tidymint send your data anywhere?</a></p>
""",
  faq=[("Does Mintclip keep passwords?", "It skips content password managers mark as secret, and anything copied while you're using popular password managers. An app that marks nothing can't be told apart, which is why you have Ignored apps and Delete last 15 minutes."),
       ("Why does macOS ask about pasting from other apps?", "Since macOS 15.4, macOS asks before an app reads the clipboard without you choosing Paste. Mintclip reads it each time you copy, so it needs this permission."),
       ("⌃⌥V does nothing?", "Another app may hold that shortcut; the Mintclip page says so. Pick other keys under Shortcut.")],
  sources=[("Apple: Search your clipboard history (macOS 26)", "https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26"),
           ("MacRumors: macOS 26.1 adds clipboard history retention options (4 Nov 2025)", "https://www.macrumors.com/2025/11/04/more-spotlight-clipboard-settings-macos-26-1/"),
           ("Apple: NSPasteboard accessBehavior (macOS 15.4 asks before reading the clipboard)", "https://developer.apple.com/documentation/appkit/nspasteboard/accessbehavior-86972"),
           ("nspasteboard.org: marking secret and temporary content", "http://nspasteboard.org/"),
           ("Tidymint privacy policy (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mintclip tips, with short clips", "{HOME}mintclip-tips/"), ('Clipboard managers for Mac compared', '{HOME}clipboard-managers-mac/'), ("Mintdrop: a drop shelf", "{HOME}mintdrop-drop-shelf-mac/"), ("Does Tidymint send your data anywhere?", "{HOME}tidymint-privacy/"), ("Tidymint home", "{HOME}")],
  alt="mintclip-lich-su-clipboard-mac",
))

_MT_KEYS = [("Nửa trái / phải", "Left / right half", "⌃⌥ ← / →"), ("Nửa trên / dưới", "Top / bottom half", "⌃⌥ ↑ / ↓"),
            ("Góc trên trái, trên phải, dưới trái, dưới phải", "Top left, top right, bottom left, bottom right", "⌃⌥ U, I, J, K"),
            ("Phóng to hết", "Maximize", "⌃⌥ Return"), ("Căn giữa", "Center", "⌃⌥ C"), ("Trả về cỡ cũ", "Restore", "⌃⌥ Delete")]
def _mt_table(vi):
    head = "<tr><th>Thao tác</th><th>Phím tắt</th></tr>" if vi else "<tr><th>Action</th><th>Shortcut</th></tr>"
    return '<div class="tbl"><table>' + head + "".join("<tr><td>%s</td><td><code>%s</code></td></tr>" % (a if vi else b, k) for a, b, k in _MT_KEYS) + "</table></div>"

GUIDES.append(dict(
  lang="vi", slug="mintangle-xep-cua-so-mac", topic="start", date="2026-11-22", read="4 phút đọc",
  title="Cách chia đôi màn hình MacBook bằng một phím | Tidymint",
  desc="Cách chia đôi màn hình MacBook bằng Split View có sẵn, hoặc một phím tắt với Mintangle: nửa màn hình, một góc, kéo vào mép. Tắt sẵn, bật mới hỏi quyền.",
  crumb="Mintangle",
  h1="Cách chia đôi màn hình MacBook: hai cửa sổ cạnh nhau",
  tldr="Hai cửa sổ cạnh nhau giúp vừa xem vừa làm, khỏi chuyển qua lại. Bài này chỉ hai cách có sẵn của macOS và cách dùng Mintangle: một phím là nửa màn hình hay một góc, bộ phím giống Rectangle. Mintangle <b>tắt sẵn</b>, bạn bật thì macOS mới hỏi quyền <b>Trợ năng</b>.",
  toc=[("vi-sao","Cách có sẵn của macOS"),("bat","Bật và cấp quyền"),("phim-tat","Phím tắt mặc định"),("keo","Kéo cửa sổ vào mép"),
       ("tuy-chinh","Đổi phím tắt"),("rieng-tu","Quyền Trợ năng dùng để làm gì"),("faq","Câu hỏi thường gặp")],
  body="""<h2 id="vi-sao">Chia đôi màn hình bằng cách có sẵn của macOS</h2>
<p>macOS có hai cách, không cần cài thêm gì:</p>
<ol class="steps"><li><b>Split View:</b> rê con trỏ lên nút xanh lá ở góc trên trái cửa sổ, chọn Toàn màn hình › Bên trái màn hình (Full Screen › Left of Screen) hoặc bên phải, rồi bấm cửa sổ thứ hai ở nửa còn lại. Hai app mở toàn màn hình trong một màn hình nền (Space) mới.</li><li><b>Xếp cửa sổ</b> (từ macOS 15): kéo cửa sổ vào mép trái hoặc phải, dùng menu Cửa sổ, hoặc nhấn Fn-Control kèm phím mũi tên. Cửa sổ vẫn nằm trên màn hình nền đang dùng.</li></ol>
<p>Phím tắt của Apple <b>không có cho 4 góc</b>, và cách xếp cửa sổ không có trên macOS 14. Mintangle bổ sung hai phần đó: một phím là nửa màn hình hay một góc.</p>
<h2 id="bat">Bật và cấp quyền</h2>
<ol class="steps"><li>Trong Tidymint, chọn <b>CÔNG CỤ › Mintangle</b> ở thanh bên, bấm <b>Bật và cấp quyền</b>.</li>
<li>macOS hiện hộp thoại hỏi quyền. Mở <b>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật › Trợ năng</b> (Accessibility), bật công tắc cạnh Tidymint.</li>
<li>Quay lại Tidymint: trang Mintangle tự nhận quyền và bắt đầu chạy.</li></ol>
<figure class="fig-app"><img src="../mintangle.jpg" alt="Trang Mintangle của Tidymint liệt kê phím tắt cho nửa màn hình, góc và vị trí" width="1600" height="1079" loading="lazy"><figcaption>Mọi phím tắt nằm ngay trên trang Mintangle, kèm hình nhỏ cho biết cửa sổ sẽ về đâu.</figcaption></figure>
<h2 id="phim-tat">Phím tắt mặc định</h2>
<p>Mỗi phím tắt đưa cửa sổ đang dùng vào đúng chỗ. ⌃ là Control, ⌥ là Option, ⇧ là Shift, ⌘ là Command.</p>
""" + _mt_table(True) + """
<h2 id="keo">Kéo cửa sổ vào mép</h2>
<div class="tbl"><table><tr><th>Kéo cửa sổ tới</th><th>Cửa sổ thành</th></tr>
<tr><td>Mép trái hoặc phải</td><td>Nửa màn hình bên đó</td></tr><tr><td>Mép trên</td><td>Phóng to hết</td></tr>
<tr><td>Một góc</td><td>1/4 màn hình ở góc đó</td></tr><tr><td>Mép dưới</td><td>Nửa dưới màn hình</td></tr></table></div>
<p>Khung màu bạc hà hiện trước chỗ cửa sổ sẽ nằm.</p>
<p>macOS 15 trở lên cũng có xếp cửa sổ khi kéo vào mép. Để hai cái không chồng nhau, tắt mục <b>Drag windows to left or right edge of screen to tile</b> trong <b>Cài đặt hệ thống › Màn hình nền &amp; Dock</b>. Khi tính năng này của macOS đang bật, trang Mintangle hiện dòng <b>Xếp cửa sổ của macOS cũng đang bật</b> trong phần Kéo vào mép màn hình, kèm nút <b>Mở Cài đặt</b> đưa thẳng tới chỗ đó.</p>
<h2 id="tuy-chinh">Đổi phím tắt</h2>
<ul><li><b>Đổi phím</b>: bấm vào một dòng, gõ tổ hợp mới. Tổ hợp phải có <b>Control hoặc Command</b>, vì từ macOS 15 Apple không nhận phím tắt toàn hệ thống chỉ có Option hay Shift. Phím trùng với phím tắt của macOS thì Mintangle báo và có nút mở cài đặt Bàn phím.</li>
<li><b>Khôi phục mặc định</b> trả bộ phím về như bảng trên.</li></ul>
<p>Xem từng phím trong clip ngắn ở <a href="{HOME}meo-mintangle/">Mẹo Mintangle</a>.</p>
<h2 id="rieng-tu">Quyền Trợ năng dùng để làm gì</h2>
<p>Theo Apple, quyền Trợ năng cho phép app điều khiển máy, và bạn chỉ nên cấp cho app mình tin. Tidymint dùng quyền này để đọc vị trí, kích thước cửa sổ và dời, đổi cỡ chúng: cửa sổ đang mở phía trước khi bạn bấm phím tắt, và cửa sổ dưới con trỏ khi bạn kéo. Tidymint không đọc nội dung cửa sổ, không ghi phím bạn gõ (phím tắt đăng ký với macOS, macOS chỉ báo khi đúng phím của Mintangle được bấm). Vị trí và cỡ cửa sổ không rời máy. Tắt Mintangle, hoặc tắt Tidymint trong Quyền riêng tư &amp; Bảo mật › Trợ năng, lúc nào cũng được. Chi tiết: <a href="{HOME}an-toan/">Tidymint có an toàn không</a>.</p>
""",
  faq=[("Phím tắt không chạy?", "Kiểm tra Tidymint đã được bật trong Quyền riêng tư & Bảo mật › Trợ năng. Nếu trang Mintangle báo phím bị app khác giữ, bấm vào dòng đó để chọn phím khác, hoặc thoát app kia (Rectangle, Magnet)."),
       ("Có cửa sổ không xếp được?", "Một số app đặt cỡ tối thiểu hoặc không cho đổi cỡ, khi đó cửa sổ chỉ được dời, không co lại vừa khung."),
       ("Đã cấp quyền mà vẫn không chạy?", "Vào Quyền riêng tư & Bảo mật › Trợ năng, tắt công tắc Tidymint rồi bật lại, sau đó mở lại Tidymint. macOS đôi khi giữ quyền cũ sau khi app được cập nhật."),
       ("Tắt Mintangle thì sao?", "Phím tắt và kéo xếp ngừng ngay. Quyền Trợ năng vẫn nằm trong Cài đặt cho tới khi bạn tự tắt, Tidymint không dùng tới nó.")],
  sources=[("Apple: Dùng app trong Split View trên Mac", "https://support.apple.com/guide/mac-help/mchl4fbe2921/mac"), ("Apple: Cho phép app trợ năng truy cập máy Mac", "https://support.apple.com/guide/mac-help/mh43185/mac"),
           ("Apple: Xếp cửa sổ trên Mac", "https://support.apple.com/guide/mac-help/mchlef287e5d/mac"),
           ("Apple: Phím tắt xếp cửa sổ", "https://support.apple.com/guide/mac-help/mchl9674d0b0/mac"),
           ("Apple: Cài đặt Màn hình nền & Dock", "https://support.apple.com/guide/mac-help/mchlp1119/mac")],
  related=[("Mẹo Mintangle, có clip ngắn", "{HOME}meo-mintangle/"), ('So sánh app xếp cửa sổ Mac', '{HOME}app-xep-cua-so-mac/'), ("Mintdrop: kệ thả file", "{HOME}mintdrop-ke-tha-file-mac/"), ("Tidymint có gửi dữ liệu đi không?", "{HOME}quyen-rieng-tu-tidymint/"), ("Trang chủ Tidymint", "{HOME}")],
  alt="mintangle-window-tiling-mac",
))

GUIDES.append(dict(
  lang="en", slug="mintangle-window-tiling-mac", topic="start", date="2026-11-22", read="4 min read",
  title="How to Split Screen on Mac, With One Key | Tidymint",
  desc="Split screen on Mac with built-in Split View, or snap windows with one shortcut in Mintangle: halves, corners, drag to an edge. Off until you turn it on.",
  crumb="Mintangle",
  h1="How to Split Screen on Mac: Two Windows Side by Side",
  tldr="Two windows side by side let you read and work without switching back and forth. This guide shows the two built-in ways in macOS, then Mintangle: one key for a half or a corner, with Rectangle-style keys. Mintangle is <b>off by default</b>; macOS asks for <b>Accessibility</b> only when you turn it on.",
  toc=[("why","What macOS already has"),("turn-on","Turn on and grant permission"),("shortcuts","Default shortcuts"),("drag","Drag windows to an edge"),
       ("customize","Change shortcuts"),("privacy","What the Accessibility permission is for"),("faq","FAQ")],
  body="""<h2 id="why">Split screen with what macOS already has</h2>
<p>macOS has two ways, nothing to install:</p>
<ol class="steps"><li><b>Split View:</b> hold the pointer over the green button in the top-left corner of a window, choose Full Screen › Left of Screen or Right of Screen, then click the second window on the other side. Both apps go full screen in a new desktop space.</li><li><b>Tiling</b> (macOS 15 and later): drag a window to the left or right edge, use the Window menu, or press Fn-Control with an arrow key. Windows stay on your current desktop.</li></ol>
<p>Apple's shortcuts have <b>no keys for the four corners</b>, and tiling is not on macOS 14. Mintangle adds both: one key for a half or a corner.</p>
<h2 id="turn-on">Turn on and grant permission</h2>
<ol class="steps"><li>In Tidymint, choose <b>TOOLS › Mintangle</b> in the sidebar and click <b>Turn on and grant permission</b>.</li>
<li>macOS asks for permission. Open <b>System Settings › Privacy &amp; Security › Accessibility</b> and switch Tidymint on.</li>
<li>Back in Tidymint, the Mintangle page picks up the permission and starts working.</li></ol>
<figure class="fig-app"><img src="../mintangle.jpg" alt="The Mintangle page in Tidymint listing shortcuts for halves, corners and position" width="1600" height="1079" loading="lazy"><figcaption>Every shortcut is listed on the Mintangle page, with a small picture of where the window goes.</figcaption></figure>
<h2 id="shortcuts">Default shortcuts</h2>
<p>Each shortcut snaps the front window into place. ⌃ is Control, ⌥ is Option, ⇧ is Shift, ⌘ is Command.</p>
""" + _mt_table(False) + """
<h2 id="drag">Drag windows to an edge</h2>
<div class="tbl"><table><tr><th>Drag the window to</th><th>It becomes</th></tr>
<tr><td>Left or right edge</td><td>That half of the screen</td></tr><tr><td>Top edge</td><td>Maximized</td></tr>
<tr><td>A corner</td><td>A quarter, in that corner</td></tr><tr><td>Bottom edge</td><td>The bottom half</td></tr></table></div>
<p>A mint outline shows where the window will land.</p>
<p>macOS 15 and later also tile when you drag to an edge. To keep the two from overlapping, turn off <b>Drag windows to left or right edge of screen to tile</b> in <b>System Settings › Desktop &amp; Dock</b>. While it is on, the Mintangle page shows <b>macOS window tiling is also on</b> under Drag to screen edges, with an <b>Open Settings</b> button that takes you there.</p>
<h2 id="customize">Change shortcuts</h2>
<ul><li><b>Change a key</b>: click a row and press the new combination. It must include <b>Control or Command</b>, because since macOS 15 Apple refuses system-wide shortcuts that use only Option or Shift. If a key matches a macOS shortcut, Mintangle warns you and offers to open Keyboard settings.</li>
<li><b>Restore defaults</b> puts the keys back as in the table above.</li></ul>
<p>Each shortcut in a short clip: <a href="{HOME}mintangle-tips/">Mintangle tips</a>.</p>
<h2 id="privacy">What the Accessibility permission is for</h2>
<p>Apple says Accessibility lets an app control your Mac, and that you should grant it only to apps you trust. Tidymint uses it to read the position and size of windows and to move or resize them: the front window when you press a shortcut, and the window under the pointer when you drag it. Tidymint does not read what is inside windows, does not record your keystrokes (shortcuts are registered with macOS, which tells Tidymint only when one of its own keys is pressed). Window positions and sizes never leave your Mac. Turn Mintangle off, or switch Tidymint off in Privacy &amp; Security › Accessibility, at any time. Details: <a href="{HOME}safety/">Is Tidymint safe?</a></p>
""",
  faq=[("A shortcut does nothing?", "Check that Tidymint is on in Privacy & Security › Accessibility. If the Mintangle page says a key is taken by another app, click that row to pick another key, or quit the other app (Rectangle, Magnet)."),
       ("Some window will not tile?", "Some apps set a minimum size or cannot be resized; then the window is moved but not shrunk to fit."),
       ("Permission granted but nothing happens?", "In Privacy & Security › Accessibility, switch Tidymint off and on again, then reopen Tidymint. macOS sometimes keeps a stale permission after an app update."),
       ("What happens if I turn Mintangle off?", "Shortcuts and drag tiling stop at once. The Accessibility switch stays in System Settings until you turn it off; Tidymint no longer uses it.")],
  sources=[("Apple: Use apps in Split View on Mac", "https://support.apple.com/guide/mac-help/mchl4fbe2921/mac"), ("Apple: Allow accessibility apps to access your Mac", "https://support.apple.com/guide/mac-help/mh43185/mac"),
           ("Apple: Tile windows on Mac", "https://support.apple.com/guide/mac-help/mchlef287e5d/mac"),
           ("Apple: Window tiling keyboard shortcuts", "https://support.apple.com/guide/mac-help/mchl9674d0b0/mac"),
           ("Apple: Desktop & Dock settings", "https://support.apple.com/guide/mac-help/mchlp1119/mac")],
  related=[("Mintangle tips, with short clips", "{HOME}mintangle-tips/"), ('Window managers for Mac compared', '{HOME}window-manager-mac/'), ("Mintdrop: a drop shelf", "{HOME}mintdrop-drop-shelf-mac/"), ("Does Tidymint send your data anywhere?", "{HOME}tidymint-privacy/"), ("Tidymint home", "{HOME}")],
  alt="mintangle-xep-cua-so-mac",
))

# --- 0.6.0 tool: Mintbar (linked from the home page) ---

GUIDES.append(dict(
  lang="vi", slug="mintbar-gon-thanh-menu-mac", topic="start", date="2026-11-22", read="4 phút đọc",
  title="Gom icon thanh menu Mac vào một nhóm: Mintbar | Tidymint",
  desc="Mintbar gom icon trên thanh menu Mac vào sau một icon nhóm: bấm icon nhóm, các app mở ra ngay bên dưới; bấm một app để mở menu của nó. Miễn phí 2 nhóm, Plus không giới hạn.",
  crumb="Mintbar",
  h1="Menu bar (thanh menu) gọn lại, icon nào cần vẫn chỉ một cú bấm",
  tldr="Mintbar gom nhiều icon trên menu bar (thanh menu) vào sau <b>một icon nhóm do bạn chọn</b>. Bấm icon nhóm, các app mở ra ngay bên dưới; bấm một app để mở menu của nó. Miễn phí <b>2 nhóm, mỗi nhóm 4 app</b>, Plus không giới hạn. Có trong Tidymint từ bản 0.6.0, <b>mặc định tắt</b>. Trên macOS 27, khi bạn bật, macOS mới hỏi quyền Trợ năng và Ghi màn hình.",
  toc=[("khi-nao","Dùng khi nào"),("bat","Bật Mintbar"),("tao-nhom","Tạo nhóm"),("dung","Mở app trong nhóm"),
       ("luu-y","Vài điều cần biết"),("macos-cu","macOS 14 đến 26"),("rieng-tu","Hai quyền dùng để làm gì"),("faq","Câu hỏi thường gặp")],
  body="""<h2 id="khi-nao">Dùng khi nào</h2>
<ul><li><b>Menu bar chật</b>: app nào cài vào cũng thêm một icon, tới lúc icon bị menu của app đang mở che mất.</li>
<li><b>Icon vẫn dùng nhưng muốn gọn</b>: VPN, đồng bộ đám mây, bộ gõ, trợ lý AI.</li>
<li><b>Muốn xếp icon theo việc</b>: một nhóm cho công việc, một nhóm cho kết nối.</li></ul>
<p>Mintbar không tắt app nào. App vẫn chạy như cũ, chỉ có icon của nó lui vào sau icon nhóm.</p>
<figure class="fig-app"><img src="../../mintbar-before.jpg" alt="Menu bar Mac chật kín icon app trước khi dùng Mintbar" width="900" height="60" loading="lazy"><figcaption>Trước: menu bar chật kín icon.</figcaption></figure>
<figure class="fig-app"><img src="../../mintbar-after.jpg" alt="Cùng menu bar khi bật Mintbar: các app nằm sau bốn icon nhóm" width="900" height="60" loading="lazy"><figcaption>Sau: gom vào các nhóm.</figcaption></figure>
<h2 id="bat">Bật Mintbar</h2>
<ol class="steps"><li>Mở Tidymint, ở thanh bên chọn nhóm <b>CÔNG CỤ › Mintbar</b>, bấm <b>Bật Mintbar</b>.</li>
<li>Trên macOS 27, macOS hỏi hai quyền. Mở <b>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật</b>, bật Tidymint ở mục <b>Trợ năng</b> và mục <b>Bản ghi âm thanh hệ thống &amp; màn hình</b>.</li>
<li>Cấp quyền Ghi màn hình xong, mở lại Tidymint.</li></ol>
<p>Tidymint cần nằm trong thư mục <b>Ứng dụng</b> (Applications). Chạy từ chỗ khác, Mintbar sẽ không ẩn gì và trang Mintbar báo rõ lý do.</p>
<h2 id="tao-nhom">Tạo nhóm</h2>
<ol class="steps"><li>Ở mục <b>Nhóm</b>, bấm <b>Thêm nhóm</b>.</li>
<li>Đặt tên và chọn icon cho nhóm: 12 icon miễn phí, Plus có mọi bộ icon và màu riêng.</li>
<li>Bấm <b>Thêm app</b> để thấy đủ danh sách, rồi tick các app muốn gom vào. Icon của các app đó rời menu bar, icon nhóm hiện ra thay chỗ.</li></ol>
<figure class="fig-app"><img src="../mintbar.jpg" alt="Trang Mintbar của Tidymint: danh sách app có icon trên menu bar và hai nhóm AI, Kết nối" width="1600" height="1079" loading="lazy"><figcaption>Trang Mintbar: mỗi app nằm trong nhóm nào, và hai nhóm đang dùng.</figcaption></figure>
<p>Dưới icon nhóm có một hàng chấm nhỏ, mỗi chấm là một app trong nhóm. Một app có thể nằm trong nhiều nhóm.</p>
<h2 id="dung">Mở app trong nhóm</h2>
<ul><li><b>Bấm icon nhóm</b>: các app mở ra ngay bên dưới. Bấm lần nữa, hoặc nhấn Esc, để đóng.</li>
<li><b>Bấm một app vừa mở ra</b>: menu hoặc cửa sổ nhỏ của app đó mở ra. App chưa chạy thì được mở lên.</li>
<li><b>Giữ Option rồi bấm icon nhóm</b>: mở trang Mintbar.</li>
<li><b>Đổi thứ tự icon</b>: giữ ⌘ rồi kéo icon tới chỗ mới. Các cài đặt khác của macOS: <a href="{HOME}tuy-chinh-thanh-menu-mac/">cách tuỳ chỉnh thanh menu trên Mac</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintbar/">Mẹo Mintbar</a>.</li></ul>
<figure class="fig-app"><img src="../../mintbar-fan.jpg" alt="Bấm nhóm Tools, bốn app mở ra ngay dưới menu bar" width="900" height="250" loading="lazy"><figcaption>Bấm icon nhóm: app mở ra ngay bên dưới.</figcaption></figure>
<h2 id="luu-y">Vài điều cần biết</h2>
<ul><li><b>Đồng hồ và Trung tâm điều khiển luôn ở lại</b> trên menu bar, Mintbar không đưa hai mục này vào nhóm.</li>
<li><b>Tập trung, Đang phát, AirDrop và menu người dùng</b>: trên macOS 27, khi Mintbar đang giấu bất kỳ icon nào, macOS tự cất các icon này. Muốn bấm tới chúng, hãy cho vào một nhóm.</li>
<li><b>Icon bạn đã tắt trong Cài đặt hệ thống › Thanh menu</b> thì Mintbar liệt kê riêng ở mục "Đang tắt trong macOS" (là các app đang tắt ở <b>Cho phép trong thanh menu</b>). Tidymint chỉ đọc danh sách này, không sửa cài đặt của macOS.</li>
<li><b>Tắt Mintbar</b>: mọi icon trở lại menu bar ngay.</li></ul>
<h2 id="macos-cu">macOS 14 đến 26</h2>
<p>Các bản macOS này chưa có nhóm. Mintbar thêm một <b>mũi tên</b> và một <b>vạch mảnh</b> vào menu bar: giữ ⌘ rồi kéo các icon muốn ẩn sang bên trái vạch, bấm mũi tên (hoặc ⌃⌥B) để thu gọn hay hiện lại. Cách này không cần quyền nào.</p>
<h2 id="rieng-tu">Hai quyền dùng để làm gì</h2>
<p>Theo Apple, quyền Trợ năng cho phép app điều khiển máy, và bạn chỉ nên cấp cho app mình tin. Trên macOS 27, Mintbar dùng hai quyền như sau:</p>
<ul><li><b>Trợ năng</b>: để biết app nào có icon trên menu bar, icon nằm ở đâu, và để mở icon bạn chọn trong nhóm. Khi mở, Mintbar có thể bấm chuột hộ vào đúng icon đó rồi đưa con trỏ về chỗ cũ. Mintbar không đọc nội dung cửa sổ, không ghi phím bạn gõ.</li>
<li><b>Ghi màn hình</b>: để chụp hình icon menu bar của các app trong nhóm, để nhóm hiện đúng icon đó. Mintbar chỉ chụp đúng ô của icon, lúc icon đang hiện. Hình lưu trên máy bạn, và bị xoá khi app rời nhóm hoặc khi bạn tắt Mintbar.</li></ul>
<p>Hình icon và những gì trên màn hình không rời máy. Chi tiết: <a href="{HOME}quyen-rieng-tu-tidymint/">Tidymint có gửi dữ liệu đi không</a>.</p>
""",
  faq=[("Mintbar gom được bao nhiêu icon?", "Bản miễn phí có 2 nhóm, mỗi nhóm tối đa 4 app. Plus không giới hạn. Một app có thể nằm trong nhiều nhóm."),
       ("Vì sao Mintbar cần quyền Ghi màn hình?", "Để nhóm hiện đúng icon menu bar của từng app. Trên macOS 27, muốn lấy hình icon đó thì cần quyền này. Mintbar chỉ chụp đúng ô của icon trên menu bar. Hình lưu trên máy, bị xoá khi app rời nhóm hoặc khi bạn tắt Mintbar."),
       ("Bật Mintbar xong, icon Tập trung hay Đang phát biến mất?", "Trên macOS 27, khi có icon đang được giấu, macOS tự cất các icon này. Cho chúng vào một nhóm là bấm tới được."),
       ("Mintbar báo chưa ẩn được icon?", "Kiểm tra Tidymint đang nằm trong thư mục Ứng dụng và đã được bật ở cả hai mục Trợ năng, Ghi màn hình. Cấp quyền Ghi màn hình xong cần mở lại Tidymint."),
       ("Tắt Mintbar thì sao?", "Mọi icon trở lại menu bar ngay, hình icon đã chụp bị xoá. Hai quyền vẫn nằm trong Cài đặt hệ thống cho tới khi bạn tự tắt.")],
  sources=[("Apple: Thanh menu trên Mac có gì (giữ Command rồi kéo để đổi thứ tự icon)", "https://support.apple.com/guide/mac-help/mchlp1446/mac"),
           ("Apple: Thay đổi cài đặt Thanh menu trên Mac", "https://support.apple.com/guide/mac-help/mchlad96d366/mac"),
           ("Apple: Cho phép app trợ năng truy cập máy Mac", "https://support.apple.com/guide/mac-help/mh43185/mac"),
           ("Apple: Kiểm soát quyền ghi màn hình và âm thanh hệ thống trên Mac", "https://support.apple.com/guide/mac-help/mchld6aa7d23/mac"),
           ("Chính sách quyền riêng tư của Tidymint (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mẹo Mintbar, có clip ngắn", "{HOME}meo-mintbar/"), ('So sánh app gọn thanh menu', '{HOME}app-gon-thanh-menu-mac/'), ("Cách chia đôi màn hình MacBook", "{HOME}mintangle-xep-cua-so-mac/"), ("Mintdrop: kệ thả file", "{HOME}mintdrop-ke-tha-file-mac/"), ("Tidymint có an toàn không?", "{HOME}an-toan/")],
  alt="mintbar-tidy-menu-bar-mac",
))

GUIDES.append(dict(
  lang="en", slug="mintbar-tidy-menu-bar-mac", topic="start", date="2026-11-22", read="4 min read",
  title="Tidy a Crowded Mac Menu Bar With Groups: Mintbar | Tidymint",
  desc="Mintbar gathers Mac menu bar icons behind one group icon: click the group and its apps open right below, click an app to open its menu. 2 groups free, no limit with Plus.",
  crumb="Mintbar",
  h1="A Tidy Menu Bar, With Every Icon Still One Click Away",
  tldr="Mintbar gathers several menu bar icons behind <b>one group icon you choose</b>. Click the group and its apps open right below; click an app to open its menu. Free: <b>2 groups of 4 apps</b>, no limit with Plus. Part of Tidymint from 0.6.0, <b>off by default</b>. On macOS 27, macOS asks for Accessibility and Screen Recording only when you turn it on.",
  toc=[("when","When to use it"),("turn-on","Turn on Mintbar"),("group","Make a group"),("use","Open an app from a group"),
       ("notes","Good to know"),("older","macOS 14 to 26"),("privacy","What the two permissions are for"),("faq","FAQ")],
  body="""<h2 id="when">When to use it</h2>
<ul><li><b>The menu bar is full</b>: every app adds an icon, until some slide under the menus of the app in front.</li>
<li><b>Icons you still use but want tidied away</b>: a VPN, cloud sync, an input menu, an AI assistant.</li>
<li><b>You want icons sorted by job</b>: one group for work, one for connections.</li></ul>
<p>Mintbar quits nothing. Each app keeps running as before; only its icon moves behind the group icon.</p>
<figure class="fig-app"><img src="../mintbar-before.jpg" alt="Mac menu bar crowded with app icons before Mintbar" width="900" height="60" loading="lazy"><figcaption>Before: a crowded menu bar.</figcaption></figure>
<figure class="fig-app"><img src="../mintbar-after.jpg" alt="The same menu bar with Mintbar on: the apps sit behind four group icons" width="900" height="60" loading="lazy"><figcaption>After: gathered into groups.</figcaption></figure>
<h2 id="turn-on">Turn on Mintbar</h2>
<ol class="steps"><li>Open Tidymint, choose <b>TOOLS › Mintbar</b> in the sidebar, and click <b>Turn on</b>.</li>
<li>On macOS 27, macOS asks for two permissions. Open <b>System Settings › Privacy &amp; Security</b> and switch Tidymint on under <b>Accessibility</b> and under <b>Screen &amp; System Audio Recording</b>.</li>
<li>After allowing Screen Recording, reopen Tidymint.</li></ol>
<p>Tidymint has to be in the <b>Applications</b> folder. From anywhere else Mintbar hides nothing, and its page says why.</p>
<h2 id="group">Make a group</h2>
<ol class="steps"><li>Under <b>Groups</b>, click <b>New group</b>.</li>
<li>Name it and pick an icon: 12 are free, Plus has every icon set and your own colors.</li>
<li>Click <b>Add apps</b> to see the full list, then tick the apps to gather. Their icons leave the menu bar and the group icon takes their place.</li></ol>
<figure class="fig-app"><img src="../mintbar.jpg" alt="The Mintbar page in Tidymint: the apps with a menu bar icon and two groups, AI and Connection" width="1600" height="1079" loading="lazy"><figcaption>The Mintbar page: which group each app is in, and the two groups in use.</figcaption></figure>
<p>A row of small dots under the group icon shows one dot per app. An app can sit in several groups.</p>
<h2 id="use">Open an app from a group</h2>
<ul><li><b>Click the group icon</b>: its apps open right below. Click again, or press Esc, to close.</li>
<li><b>Click one of those apps</b>: its menu or panel opens. An app that is not running is started.</li>
<li><b>Option-click the group icon</b>: opens the Mintbar page.</li>
<li><b>Reorder icons</b>: hold ⌘ and drag an icon to its new place. Other macOS settings: <a href="{HOME}customize-menu-bar-mac/">how to customize the menu bar on Mac</a>. Each trick in a short clip: <a href="{HOME}mintbar-tips/">Mintbar tips</a>.</li></ul>
<figure class="fig-app"><img src="../mintbar-fan.jpg" alt="Clicking the Tools group opens its four apps right below the menu bar" width="900" height="250" loading="lazy"><figcaption>Click a group: its apps open right below.</figcaption></figure>
<h2 id="notes">Good to know</h2>
<ul><li><b>The clock and Control Center always stay</b> in the menu bar. Mintbar never offers them for a group.</li>
<li><b>Focus, Now Playing, AirDrop and the user menu</b>: on macOS 27, while Mintbar hides any icon, macOS puts these away by itself. Add them to a group to reach them.</li>
<li><b>Icons you switched off in System Settings › Menu Bar</b> are listed apart, under "Off in macOS". Tidymint only reads that list and never changes macOS settings.</li>
<li><b>Turn Mintbar off</b> and every icon is back in the menu bar at once.</li></ul>
<h2 id="older">macOS 14 to 26</h2>
<p>These versions have no groups. Mintbar adds an <b>arrow</b> and a <b>thin line</b> to the menu bar: hold ⌘ and drag the icons to hide to the left of the line, then click the arrow (or press ⌃⌥B) to hide or show them. This way needs no permission.</p>
<h2 id="privacy">What the two permissions are for</h2>
<p>Apple says Accessibility lets an app control your Mac, and that you should grant it only to apps you trust. On macOS 27, Mintbar uses the two permissions like this:</p>
<ul><li><b>Accessibility</b>: to see which apps have a menu bar icon and where it is, and to open the icon you pick from a group. To open it, Mintbar may click that icon for you and then puts the pointer back. It does not read what is inside windows and does not record the keys you type.</li>
<li><b>Screen Recording</b>: to take a picture of the menu bar icon of each app in a group, so the group shows that same icon. Only the icon's own slot is captured, and only while the icon is in view. The pictures stay on your Mac and are deleted when the app leaves the group or when you turn Mintbar off.</li></ul>
<p>Icon pictures and what is on your screen never leave your Mac. More: <a href="{HOME}tidymint-privacy/">Does Tidymint send your data anywhere?</a></p>
""",
  faq=[("How many icons can Mintbar gather?", "The free version has 2 groups of up to 4 apps each. Plus has no limit. An app can sit in several groups."),
       ("Why does Mintbar need Screen Recording?", "So the group can show each app's own menu bar icon. On macOS 27, getting that picture takes this permission. Mintbar captures only the icon's slot in the menu bar. The pictures stay on your Mac and are deleted when the app leaves the group or when you turn Mintbar off."),
       ("Focus or Now Playing disappeared after I turned Mintbar on?", "On macOS 27, while any icon is hidden, macOS puts these icons away by itself. Add them to a group and you can reach them again."),
       ("Mintbar says it could not hide the icons?", "Check that Tidymint is in the Applications folder and switched on under both Accessibility and Screen Recording. After allowing Screen Recording, reopen Tidymint."),
       ("What happens if I turn Mintbar off?", "Every icon returns to the menu bar at once and the icon pictures are deleted. The two permission switches stay in System Settings until you turn them off yourself.")],
  sources=[("Apple: What's in the menu bar on Mac? (hold Command and drag to rearrange)", "https://support.apple.com/guide/mac-help/mchlp1446/mac"),
           ("Apple: Change Menu Bar settings on Mac", "https://support.apple.com/guide/mac-help/mchlad96d366/mac"),
           ("Apple: Allow accessibility apps to access your Mac", "https://support.apple.com/guide/mac-help/mh43185/mac"),
           ("Apple: Control access to screen and system audio recording on Mac", "https://support.apple.com/guide/mac-help/mchld6aa7d23/mac"),
           ("Tidymint privacy policy (PRIVACY.md)", "https://github.com/HaiTrung-Workspace/tidymint/blob/main/PRIVACY.md")],
  related=[("Mintbar tips, with short clips", "{HOME}mintbar-tips/"), ('Menu bar apps compared', '{HOME}menu-bar-apps-mac/'), ("How to split screen on Mac", "{HOME}mintangle-window-tiling-mac/"), ("Mintdrop: a drop shelf", "{HOME}mintdrop-drop-shelf-mac/"), ("Is Tidymint safe?", "{HOME}safety/")],
  alt="mintbar-gon-thanh-menu-mac",
))

# Google Drive for desktop: .gsheet/.gdoc are links; recovering files deleted forever (07/12/2026)
GUIDES.extend([
dict(
  lang="en", slug="recover-deleted-google-drive-files", topic="disk", date="2026-12-07", read="7 min read",
  title="Recover Permanently Deleted Google Drive Files | Tidymint",
  desc="Your .gsheet and .gdoc files on a Mac are only links. Check before cleaning Google Drive, export real copies, and request file recovery within 25 days.",
  crumb="Recover deleted Google Drive files",
  h1="Deleted Google Drive files by mistake? How to get them back",
  tldr="On a Mac, the .gsheet, .gdoc and .gslides files in your Google Drive folder are tiny links, not your data, so copying them to another drive is not a backup. This guide shows how to check before you clean, how to make real copies, and how to ask Google to recover files deleted forever.",
  toc=[("what","What a .gsheet file really is"),("story","A real cleanup that went wrong"),("why","Why copying the Drive folder isn't a backup"),
       ("check","Check before you clean"),("export","Make real copies of Google files"),("recover","Deleted forever? Request file recovery"),
       ("space","Free up space without deleting Drive files"),("tidymint","Where Tidymint stands"),("faq","FAQ")],
  body="""
<h2 id="what">What a .gsheet file really is</h2>
<p>Google Drive for desktop shows your Google Docs, Sheets and Slides as files ending in <code>.gdoc</code>, <code>.gsheet</code> and <code>.gslides</code>. Google calls them <b>small shortcut files</b> that open in your browser. The document itself stays on Google's servers.</p>
<p>On our test Mac, each one was 180 to 324 bytes. Open one in a text editor and you find only an ID, a key and an email address. No cells, no formulas, no text.</p>

<h2 id="story">A real cleanup that went wrong</h2>
<p>This happened in early December 2026 (names and details removed). To free up space, a Google Drive folder was copied to an external SSD. The folder was then deleted on Drive and the Drive trash was emptied. It held 216 Google files, one of them an important spreadsheet.</p>
<p>The copy on the SSD looked complete: same names, same folders. But every <code>.gsheet</code> in it pointed to a file that no longer existed. Part of the data first came back from an older Google Takeout export, and a recovery request went to Google.</p>
<p><b>Update:</b> Google restored the files. With the data back, the account went over its storage plan, and Google added temporary storage for 14 days to sort it out. If this happens to you, use those days to export what you need or make room.</p>

<h2 id="why">Why copying the Drive folder isn't a backup</h2>
<ul>
<li><b>The copy holds links, not data.</b> Google says these shortcut files point to cloud documents, so they can't be backed up or copied with third-party sync tools.</li>
<li><b>Sync goes both ways.</b> In Google's words: if you edit, delete or move a file in one location, the same change happens in the other. Move a file out of the Drive folder, or delete the folder, and it leaves Drive too.</li>
<li><b>The trash has a timer.</b> Files deleted from Drive for desktop go to the Drive trash and are deleted forever after 30 days. Empty the trash and they go at once.</li>
</ul>
<div class="warn"><p>PDFs, photos and Word files in Drive are real files and do copy. Only Google's own formats (Docs, Sheets, Slides, Forms, My Maps) are links.</p></div>

<h2 id="check">Check before you clean</h2>
<ol class="steps">
<li>Open <b>Terminal</b> (in <b>Applications › Utilities</b>).</li>
<li>Paste this line and press Return. It only counts files and changes nothing:<br><code>find ~/Library/CloudStorage/GoogleDrive-* \\( -name '*.gsheet' -o -name '*.gdoc' -o -name '*.gslides' \\) 2&gt;/dev/null | wc -l</code></li>
<li>Any number above 0 means your Drive has Google files that only exist online. Make real copies first (next section), then move or delete.</li>
</ol>
<p>To check a copy you already made, swap the path for the copy's folder, for example <code>/Volumes/MySSD/Drive-copy</code>. If the count is above 0 there, those files are links, not backups.</p>

<h2 id="export">Make real copies of Google files</h2>
<p><b>A few files:</b> on drive.google.com, right-click the file and choose <b>Download</b>. Google Docs, Sheets and Slides can be saved as <code>.docx</code>, <code>.xlsx</code> and <code>.pptx</code>, which hold the actual content.</p>
<p><b>Everything at once:</b> use Google Takeout.</p>
<ol class="steps">
<li>Go to <code>takeout.google.com</code> and sign in with the Drive account.</li>
<li>Select only <b>Drive</b>.</li>
<li>In the Drive options, choose the format for Docs, Sheets and Slides (for example <code>.docx</code>, <code>.xlsx</code>, <code>.pptx</code>).</li>
<li>Create the export and download it. Open a few spreadsheets to check the data is really there.</li>
</ol>
<p>Google says Takeout downloads files that haven't been deleted. So export <b>before</b> you clean, not after.</p>

<h2 id="recover">Deleted forever? Request file recovery</h2>
<p>First, look in the trash on drive.google.com. Anything still there comes back with <b>Restore</b>.</p>
<p>If the trash was already emptied, Google has a recovery request. These are the steps as we went through them on 7 December 2026, with a personal account:</p>
<ol class="steps">
<li>Open Google's help page <b>Recover a deleted file in Google Drive</b> (<code>support.google.com/drive/answer/1716222</code>). Sign in with the account that owned the files: the request only shows when you are signed in.</li>
<li>A page titled <b>Unlock Secure File Recovery with Identity Verification</b> appears. Continue.</li>
<li>At the question that starts with <b>Were you able to find</b>, answer <b>No</b>.</li>
<li>Read the page <b>Review file recovery limitations</b>, then click <b>Request file recovery</b>.</li>
<li>You get a case number on screen and a confirmation email. The email asks you not to empty your Google Drive trash while the request is open.</li>
</ol>
<p>The limitations page we saw listed, in short:</p>
<ul>
<li>Request within <b>25 days</b> of the files being deleted forever.</li>
<li>Only files <b>you own</b>. Files someone shared with you need their owner to ask.</li>
<li>Only files deleted from the Drive trash.</li>
<li>Gmail and Google Photos are not covered.</li>
</ul>
<p><b>Work or school account?</b> Ask your admin. Google's admin help says admins can restore Drive items within 25 days after a user empties the trash, by date range rather than file by file. After that, Google purges the data.</p>
<p>A request is not a promise. While you wait, look for other copies: old Takeout exports, files you sent by email, copies a colleague still has.</p>

<h2 id="space">Free up space without deleting Drive files</h2>
<p>If Google Drive takes too much room on your Mac, change how it syncs instead of deleting the folder.</p>
<ul>
<li><b>Stream instead of mirror.</b> Google says streaming uses almost no computer space, while mirroring downloads a full copy. You can switch in Drive for desktop's settings.</li>
<li><b>Let sync finish first.</b> In mirror mode, Google warns that deleting a local folder before changes upload loses those changes.</li>
</ul>

<h2 id="tidymint">Where Tidymint stands</h2>
<p>Google Drive is one place Tidymint's cleaning tools stay out of. You can check it in the code that does the cleaning.</p>
<ul>
<li>No cleaning page lists files inside <code>~/Library/CloudStorage</code>, where Google Drive, OneDrive and Dropbox keep their folders.</li>
<li><b>Space Lens</b> skips that folder, so it never shows up as something to delete.</li>
<li>The <b>Cloud</b> page shows how much space each Drive account takes on your Mac, with <b>Show in Finder</b>. It removes local downloads only for iCloud, never Google Drive files.</li>
<li>Everything Tidymint cleans always goes to the Trash first.</li>
</ul>
<p>Tidymint does not back up or recover Google files. For that, use Takeout and Google's recovery request above.</p>
{CTA}
""",
  faq=[("What is a .gsheet file?", "A small shortcut file that Google Drive for desktop creates for each Google Sheet. It holds an ID and opens the sheet in your browser. The data stays on Google's servers."),
       ("Can I delete .gsheet or .gdoc files to free up space?", "There is nothing to gain: each is under 1 KB. Deleting one inside the Drive folder also deletes the real Google file."),
       ("How long do I have to recover permanently deleted Google Drive files?", "25 days. Google's admin help gives 25 days after the trash is emptied for work and school accounts, and the personal recovery request we used on 7 December 2026 gave the same window. Ask as soon as you notice."),
       ("Is a Google Takeout export a real backup?", "Yes, if your Docs, Sheets and Slides come out as .docx, .xlsx and .pptx files. Open a few to check. Takeout can't export files that were already deleted.")],
  sources=[("Google Workspace: Set up Drive for desktop (Docs, Sheets and Slides pointer files)", "https://knowledge.workspace.google.com/admin/drive/set-up-drive-for-desktop-for-your-organization"),
           ("Google: Install Drive for desktop (sync between cloud and computer)", "https://support.google.com/a/users/answer/13022292"),
           ("Google: Stream and mirror files with Drive for desktop", "https://support.google.com/drive/answer/10838124"),
           ("Google: Recover a deleted file in Google Drive", "https://support.google.com/drive/answer/1716222"),
           ("Google Workspace: Recover deleted files and folders for Drive users (admins, 25 days)", "https://knowledge.workspace.google.com/admin/drive/recover-deleted-files-and-folders-for-drive-users"),
           ("Google: Export your data from Google Docs, Sheets, Slides and Drive", "https://support.google.com/drive/answer/9759608"),
           ("Google Developers: Export formats for Google Workspace documents", "https://developers.google.com/workspace/drive/api/guides/ref-export-formats"),
           ("Google: Download a file", "https://support.google.com/drive/answer/2423534")],
  related=[("How to free up space on Mac", "{HOME}free-up-space-mac/"), ("Why your Mac keeps filling up", "{HOME}mac-storage-keeps-filling-up/"), ("Is Tidymint safe?", "{HOME}safety/")],
  alt="khoi-phuc-file-google-drive-da-xoa",
),
dict(
  lang="vi", slug="khoi-phuc-file-google-drive-da-xoa", topic="disk", date="2026-12-07", read="7 phút đọc",
  title="Khôi phục file Google Drive đã xoá vĩnh viễn | Tidymint",
  desc="File .gsheet, .gdoc trên Mac chỉ là đường dẫn. Cách kiểm trước khi dọn Google Drive, xuất bản sao thật và gửi yêu cầu khôi phục file trong 25 ngày.",
  crumb="Khôi phục file Google Drive",
  h1="Lỡ xoá file Google Drive? Cách lấy lại và cách tránh từ đầu",
  tldr="Trên Mac, file .gsheet, .gdoc, .gslides trong thư mục Google Drive chỉ là đường dẫn, không chứa dữ liệu, nên chép sang ổ khác không phải là sao lưu. Bài này chỉ cách kiểm trước khi dọn, cách xuất bản sao thật và cách nhờ Google khôi phục file đã xoá vĩnh viễn.",
  toc=[("what","File .gsheet thật ra là gì"),("story","Một lần dọn ổ có thật"),("why","Vì sao chép thư mục Drive không phải sao lưu"),
       ("check","Kiểm trước khi dọn"),("export","Xuất bản sao thật của file Google"),("recover","Đã xoá vĩnh viễn? Gửi yêu cầu khôi phục"),
       ("space","Giải phóng dung lượng mà không xoá file Drive"),("tidymint","Tidymint làm gì với Google Drive"),("faq","Hỏi đáp")],
  body="""
<h2 id="what">File .gsheet thật ra là gì</h2>
<p>Google Drive for desktop hiện Google Docs, Sheets, Slides thành file đuôi <code>.gdoc</code>, <code>.gsheet</code>, <code>.gslides</code>. Google gọi chúng là <b>file lối tắt nhỏ</b>, bấm vào thì mở trong trình duyệt. Tài liệu thật vẫn nằm trên máy chủ Google.</p>
<p>Trên máy Mac chúng tôi đo, mỗi file chỉ 180 tới 324 byte. Mở bằng trình soạn chữ chỉ thấy một mã số, một khoá và một địa chỉ email. Không có ô, không công thức, không chữ nào của tài liệu.</p>

<h2 id="story">Một lần dọn ổ có thật</h2>
<p>Chuyện xảy ra đầu tháng 12/2026 (đã bỏ tên và chi tiết riêng). Để lấy lại dung lượng, một thư mục Google Drive được chép sang SSD rời. Sau đó thư mục bị xoá trên Drive và thùng rác Drive được dọn sạch. Trong đó có 216 file Google, gồm một bảng tính quan trọng.</p>
<p>Bản chép trên SSD trông đầy đủ: đúng tên, đúng thư mục. Nhưng mọi file <code>.gsheet</code> đều trỏ tới file không còn tồn tại. Một phần dữ liệu lấy lại trước từ bản Google Takeout cũ, và yêu cầu khôi phục đã gửi Google.</p>
<p><b>Cập nhật:</b> Google đã khôi phục được file. Dữ liệu về lại làm tài khoản vượt dung lượng của gói, và Google cho thêm dung lượng tạm trong 14 ngày để xử lý. Gặp trường hợp này, hãy tranh thủ 14 ngày đó để xuất bản sao hoặc dọn bớt.</p>

<h2 id="why">Vì sao chép thư mục Drive không phải sao lưu</h2>
<ul>
<li><b>Bản chép chỉ có đường dẫn.</b> Google ghi rõ file lối tắt này trỏ tới tài liệu trên mây, nên công cụ đồng bộ bên thứ ba không sao lưu hay chép được.</li>
<li><b>Đồng bộ hai chiều.</b> Theo Google, sửa, xoá hay dời file ở một nơi thì nơi kia đổi theo. Dời file ra khỏi thư mục Drive, hay xoá cả thư mục, là file rời khỏi Drive luôn.</li>
<li><b>Thùng rác có hạn.</b> File xoá từ Drive for desktop vào thùng rác Drive, 30 ngày sau bị xoá vĩnh viễn. Dọn thùng rác thì mất ngay.</li>
</ul>
<div class="warn"><p>File PDF, ảnh, Word trong Drive là file thật, chép được bình thường. Chỉ định dạng riêng của Google (Docs, Sheets, Slides, Forms, My Maps) là đường dẫn.</p></div>

<h2 id="check">Kiểm trước khi dọn</h2>
<ol class="steps">
<li>Mở <b>Terminal</b> (trong <b>Ứng dụng › Tiện ích</b>).</li>
<li>Dán dòng này rồi nhấn Return. Lệnh chỉ đếm file, không thay đổi gì:<br><code>find ~/Library/CloudStorage/GoogleDrive-* \\( -name '*.gsheet' -o -name '*.gdoc' -o -name '*.gslides' \\) 2&gt;/dev/null | wc -l</code></li>
<li>Ra số lớn hơn 0 nghĩa là Drive của bạn có file Google chỉ nằm trên mây. Xuất bản sao thật trước (mục dưới), rồi mới dời hay xoá.</li>
</ol>
<p>Muốn kiểm bản đã chép, đổi đường dẫn thành thư mục bản chép, ví dụ <code>/Volumes/MySSD/Drive-copy</code>. Ra số lớn hơn 0 thì các file đó chỉ là đường dẫn, không phải bản sao lưu.</p>

<h2 id="export">Xuất bản sao thật của file Google</h2>
<p><b>Vài file:</b> trên drive.google.com, chuột phải vào file, chọn <b>Download</b> (Tải xuống). Google Docs, Sheets, Slides lưu được thành <code>.docx</code>, <code>.xlsx</code>, <code>.pptx</code>, các file này chứa nội dung thật.</p>
<p><b>Cả Drive một lần:</b> dùng Google Takeout.</p>
<ol class="steps">
<li>Vào <code>takeout.google.com</code>, đăng nhập đúng tài khoản Drive.</li>
<li>Chỉ chọn <b>Drive</b>.</li>
<li>Trong tuỳ chọn của Drive, chọn định dạng cho Docs, Sheets, Slides (ví dụ <code>.docx</code>, <code>.xlsx</code>, <code>.pptx</code>).</li>
<li>Tạo bản xuất rồi tải về. Mở thử vài bảng tính để chắc dữ liệu có thật.</li>
</ol>
<p>Google ghi Takeout chỉ tải file chưa bị xoá. Vì vậy hãy xuất <b>trước</b> khi dọn, không phải sau.</p>

<h2 id="recover">Đã xoá vĩnh viễn? Gửi yêu cầu khôi phục</h2>
<p>Trước hết, xem thùng rác trên drive.google.com. File còn trong đó thì bấm <b>Restore</b> (Khôi phục) là về.</p>
<p>Nếu thùng rác đã dọn, Google có form yêu cầu khôi phục. Đây là các bước chúng tôi đi thật ngày 07/12/2026, với tài khoản cá nhân:</p>
<ol class="steps">
<li>Mở trang trợ giúp <b>Recover a deleted file in Google Drive</b> (<code>support.google.com/drive/answer/1716222</code>). Đăng nhập đúng tài khoản sở hữu file: form chỉ hiện khi đã đăng nhập.</li>
<li>Trang <b>Unlock Secure File Recovery with Identity Verification</b> hiện ra. Bấm tiếp tục.</li>
<li>Ở câu hỏi bắt đầu bằng <b>Were you able to find</b>, chọn <b>No</b>.</li>
<li>Đọc trang <b>Review file recovery limitations</b>, rồi bấm <b>Request file recovery</b>.</li>
<li>Màn hình hiện mã hồ sơ, kèm email xác nhận. Email dặn không dọn thùng rác Google Drive trong lúc chờ xử lý.</li>
</ol>
<p>Trang giới hạn chúng tôi thấy ghi tóm tắt như sau:</p>
<ul>
<li>Gửi yêu cầu trong <b>25 ngày</b> kể từ khi file bị xoá vĩnh viễn.</li>
<li>Chỉ file <b>bạn sở hữu</b>. File người khác chia sẻ thì chủ file phải gửi yêu cầu.</li>
<li>Chỉ file đã xoá khỏi thùng rác Drive.</li>
<li>Không áp dụng cho Gmail và Google Photos.</li>
</ul>
<p><b>Tài khoản công ty hoặc trường học?</b> Nhờ quản trị viên. Trợ giúp quản trị của Google ghi quản trị viên khôi phục được trong 25 ngày sau khi người dùng dọn thùng rác, theo khoảng ngày chứ không chọn từng file. Quá hạn đó, Google xoá hẳn khỏi hệ thống.</p>
<p>Gửi yêu cầu không có nghĩa chắc chắn lấy lại. Trong lúc chờ, tìm thêm bản khác: bản Takeout cũ, file từng gửi qua email, bản đồng nghiệp còn giữ.</p>

<h2 id="space">Giải phóng dung lượng mà không xoá file Drive</h2>
<p>Google Drive chiếm nhiều chỗ trên Mac thì đổi cách đồng bộ, đừng xoá thư mục.</p>
<ul>
<li><b>Chuyển sang Stream thay vì Mirror.</b> Google ghi chế độ Stream gần như không tốn dung lượng máy, còn Mirror tải về bản đầy đủ. Đổi trong cài đặt của Drive for desktop.</li>
<li><b>Đợi đồng bộ xong.</b> Ở chế độ Mirror, Google cảnh báo xoá thư mục trên máy trước khi thay đổi kịp tải lên thì mất phần thay đổi đó.</li>
</ul>

<h2 id="tidymint">Tidymint làm gì với Google Drive</h2>
<p>Google Drive là chỗ các công cụ dọn của Tidymint không đụng tới. Bạn tự kiểm được trong mã phần dọn dẹp công khai.</p>
<ul>
<li>Không trang dọn nào liệt kê file trong <code>~/Library/CloudStorage</code>, nơi Google Drive, OneDrive, Dropbox đặt thư mục.</li>
<li><b>Bản đồ ổ đĩa</b> bỏ qua thư mục này, nên nó không bao giờ hiện ra như thứ để xoá.</li>
<li>Trang <b>Dữ liệu đám mây</b> cho xem mỗi tài khoản Drive chiếm bao nhiêu trên máy, kèm nút <b>Mở trong Finder</b>. Nút gỡ bản trên máy chỉ có cho iCloud, không bao giờ cho file Google Drive.</li>
<li>Mọi thứ Tidymint dọn luôn vào Thùng rác trước.</li>
</ul>
<p>Tidymint không sao lưu hay khôi phục file Google. Việc đó dùng Takeout và form khôi phục của Google ở trên.</p>
{CTA}
""",
  faq=[("File .gsheet là gì?", "Là file lối tắt nhỏ Google Drive for desktop tạo cho mỗi Google Sheet. File chứa một mã số và mở bảng tính trong trình duyệt. Dữ liệu vẫn nằm trên máy chủ Google."),
       ("Xoá file .gsheet, .gdoc có giải phóng dung lượng không?", "Không đáng kể: mỗi file chưa tới 1 KB. Xoá file trong thư mục Drive còn xoá luôn file Google thật."),
       ("Có bao lâu để khôi phục file Google Drive đã xoá vĩnh viễn?", "25 ngày. Trợ giúp quản trị của Google ghi 25 ngày sau khi dọn thùng rác với tài khoản công ty, trường học; form khôi phục cá nhân chúng tôi dùng ngày 07/12/2026 cũng ghi 25 ngày. Phát hiện là gửi ngay."),
       ("Bản Google Takeout có phải sao lưu thật không?", "Có, nếu Docs, Sheets, Slides xuất ra thành file .docx, .xlsx, .pptx. Mở thử vài file để chắc. Takeout không xuất được file đã bị xoá.")],
  sources=[("Google Workspace: Thiết lập Drive for desktop (file lối tắt Docs, Sheets, Slides)", "https://knowledge.workspace.google.com/admin/drive/set-up-drive-for-desktop-for-your-organization"),
           ("Google: Cài Drive for desktop (đồng bộ giữa mây và máy)", "https://support.google.com/a/users/answer/13022292"),
           ("Google: Stream và Mirror trong Drive for desktop", "https://support.google.com/drive/answer/10838124"),
           ("Google: Khôi phục file đã xoá trong Google Drive", "https://support.google.com/drive/answer/1716222"),
           ("Google Workspace: Quản trị viên khôi phục file Drive (25 ngày)", "https://knowledge.workspace.google.com/admin/drive/recover-deleted-files-and-folders-for-drive-users"),
           ("Google: Xuất dữ liệu Docs, Sheets, Slides, Drive", "https://support.google.com/drive/answer/9759608"),
           ("Google Developers: Định dạng xuất của tài liệu Google Workspace", "https://developers.google.com/workspace/drive/api/guides/ref-export-formats"),
           ("Google: Tải file xuống", "https://support.google.com/drive/answer/2423534")],
  related=[("Giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/"), ("Vì sao Mac tự đầy ổ", "{HOME}mac-tu-day-o/"), ("Tidymint có an toàn không?", "{HOME}an-toan/")],
  alt="recover-deleted-google-drive-files",
),

dict(
  lang="en", slug="stop-apps-opening-at-startup-mac", topic="disk", date="2026-12-18", read="5 min read", layout="A",
  title="How to Stop Apps Opening at Startup on Mac (2026) | Tidymint",
  desc="Stop apps from opening when your Mac starts: remove login items, turn off background activity, stop windows reopening and check launch agents.",
  crumb="Stop apps opening at startup",
  h1="How to Stop Apps From Opening at Startup on Mac",
  dek="Stop apps from opening by themselves every time you log in. How to remove login items, turn off background activity, keep windows from reopening and check the launch agents macOS doesn't list.",
  side="See every helper that starts with your Mac, and who signed it.",
  tldr="", toc=[("login-items","Remove apps from Open at Login"),("background","Turn off background activity"),("reopen","Stop windows reopening after a restart"),("tidymint","Check launch agents with Tidymint"),("faq","FAQ")],
  howto=("Stop an app from opening at login on Mac", ["Choose Apple menu, System Settings, then click General.", "Click Login Items &amp; Extensions.", "Under Open at Login, select the app.", "Click the minus button below the list."]),
  body="""
<p>You turn on your Mac to check one email, and five apps open before you can click anything. Some sit in the menu bar, others open a window you close every morning.</p>
<p class="answer"><b>The short answer:</b> open <b>System Settings → General → Login Items &amp; Extensions</b>, select the app under <b>Open at Login</b> and click <kbd>−</kbd>. To stop an app working while it's closed, turn it off under <b>App Background Activity</b>. To keep apps from reopening after a restart, untick <b>Reopen windows when logging back in</b>.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>What it stops</th><th>Note</th></tr>
<tr><td>Open at Login</td><td>Apps that open when you log in</td><td>Built into macOS</td></tr>
<tr><td>App Background Activity</td><td>Tasks an app runs while it's closed</td><td>Built into macOS</td></tr>
<tr><td>Reopen windows checkbox</td><td>Apps that were open when you restarted</td><td>Asked at each restart</td></tr>
<tr><td>Tidymint Startup Items</td><td>Launch agents, with who signed them</td><td>Removes items in your account</td></tr></table></div>

<h2 id="login-items">Remove apps from Open at Login</h2>
<p>This is where most apps that open at startup live. The list is in System Settings.</p>
<ol>
<li>Choose <b>Apple menu → System Settings</b>, then click <b>General</b>.</li>
<li>Click <b>Login Items &amp; Extensions</b>. You may need to scroll down.</li>
<li>Under <b>Open at Login</b>, select the app.</li>
<li>Click <kbd>−</kbd> below the list.</li>
</ol>
<p>The app stays installed. It just stops opening when you log in. To bring it back, click <kbd>+</kbd> and choose the app.</p>
<h3>Check the app's own setting</h3>
<p>Some apps have their own setting to open when you log in. If an app keeps coming back, look in its settings for an option like <b>Open at login</b> and turn it off.</p>

<h2 id="background">Turn off background activity</h2>
<p>Some apps run tasks even when they aren't open, such as checking for updates or syncing data. They are listed under <b>App Background Activity</b>, on the same page.</p>
<ol>
<li>Open <b>System Settings → General → Login Items &amp; Extensions</b>.</li>
<li>Under <b>App Background Activity</b>, turn off the app.</li>
</ol>
<p>The app then does that work only while it's open. Leave it on for apps you rely on to sync, such as a cloud drive.</p>
<div class="ptip"><p><b>Pro tip:</b> to skip every login item just once, hold <kbd>Shift</kbd> while you click <b>Log In</b>, and let go when the Dock appears. Your settings don't change.</p></div>

<h2 id="reopen">Stop windows reopening after a restart</h2>
<p>Apps you had open when you shut down can come back on their own, even if they aren't login items.</p>
<ol>
<li>Choose <b>Apple menu → Restart</b>, <b>Shut Down</b> or <b>Log Out</b>.</li>
<li>In the dialog, untick <b>Reopen windows when logging back in</b>.</li>
</ol>
<p>If your Mac restarts without asking, or you hold <kbd>Option</kbd> while choosing the command, it uses your last choice.</p>
<h3>Stop an app reopening its old windows</h3>
<p>In <b>System Settings → Desktop &amp; Dock</b>, turn on <b>Close windows when quitting an application</b>. Apps then open with no old windows.</p>

<h2 id="tidymint">Check launch agents with Tidymint</h2>
<p>Some apps install launch agents: small files that tell macOS to start a helper when you log in. They aren't in the Open at Login list, and they can stay behind after the app is gone. Tidymint shows them in one list.</p>
<ol>
<li>In Tidymint, click <b>Startup Items</b> in the sidebar, under <b>Advanced</b>.</li>
<li>Check each item: who signed it, whether it's running, and <b>App removed</b> when its app is gone.</li>
<li>Tick the items under <b>Your account</b> you don't want, then click <b>Remove selected</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../startup.jpg" alt="Startup Items in Tidymint: each helper with who signed it, and tags on the one worth a look" width="1600" height="1079" loading="lazy"><figcaption>Startup Items in Tidymint: each helper with who signed it, and tags on anything worth a look.</figcaption></figure>
<p>Tidymint stops each item and moves its file to the Trash. The app itself isn't touched, and an app that still needs its item creates it again the next time it opens.</p>
<p>Items under <b>All users</b> need an admin password, so Tidymint only lists them: remove those from the app that installed them. Tidymint isn't antivirus. It shows the facts and you decide; for a second opinion, KnockKnock is free and open source.</p>
""",
  faq=[("How do I stop apps from opening at startup on Mac?", "Open System Settings, General, Login Items &amp; Extensions. Select the app under Open at Login and click the minus button. Also untick Reopen windows when logging back in when you restart."),
       ("Is it safe to remove login items?", "Yes. Removing a login item only stops the app opening by itself. The app stays installed, and you can add it back with the plus button in the same list."),
       ("Why does an app still open after I removed it?", "It may have its own setting to open at login, or it may have installed other software that starts it, such as a launch agent. Check the app's settings, then Startup Items in Tidymint."),
       ("What is App Background Activity?", "It lets an app do tasks while it isn't open, such as checking for updates or syncing data. Turn an app off there and it does that work only while it's open.")],
  sources=[("Apple: Open items automatically when you log in on Mac", "https://support.apple.com/guide/mac-help/mh15189/mac"),
           ("Apple: Change Login Items &amp; Extensions settings on Mac", "https://support.apple.com/guide/mac-help/mtusr003/mac"),
           ("Apple: Prevent apps and windows from reopening on Mac", "https://support.apple.com/en-us/102318"),
           ("Apple Platform Deployment: Manage login items and background tasks on Mac", "https://support.apple.com/guide/deployment/depdca572563/web"),
           ("Apple Developer: Creating Launch Daemons and Agents", "https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatinglaunchdJobs.html")],
  related=[],
  more=[("How to uninstall apps on Mac completely", "{HOME}uninstall-apps-mac/", "Delete an app and the settings and caches it leaves behind."),
        ("Do RAM cleaners help a Mac?", "{HOME}free-up-ram-mac/", "What memory pressure tells you, and what actually helps."),
        ("Why your Mac keeps filling up on its own", "{HOME}mac-storage-keeps-filling-up/", "Six things that quietly eat space, and how to stop each one."),
        ("How to clear cache on Mac", "{HOME}clear-cache-mac/", "What is safe to delete in your caches, and what to leave alone.")],
  alt="tat-app-tu-mo-khi-khoi-dong-mac",
),

dict(
  lang="vi", slug="tat-app-tu-mo-khi-khoi-dong-mac", topic="disk", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách tắt app tự mở khi khởi động MacBook (2026) | Tidymint",
  desc="Tắt app tự mở khi bật MacBook: xoá mục đăng nhập, tắt hoạt động trong nền, không cho cửa sổ mở lại, kiểm tra các launch agent macOS không liệt kê.",
  crumb="Tắt app tự mở khi khởi động",
  h1="Cách tắt app tự mở khi khởi động MacBook",
  dek="Không để app tự mở mỗi lần bạn đăng nhập. Cách xoá mục đăng nhập, tắt hoạt động trong nền, không cho cửa sổ mở lại và kiểm tra các launch agent mà macOS không liệt kê.",
  side="Xem mọi tiến trình chạy cùng máy, và ai đã ký chúng.",
  tldr="", toc=[("muc-dang-nhap","Xoá app khỏi Mở khi đăng nhập"),("chay-nen","Tắt hoạt động trong nền"),("mo-lai","Không cho cửa sổ mở lại sau khi khởi động lại"),("tidymint","Kiểm tra launch agent bằng Tidymint"),("faq","Câu hỏi thường gặp")],
  howto=("Tắt app tự mở khi đăng nhập trên Mac", ["Chọn menu Apple, Cài đặt hệ thống, rồi bấm Cài đặt chung.", "Bấm Mục đăng nhập &amp; Phần mở rộng.", "Trong Mở khi đăng nhập, chọn app.", "Bấm nút trừ bên dưới danh sách."]),
  body="""
<p>Bạn bật máy chỉ để xem một email, mà năm app đã mở trước khi bạn kịp bấm gì. App thì nằm trên menu bar, app thì bật cửa sổ sáng nào bạn cũng phải đóng.</p>
<p class="answer"><b>Trả lời ngắn:</b> mở <b>Cài đặt hệ thống → Cài đặt chung → Mục đăng nhập &amp; Phần mở rộng</b>, chọn app trong <b>Mở khi đăng nhập</b> rồi bấm <kbd>−</kbd>. Muốn app thôi chạy khi đang đóng, tắt app đó ở <b>Hoạt động trong nền của ứng dụng</b>. Muốn app không mở lại sau khi khởi động lại, bỏ chọn <b>Mở lại các cửa sổ khi đăng nhập trở lại</b>.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Chặn được gì</th><th>Ghi chú</th></tr>
<tr><td>Mở khi đăng nhập</td><td>App tự mở khi bạn đăng nhập</td><td>Có sẵn trong macOS</td></tr>
<tr><td>Hoạt động trong nền</td><td>Việc app chạy ngầm khi đang đóng</td><td>Có sẵn trong macOS</td></tr>
<tr><td>Ô Mở lại các cửa sổ</td><td>App đang mở lúc bạn khởi động lại</td><td>Hỏi mỗi lần khởi động lại</td></tr>
<tr><td>Khởi động cùng máy của Tidymint</td><td>Launch agent, kèm ai đã ký</td><td>Gỡ mục của tài khoản bạn</td></tr></table></div>

<h2 id="muc-dang-nhap">Xoá app khỏi Mở khi đăng nhập</h2>
<p>Phần lớn app tự mở khi bật máy nằm ở đây. Danh sách này ở Cài đặt hệ thống.</p>
<ol>
<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, rồi bấm <b>Cài đặt chung</b>.</li>
<li>Bấm <b>Mục đăng nhập &amp; Phần mở rộng</b>. Có thể phải cuộn xuống.</li>
<li>Trong <b>Mở khi đăng nhập</b>, chọn app.</li>
<li>Bấm <kbd>−</kbd> bên dưới danh sách.</li>
</ol>
<p>App vẫn còn trên máy, chỉ thôi tự mở khi bạn đăng nhập. Muốn bật lại, bấm <kbd>+</kbd> rồi chọn app.</p>
<h3>Xem cài đặt riêng của app</h3>
<p>Một số app có cài đặt riêng để tự mở khi đăng nhập. App nào cứ quay lại, mở cài đặt của app, tìm mục kiểu <b>Mở khi đăng nhập</b> (Open at login) và tắt đi.</p>

<h2 id="chay-nen">Tắt hoạt động trong nền</h2>
<p>Một số app vẫn chạy việc khi không mở, như kiểm tra bản cập nhật hay đồng bộ dữ liệu. Các app này nằm ở <b>Hoạt động trong nền của ứng dụng</b>, cùng trang.</p>
<ol>
<li>Mở <b>Cài đặt hệ thống → Cài đặt chung → Mục đăng nhập &amp; Phần mở rộng</b>.</li>
<li>Trong <b>Hoạt động trong nền của ứng dụng</b>, tắt app đó.</li>
</ol>
<p>Từ đó app chỉ làm các việc này khi đang mở. App bạn cần đồng bộ liên tục, như ổ đám mây, thì để bật.</p>
<div class="ptip"><p><b>Mẹo:</b> muốn bỏ qua mọi mục đăng nhập một lần, giữ <kbd>Shift</kbd> khi bấm <b>Đăng nhập</b>, thả ra khi Dock hiện. Cài đặt của bạn không đổi.</p></div>

<h2 id="mo-lai">Không cho cửa sổ mở lại sau khi khởi động lại</h2>
<p>App đang mở lúc bạn tắt máy có thể tự mở lại, dù không phải mục đăng nhập.</p>
<ol>
<li>Chọn <b>menu Apple → Khởi động lại</b>, <b>Tắt máy</b> hoặc <b>Đăng xuất</b>.</li>
<li>Trong hộp thoại, bỏ chọn <b>Mở lại các cửa sổ khi đăng nhập trở lại</b>.</li>
</ol>
<p>Nếu máy tự khởi động lại không hỏi, hoặc bạn giữ <kbd>Option</kbd> khi chọn lệnh, máy dùng lựa chọn lần trước.</p>
<h3>Không cho app mở lại cửa sổ cũ</h3>
<p>Vào <b>Cài đặt hệ thống → Màn hình nền &amp; Dock</b>, bật <b>Đóng các cửa sổ khi thoát ứng dụng</b>. Lần sau app mở ra không kèm cửa sổ cũ.</p>

<h2 id="tidymint">Kiểm tra launch agent bằng Tidymint</h2>
<p>Một số app cài launch agent: file nhỏ báo macOS chạy một tiến trình phụ khi bạn đăng nhập. Các file này không nằm trong danh sách Mở khi đăng nhập, và có thể còn lại sau khi app đã gỡ. Tidymint gom chúng vào một danh sách.</p>
<ol>
<li>Trong Tidymint, bấm <b>Khởi động cùng máy</b> ở thanh bên, nhóm <b>Nâng cao</b>.</li>
<li>Xem từng mục: ai đã ký, có <b>Đang chạy</b> không, và nhãn <b>App đã gỡ</b> khi app gốc không còn.</li>
<li>Tick các mục trong <b>Tài khoản của bạn</b> muốn bỏ, rồi bấm <b>Gỡ mục đã chọn</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../startup.jpg" alt="Trang Khởi động cùng máy của Tidymint: từng tiến trình kèm ai đã ký, mục đáng để ý có nhãn riêng" width="1600" height="1079" loading="lazy"><figcaption>Khởi động cùng máy trong Tidymint: từng tiến trình kèm ai đã ký, mục đáng để ý có nhãn riêng.</figcaption></figure>
<p>Tidymint dừng từng mục và chuyển file của nó vào Thùng rác. App gốc không bị đụng tới; nếu app vẫn cần, lần mở sau app sẽ tự tạo lại.</p>
<p>Mục trong nhóm <b>Cả máy</b> cần mật khẩu quản trị, nên Tidymint chỉ liệt kê: gỡ các mục này bằng app đã cài chúng. Tidymint không phải phần mềm diệt virus. App nêu sự thật, bạn tự quyết; muốn kiểm thêm, có KnockKnock miễn phí, mã nguồn mở.</p>
""",
  faq=[("Làm sao tắt app tự mở khi bật MacBook?", "Mở Cài đặt hệ thống, Cài đặt chung, Mục đăng nhập &amp; Phần mở rộng. Chọn app trong Mở khi đăng nhập rồi bấm nút trừ. Khi khởi động lại, bỏ chọn ô Mở lại các cửa sổ khi đăng nhập trở lại."),
       ("Xoá mục đăng nhập có sao không?", "Không sao. Xoá mục đăng nhập chỉ làm app thôi tự mở. App vẫn còn trên máy, muốn bật lại thì bấm nút cộng trong cùng danh sách."),
       ("Đã xoá rồi mà app vẫn tự mở, vì sao?", "App có thể có cài đặt riêng để mở khi đăng nhập, hoặc đã cài phần mềm khác khởi động nó, như launch agent. Xem cài đặt của app, rồi xem trang Khởi động cùng máy trong Tidymint."),
       ("Hoạt động trong nền của ứng dụng là gì?", "Là quyền cho app làm việc khi không mở, như kiểm tra bản cập nhật hay đồng bộ dữ liệu. Tắt app ở đó thì app chỉ làm các việc này khi đang mở.")],
  sources=[("Apple: Tự động mở các mục khi bạn đăng nhập trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mh15189/mac"),
           ("Apple: Thay đổi cài đặt Mục đăng nhập &amp; Phần mở rộng trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mtusr003/mac"),
           ("Apple: Ngăn ứng dụng và cửa sổ mở lại trên máy Mac", "https://support.apple.com/vi-vn/102318"),
           ("Apple Platform Deployment: Quản lý mục đăng nhập và tác vụ nền trên Mac (tiếng Anh)", "https://support.apple.com/guide/deployment/depdca572563/web"),
           ("Apple Developer: Creating Launch Daemons and Agents (tiếng Anh)", "https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatinglaunchdJobs.html")],
  related=[],
  more=[("Cách gỡ app trên MacBook sạch sẽ", "{HOME}xoa-ung-dung-macbook/", "Xoá app cùng cài đặt và bộ nhớ đệm nó để lại."),
        ("App giải phóng RAM có giúp Mac không?", "{HOME}giai-phong-ram-mac/", "Áp lực bộ nhớ nói gì, và cách nào giúp thật."),
        ("Vì sao Mac tự đầy ổ", "{HOME}mac-tu-day-o/", "Sáu thứ âm thầm chiếm chỗ, và cách chặn từng thứ."),
        ("Xoá bộ nhớ đệm MacBook", "{HOME}xoa-bo-nho-dem-macbook/", "Bộ nhớ đệm nào xoá được, nào nên để yên.")],
  alt="stop-apps-opening-at-startup-mac",
),
])

# Wave 1 guides (content plan research/2026-12-18_web-content-plan.md), layout A, 18/12/2026
GUIDES.extend([{'lang': 'en',
  'slug': 'how-to-copy-and-paste-on-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'How to Copy, Cut and Paste on Mac: Every Way | Tidymint',
  'desc': 'How to copy and paste on Mac: keyboard shortcuts, the Edit menu, right-click, moving files, pasting between devices and getting back older copies.',
  'crumb': 'Copy and paste on Mac',
  'h1': 'How to Copy and Paste on Mac',
  'dek': 'Copy, cut and paste text, images and files on a Mac. The shortcuts, the menus, moving files in Finder, pasting to your iPhone, and getting back something you copied earlier.',
  'side': 'Keep everything you copy, and paste it back with one click.',
  'tldr': '',
  'toc': [('shortcuts', 'Copy and paste with the keyboard'),
          ('menus', 'Use the Edit menu or a right-click'),
          ('files', 'Cut and paste files in Finder'),
          ('devices', 'Paste on your iPhone or iPad'),
          ('history', 'Get back something you copied earlier'),
          ('faq', 'FAQ')],
  'howto': ('Copy and paste on Mac', ['Select the text or item.', 'Press Command-C to copy, or Command-X to cut.', 'Click where it should go.', 'Press Command-V to paste.']),
  'body': '\n'
          '<p>You switched from Windows, or you just never learned the keys. Copying a line from a web page into an email should take two seconds, not a trip through the menus.</p>\n'
          '<p class="answer"><b>The short answer:</b> select what you want, press <kbd>⌘</kbd> <kbd>C</kbd> to copy (or <kbd>⌘</kbd> <kbd>X</kbd> to cut), click where it should go and press '
          '<kbd>⌘</kbd> <kbd>V</kbd>. To make pasted text match the text around it, press <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>. A Mac keeps only your last copy; Tidymint keeps the '
          'ones before it.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>What you want</th><th>Keys</th><th>Note</th></tr>\n'
          '<tr><td>Copy</td><td>⌘C</td><td>Works in most apps</td></tr>\n'
          '<tr><td>Cut</td><td>⌘X</td><td>Text and items an app lets you cut</td></tr>\n'
          '<tr><td>Paste</td><td>⌘V</td><td>Pastes your last copy</td></tr>\n'
          '<tr><td>Paste and match style</td><td>⌥⇧⌘V</td><td>Takes the font of the text around it</td></tr>\n'
          '<tr><td>Move a file in Finder</td><td>⌘C, then ⌥⌘V</td><td>Finder has no Cut for files</td></tr></table></div>\n'
          '\n'
          '<h2 id="shortcuts">Copy and paste with the keyboard</h2>\n'
          '<p>The keys work the same in almost every app.</p>\n'
          '<ol>\n'
          '<li>Select the text, picture or file.</li>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>C</kbd> to copy it, or <kbd>⌘</kbd> <kbd>X</kbd> to cut it.</li>\n'
          '<li>Click where you want it.</li>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>V</kbd>.</li>\n'
          '</ol>\n'
          '<p>Using a keyboard made for Windows? Apple says to try the <kbd>Ctrl</kbd> key or the Windows logo key where ⌘ would be.</p>\n'
          '<h3>Paste without the original formatting</h3>\n'
          '<p>Text copied from a website brings its font and colour along. Press <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd> instead, and the text takes the style of the document you paste '
          'into. More in <a href="{HOME}paste-without-formatting-mac/">how to paste without formatting on Mac</a>.</p>\n'
          '\n'
          '<h2 id="menus">Use the Edit menu or a right-click</h2>\n'
          '<p>If you prefer the mouse, every command is in two places.</p>\n'
          '<ul>\n'
          '<li><b>Edit menu:</b> choose <b>Edit → Copy</b>, <b>Cut</b> or <b>Paste</b> in the menu bar.</li>\n'
          '<li><b>Right-click:</b> Control-click (or right-click) the selection and choose <b>Copy</b>, <b>Cut</b> or <b>Paste</b>.</li>\n'
          '</ul>\n'
          "<p>When a command is dimmed, the app doesn't allow it there. Each app decides what can be cut, copied or pasted.</p>\n"
          '\n'
          '<h2 id="files">Cut and paste files in Finder</h2>\n'
          '<p>Finder has no Cut for files and folders. To move one:</p>\n'
          '<ol>\n'
          '<li>Select the file in Finder and press <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Open the folder it should go to.</li>\n'
          '<li>Press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd>. The file moves, and is no longer in the old folder.</li>\n'
          '</ol>\n'
          '<p>A plain <kbd>⌘</kbd> <kbd>V</kbd> there makes a copy and leaves the original where it was. You can also drag the file to its new folder.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> copy several things in a row, then paste them one by one into a form. Built in, only the last copy survives; with a clipboard history every one '
          'stays.</p></div>\n'
          '\n'
          '<h2 id="devices">Paste on your iPhone or iPad</h2>\n'
          '<p>Universal Clipboard lets you copy on your Mac and paste on your iPhone or iPad, and back. It works when:</p>\n'
          '<ul>\n'
          '<li>The devices are near each other.</li>\n'
          '<li>Each is signed in with the same Apple Account.</li>\n'
          '<li>Bluetooth, Wi-Fi and Handoff are on (Handoff is on by default).</li>\n'
          '</ul>\n'
          '<p>Copy as usual on one device, then paste as usual on the other. The copy stays there briefly, or until you copy something else.</p>\n'
          '\n'
          '<h2 id="history">Get back something you copied earlier</h2>\n'
          '<p>Copy something new and the old copy is replaced. To see the one on the clipboard now, read <a href="{HOME}where-is-the-clipboard-on-mac/">where the clipboard is on Mac</a>. Two ways to get older ones back.</p>\n'
          '<h3>Spotlight, on macOS 26 and later</h3>\n'
          '<p>Press <kbd>⌘</kbd> <kbd>Space</kbd>, then <kbd>⌘</kbd> <kbd>4</kbd> to see recent copies. Select one, press <kbd>⌘</kbd> <kbd>C</kbd>, then paste as usual. The first time, you may need '
          'to click <b>Enable</b>.</p>\n'
          '<h3>Mintclip in Tidymint</h3>\n'
          '<p>Mintclip keeps your last 100 copies, including images and links. Press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd>, type a word you remember, and click the item: it pastes straight into the '
          "app you're using.</p>\n"
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint\'s Mintclip page, holding text, links, an image and a colour code" width="1600" '
          'height="1050" loading="lazy"><figcaption>Mintclip in Tidymint: your recent copies, newest at the top, with a preview below.</figcaption></figure>\n'
          '<p>Turn it on in Tidymint under <b>Tools → Mintclip</b>. Everything stays on your Mac. The full walk-through: <a href="{HOME}mintclip-clipboard-history-mac/">clipboard history on '
          'Mac</a>.</p>\n',
  'faq': [('What is the shortcut to copy and paste on Mac?',
           'Command-C copies, Command-X cuts and Command-V pastes. Option-Shift-Command-V pastes and matches the style of the text around it. They work in most apps.'),
          ('How do I cut and paste a file on Mac?',
           'Finder has no Cut for files. Select the file, press Command-C, open the new folder and press Option-Command-V. The file moves instead of being copied.'),
          ("Why can't I copy or paste in an app?",
           "Each app decides what can be copied, cut or pasted. When it isn't allowed, the menu item is dimmed and its shortcut does nothing. Our guide on copy and paste not working covers the "
           'rest.'),
          ('Where is the clipboard on a Mac?',
           'The Mac keeps your last copy, and Finder shows it under Edit, Show Clipboard. On macOS 26 and later, Spotlight shows recent copies: press Command-Space, then Command-4.')],
  'sources': [('Apple: How to copy and paste on Mac', 'https://support.apple.com/102553'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/102650'),
              ('Apple: Use Universal Clipboard to copy and paste between your Apple devices', 'https://support.apple.com/102430'),
              ('Apple: Search your Clipboard history on Mac', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26')],
  'related': [],
  'more': [('How to paste without formatting on Mac', '{HOME}paste-without-formatting-mac/', 'Make pasted text match the document, in any app.'),
           ('Copy and paste not working on Mac?', '{HOME}copy-paste-not-working-mac/', 'What to check, in order, when ⌘C or ⌘V does nothing.'),
           ('Clipboard history on Mac', '{HOME}mintclip-clipboard-history-mac/', 'Find and paste back things you copied days ago.'),
           ('Gather files on one floating shelf', '{HOME}mintdrop-drop-shelf-mac/', 'Drag files from several folders, then drop each where it goes.')],
  'alt': 'cach-copy-paste-tren-macbook'},
 {'lang': 'en',
  'slug': 'paste-without-formatting-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 min read',
  'layout': 'A',
  'title': 'How to Paste Without Formatting on Mac (2026) | Tidymint',
  'desc': 'Paste text on Mac without the fonts, colours and links it came with: the Paste and Match Style shortcut, apps that use other keys, and a one-click way.',
  'crumb': 'Paste without formatting',
  'h1': 'How to Paste Without Formatting on Mac',
  'dek': 'Paste text without the fonts, colours and links it came with. The Mac shortcut for Paste and Match Style, the apps that use other keys, and how to make it easier to press.',
  'side': 'Hold ⌥ and click to paste any copy as plain text.',
  'tldr': '',
  'toc': [('match-style', 'Use Paste and Match Style'),
          ('other-apps', 'Apps that use other keys'),
          ('shortcut', 'Make the shortcut easier to press'),
          ('tidymint', 'Paste plain text with Mintclip'),
          ('faq', 'FAQ')],
  'howto': ('Paste without formatting on Mac', ['Copy the text with Command-C.', 'Click where it should go.', 'Press Option-Shift-Command-V, or choose Edit, Paste and Match Style.']),
  'body': '\n'
          "<p>You copy a paragraph from a website into an email, and it arrives in another font, another size and a blue link you didn't want.</p>\n"
          '<p class="answer"><b>The short answer:</b> press <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, or choose <b>Edit → Paste and Match Style</b>. The text takes the font, colour and '
          'size of the text around it. Google Docs uses <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd> instead.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works in</th><th>Note</th></tr>\n'
          '<tr><td>⌥⇧⌘V or Edit → Paste and Match Style</td><td>Apps with that menu item</td><td>Built into macOS</td></tr>\n'
          "<tr><td>⇧⌘V</td><td>Google Docs</td><td>Google's own shortcut</td></tr>\n"
          '<tr><td>Your own shortcut</td><td>Apps with that menu item</td><td>Set in Keyboard settings</td></tr>\n'
          '<tr><td>Mintclip: hold ⌥ and click</td><td>Any app</td><td>Tidymint Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="match-style">Use Paste and Match Style</h2>\n'
          '<p>This is the built-in way, and it works in Mail, Notes, Pages, TextEdit and most other Mac apps.</p>\n'
          '<ol>\n'
          '<li>Copy the text with <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Click where it should go.</li>\n'
          '<li>Press <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, or choose <b>Edit → Paste and Match Style</b>.</li>\n'
          '</ol>\n'
          "<p>The pasted text now looks like the text around it. If the Edit menu has no such item, that app doesn't offer it.</p>\n"
          '<h3>Paste only the style</h3>\n'
          '<p>The opposite also exists in many document apps: <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>C</kbd> copies the style of some text, and <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> (Paste Style) applies '
          'it to the selected text.</p>\n'
          '\n'
          '<h2 id="other-apps">Apps that use other keys</h2>\n'
          "<p>Each app decides its own shortcut. Check the app's Edit menu first.</p>\n"
          '<ul>\n'
          '<li><b>Google Docs:</b> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd> pastes without formatting.</li>\n'
          '<li><b>Other apps:</b> look in the Edit menu for an item such as Paste and Match Style or Paste Special.</li>\n'
          '</ul>\n'
          '<div class="ptip"><p><b>Pro tip:</b> no luck in a stubborn app? Paste into a TextEdit window set to plain text (<b>Format → Make Plain Text</b>), copy it again from there, and '
          'paste.</p></div>\n'
          '\n'
          '<h2 id="shortcut">Make the shortcut easier to press</h2>\n'
          '<p>Four keys is a stretch. You can give Paste and Match Style keys of your own.</p>\n'
          '<ol>\n'
          '<li>Open <b>System Settings → Keyboard → Keyboard Shortcuts</b> and select <b>App Shortcuts</b>.</li>\n'
          '<li>Click <kbd>+</kbd>, then choose <b>All Applications</b> in the Application menu.</li>\n'
          '<li>Type <b>Paste and Match Style</b> in Menu title, exactly as it appears in the menu.</li>\n'
          '<li>Press the keys you want, then click <b>Done</b>.</li>\n'
          '</ol>\n'
          "<p>Pick keys no other command uses. Apple notes that a shortcut already taken by another command won't work.</p>\n"
          '\n'
          '<h2 id="tidymint">Paste plain text with Mintclip</h2>\n'
          '<p>Mintclip, the clipboard history in Tidymint, keeps your recent copies. Clicking an item pastes it with its formatting. With Tidymint Plus, hold <kbd>⌥</kbd> while you click and it '
          'pastes as plain text, line breaks kept, in any app.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd> to open the list.</li>\n'
          '<li>Find the item, or type a word from it.</li>\n'
          '<li>Hold <kbd>⌥</kbd> and click it.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint\'s Mintclip page, holding text, links, an image and a colour code" width="1600" '
          'height="1050" loading="lazy"><figcaption>Mintclip keeps your recent copies. With Plus, hold ⌥ and click to paste one as plain text.</figcaption></figure>\n<p>See it in a short clip on <a href="{HOME}mintclip-tips/">Mintclip tips</a>.</p>\n'
          '<p>Pasting straight into an app needs the Accessibility permission for Tidymint. Without it, the item goes on the clipboard and you press <kbd>⌘</kbd> <kbd>V</kbd> yourself.</p>\n',
  'faq': [('What is the shortcut to paste without formatting on Mac?',
           "Option-Shift-Command-V pastes and matches the style of the text around it in most Mac apps. It's the same as Edit, Paste and Match Style. Google Docs uses Shift-Command-V."),
          ("Why doesn't Option-Shift-Command-V work in some apps?",
           'Each app decides which paste commands it offers and their keys. If the Edit menu has no Paste and Match Style item, the shortcut does nothing there.'),
          ('Can I make my Mac always paste without formatting?',
           'macOS has no setting for that. You can give Paste and Match Style easier keys in Keyboard settings, or hold Option and click an item in Mintclip to paste it as plain text.'),
          ('What does Paste and Match Style do?',
           'It pastes your last copy and gives it the font, colour, size and other style of the text around the place you paste, instead of the style it was copied with.')],
  'sources': [('Apple: How to copy and paste on Mac', 'https://support.apple.com/102553'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/102650'),
              ('Apple: Create keyboard shortcuts for apps on Mac', 'https://support.apple.com/guide/mac-help/mchlp2271/mac'),
              ('Google: Keyboard shortcuts for Google Docs', 'https://support.google.com/docs/answer/179738'),
              ('Apple: Create, open, and convert documents in TextEdit', 'https://support.apple.com/guide/textedit/txtee6663a0e/mac')],
  'related': [],
  'more': [('How to copy and paste on Mac', '{HOME}how-to-copy-and-paste-on-mac/', 'Every way to copy, cut and paste, including files.'),
           ('Copy and paste not working on Mac?', '{HOME}copy-paste-not-working-mac/', 'What to check, in order, when ⌘C or ⌘V does nothing.'),
           ('Clipboard history on Mac', '{HOME}mintclip-clipboard-history-mac/', 'Find and paste back things you copied days ago.'),
           ('How to split screen on Mac', '{HOME}mintangle-window-tiling-mac/', 'Two windows side by side, with one key.')],
  'alt': 'dan-khong-dinh-dang-mac'},
 {'lang': 'en',
  'slug': 'copy-paste-not-working-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'Copy and Paste Not Working on Mac? How to Fix It | Tidymint',
  'desc': 'Copy and paste not working on Mac? Check the app, quit and reopen it, allow pasting between apps, fix Universal Clipboard, and clear the clipboard.',
  'crumb': 'Copy and paste not working',
  'h1': 'Copy and Paste Not Working on Mac? How to Fix It',
  'dek': 'When ⌘C or ⌘V does nothing on your Mac. What to check first, how to get pasting back in one app or everywhere, how to fix pasting between devices, and how to clear the clipboard.',
  'side': 'A clipboard history you can pause and clear.',
  'tldr': '',
  'toc': [('check', 'Check what the app allows'),
          ('restart', 'Quit the app, then restart the Mac'),
          ('permission', 'Allow an app to paste from other apps'),
          ('devices', 'Fix pasting between devices'),
          ('clear', 'Clear the clipboard'),
          ('faq', 'FAQ')],
  'howto': ('Fix copy and paste on Mac',
            ["Check the Edit menu: a dimmed Copy or Paste means the app doesn't allow it there.",
             'Quit the app with Command-Q and open it again.',
             'If it still fails, restart your Mac.',
             'For another device, check the same Apple Account, Bluetooth, Wi-Fi and Handoff.']),
  'body': '\n'
          '<p>You press <kbd>⌘</kbd> <kbd>C</kbd>, then <kbd>⌘</kbd> <kbd>V</kbd>, and nothing appears. Or you paste and get the thing you copied an hour ago.</p>\n'
          '<p class="answer"><b>The short answer:</b> open the <b>Edit</b> menu first. If Copy or Paste is dimmed, the app doesn\'t allow it there. If it isn\'t dimmed, quit the app with '
          '<kbd>⌘</kbd> <kbd>Q</kbd> and open it again, then restart your Mac if it still fails. Pasting to an iPhone needs the same Apple Account, Bluetooth, Wi-Fi and Handoff on both.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>What happens</th><th>Likely cause</th><th>Try</th></tr>\n'
          "<tr><td>Copy or Paste is dimmed</td><td>The app doesn't allow it there</td><td>Drag the item, or copy from elsewhere</td></tr>\n"
          '<tr><td>Nothing pastes in one app</td><td>That app is stuck</td><td>Quit it and reopen</td></tr>\n'
          '<tr><td>Nothing pastes anywhere</td><td>The Mac needs a fresh start</td><td>Restart</td></tr>\n'
          '<tr><td>An app asks to paste from others</td><td>macOS privacy check</td><td>Allow it, or change it in Settings</td></tr>\n'
          "<tr><td>iPhone doesn't get your copy</td><td>Universal Clipboard setup</td><td>Same account, Bluetooth, Wi-Fi, Handoff</td></tr></table></div>\n"
          '\n'
          '<h2 id="check">Check what the app allows</h2>\n'
          "<p>Each app decides what can be cut, copied or pasted, and where. When an action isn't possible, its menu item is dimmed and its shortcut does nothing.</p>\n"
          '<ol>\n'
          '<li>Select the item again, then open the <b>Edit</b> menu.</li>\n'
          '<li>Look at <b>Copy</b>, <b>Cut</b> and <b>Paste</b>: dimmed means not here.</li>\n'
          '</ol>\n'
          '<p>Files and folders are a common case: Finder offers no Cut for them. Copy with <kbd>⌘</kbd> <kbd>C</kbd> and move with <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, or drag the file '
          'instead.</p>\n'
          '\n'
          '<h2 id="restart">Quit the app, then restart the Mac</h2>\n'
          '<p>If the menu items are there but nothing happens, start small.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>Q</kbd> in the app, then open it again.</li>\n'
          "<li>If it doesn't quit, press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, select the app and click <b>Force Quit</b>. For Finder, the button says <b>Relaunch</b>.</li>\n"
          '<li>Still broken in every app? Choose <b>Apple menu → Restart</b>.</li>\n'
          '</ol>\n'
          "<p>Force Quit doesn't let the app save, so save your work first if you can.</p>\n"
          '\n'
          '<h2 id="permission">Allow an app to paste from other apps</h2>\n'
          '<p>Since macOS 15.4, macOS asks before an app reads the clipboard on its own, without you choosing Paste. Clipboard tools and some chat or form apps trigger this. Choose to allow the app '
          'you trust.</p>\n'
          '<p>To change your answer later, open <b>System Settings → Privacy &amp; Security</b> and look for <b>Paste from Other Apps</b>. A normal <kbd>⌘</kbd> <kbd>V</kbd> you press yourself is '
          'never blocked.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> when a paste brings back an old item, copy the text again and check the Edit menu right away. A dimmed Copy means the first copy never '
          'happened.</p></div>\n'
          '\n'
          '<h2 id="devices">Fix pasting between devices</h2>\n'
          '<p>Universal Clipboard moves your copy to a nearby iPhone, iPad or Mac. Check each device:</p>\n'
          '<ul>\n'
          '<li>Signed in with the same Apple Account.</li>\n'
          '<li>Bluetooth and Wi-Fi on, Handoff on.</li>\n'
          '<li>Close to each other.</li>\n'
          '</ul>\n'
          '<p>Still nothing? Apple suggests installing updates and restarting both devices. The copy only stays a short while, so paste soon after copying.</p>\n'
          '\n'
          '<h2 id="clear">Clear the clipboard</h2>\n'
          '<p>Copy something new and the old item is replaced. To see what is on the clipboard first, read <a href="{HOME}where-is-the-clipboard-on-mac/">where the clipboard is on Mac</a>. On macOS 26 and later, Spotlight also keeps recent copies:</p>\n'
          '<ul>\n'
          '<li><b>See recent copies:</b> press <kbd>⌘</kbd> <kbd>Space</kbd>, then <kbd>⌘</kbd> <kbd>4</kbd>.</li>\n'
          '<li><b>Clear them:</b> in that view, click the <b>More</b> button next to the search field and choose <b>Clear History</b>.</li>\n'
          '</ul>\n'
          '<h3>With Mintclip</h3>\n'
          '<p>Mintclip, the clipboard history in Tidymint, lets you delete one item, the last 15 minutes, the last hour or everything. It skips content that password managers mark as secret, and '
          'apps you add to its list.</p>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint\'s Mintclip page, holding text, links, an image and a colour code" width="1600" '
          'height="1050" loading="lazy"><figcaption>Mintclip in Tidymint: delete one item, the last hour, or everything you copied.</figcaption></figure>\n'
          '<p>The full walk-through: <a href="{HOME}mintclip-clipboard-history-mac/">clipboard history on Mac</a>. Each trick in a short clip: <a href="{HOME}mintclip-tips/">Mintclip tips</a>.</p>\n',
  'faq': [('Why is copy and paste not working on my Mac?',
           "Most often the app doesn't allow it there, and the Edit menu item is dimmed. Otherwise quit and reopen the app, then restart the Mac. Pasting to another device needs Universal Clipboard "
           'set up.'),
          ('How do I clear the clipboard on Mac?',
           "Copy something new and the old item is replaced. On macOS 26 and later, open Spotlight's clipboard view with Command-Space, then Command-4, click More and choose Clear History."),
          ('Why does my Mac ask if an app can paste from other apps?',
           'Since macOS 15.4, macOS asks before an app reads the clipboard without you choosing Paste. Allow apps you trust, and change it later in System Settings, Privacy & Security.'),
          ("Why can't I paste from my iPhone to my Mac?",
           'Universal Clipboard needs both devices nearby, signed in with the same Apple Account, with Bluetooth, Wi-Fi and Handoff on. Apple also suggests updating and restarting both.')],
  'sources': [('Apple: How to copy and paste on Mac', 'https://support.apple.com/102553'),
              ('Apple: How to force an app to quit on Mac', 'https://support.apple.com/102586'),
              ('Apple: Use Universal Clipboard to copy and paste between your Apple devices', 'https://support.apple.com/102430'),
              ('Apple: Search your Clipboard history on Mac', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26'),
              ('Apple Developer: NSPasteboard access behavior (macOS 15.4)', 'https://developer.apple.com/documentation/appkit/nspasteboard/accessbehavior-86972')],
  'related': [],
  'more': [('How to copy and paste on Mac', '{HOME}how-to-copy-and-paste-on-mac/', 'Every way to copy, cut and paste, including files.'),
           ('How to paste without formatting on Mac', '{HOME}paste-without-formatting-mac/', 'Make pasted text match the document, in any app.'),
           ('Drag and drop not working on Mac?', '{HOME}drag-and-drop-not-working-mac/', "What to check when files won't drag."),
           ('Clipboard history on Mac', '{HOME}mintclip-clipboard-history-mac/', 'Find and paste back things you copied days ago.')],
  'alt': 'copy-paste-khong-duoc-mac'},
 {'lang': 'vi',
  'slug': 'cach-copy-paste-tren-macbook',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Cách copy, paste trên MacBook: đủ mọi cách (2026) | Tidymint',
  'desc': 'Cách copy và dán trên MacBook: phím tắt, menu Sửa, chuột phải, di chuyển file, dán sang iPhone và lấy lại thứ đã copy trước đó. Có ảnh, từng bước.',
  'crumb': 'Copy, paste trên MacBook',
  'h1': 'Cách copy, paste trên MacBook',
  'dek': 'Sao chép, cắt và dán chữ, ảnh, file trên Mac. Phím tắt, menu, di chuyển file trong Finder, dán sang iPhone, và lấy lại thứ bạn đã copy trước đó.',
  'side': 'Giữ mọi thứ bạn copy, bấm một lần là dán lại.',
  'tldr': '',
  'toc': [('phim-tat', 'Copy, dán bằng phím tắt'),
          ('menu', 'Dùng menu Sửa hoặc chuột phải'),
          ('file', 'Di chuyển file thay vì chép'),
          ('thiet-bi', 'Dán sang iPhone, iPad'),
          ('lich-su', 'Lấy lại thứ đã copy trước đó'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Copy và dán trên Mac', ['Chọn chữ hoặc mục cần chép.', 'Nhấn Command-C để sao chép, hoặc Command-X để cắt.', 'Bấm vào chỗ cần dán.', 'Nhấn Command-V để dán.']),
  'body': '\n'
          '<p>Bạn mới chuyển từ Windows sang, hoặc chưa từng học phím tắt. Chép một dòng trên web sang email lẽ ra chỉ mất hai giây, không phải lục menu.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> chọn thứ cần chép, nhấn <kbd>⌘</kbd> <kbd>C</kbd> để sao chép (hoặc <kbd>⌘</kbd> <kbd>X</kbd> để cắt), bấm vào chỗ cần dán rồi nhấn <kbd>⌘</kbd> '
          '<kbd>V</kbd>. Muốn chữ dán vào theo kiểu chữ xung quanh, nhấn <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>. Mac chỉ nhớ lần copy cuối; Tidymint giữ cả những lần trước đó.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Muốn làm gì</th><th>Phím</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Sao chép</td><td>⌘C</td><td>Dùng được ở hầu hết app</td></tr>\n'
          '<tr><td>Cắt</td><td>⌘X</td><td>Chữ và mục app cho cắt</td></tr>\n'
          '<tr><td>Dán</td><td>⌘V</td><td>Dán lần copy cuối</td></tr>\n'
          '<tr><td>Dán và khớp kiểu</td><td>⌥⇧⌘V</td><td>Theo phông chữ xung quanh</td></tr>\n'
          '<tr><td>Di chuyển file trong Finder</td><td>⌘C rồi ⌥⌘V</td><td>Finder không có lệnh Cắt cho file</td></tr></table></div>\n'
          '\n'
          '<h2 id="phim-tat">Copy, dán bằng phím tắt</h2>\n'
          '<p>Các phím này dùng giống nhau ở gần như mọi app.</p>\n'
          '<ol>\n'
          '<li>Chọn chữ, ảnh hoặc file.</li>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>C</kbd> để sao chép, hoặc <kbd>⌘</kbd> <kbd>X</kbd> để cắt.</li>\n'
          '<li>Bấm vào chỗ cần dán.</li>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>V</kbd>.</li>\n'
          '</ol>\n'
          '<p>Đang dùng bàn phím cho Windows? Apple gợi ý thử phím <kbd>Ctrl</kbd> hoặc phím logo Windows ở chỗ phím ⌘.</p>\n'
          '<h3>Dán mà không kèm định dạng gốc</h3>\n'
          '<p>Chữ chép từ web mang theo phông và màu. Nhấn <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd> thay cho ⌘V, chữ sẽ theo kiểu của tài liệu bạn dán vào. Chi tiết trong bài <a '
          'href="{HOME}dan-khong-dinh-dang-mac/">cách dán không định dạng trên Mac</a>.</p>\n'
          '\n'
          '<h2 id="menu">Dùng menu Sửa hoặc chuột phải</h2>\n'
          '<p>Quen dùng chuột thì mỗi lệnh có ở hai chỗ.</p>\n'
          '<ul>\n'
          '<li><b>Menu Sửa:</b> chọn <b>Sửa → Sao chép</b>, <b>Cắt</b> hoặc <b>Dán</b> trên menu bar (thanh menu).</li>\n'
          '<li><b>Chuột phải:</b> giữ Control khi bấm (hoặc bấm chuột phải) vào phần đã chọn, rồi chọn <b>Sao chép</b>, <b>Cắt</b> hoặc <b>Dán</b>.</li>\n'
          '</ul>\n'
          '<p>Lệnh nào bị mờ là app không cho làm ở đó. Mỗi app tự quyết thứ gì được cắt, chép, dán.</p>\n'
          '\n'
          '<h2 id="file">Di chuyển file thay vì chép</h2>\n'
          '<p>Finder không có lệnh Cắt cho file và thư mục. Muốn chuyển file:</p>\n'
          '<ol>\n'
          '<li>Chọn file trong Finder, nhấn <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Mở thư mục cần chuyển tới.</li>\n'
          '<li>Nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd>. File được chuyển sang, không còn ở thư mục cũ.</li>\n'
          '</ol>\n'
          '<p>Nếu chỉ nhấn <kbd>⌘</kbd> <kbd>V</kbd> thì Finder tạo bản sao, file gốc vẫn ở chỗ cũ. Bạn cũng có thể kéo file sang thư mục mới.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> copy liền mấy thứ rồi dán từng thứ vào một biểu mẫu. Mac chỉ giữ lần copy cuối; có lịch sử clipboard thì thứ nào cũng còn.</p></div>\n'
          '\n'
          '<h2 id="thiet-bi">Dán sang iPhone, iPad</h2>\n'
          '<p>Bảng nhớ tạm chung (Universal Clipboard) cho bạn copy trên Mac rồi dán trên iPhone, iPad, và ngược lại. Tính năng chạy khi:</p>\n'
          '<ul>\n'
          '<li>Các thiết bị ở gần nhau.</li>\n'
          '<li>Cùng đăng nhập một Tài khoản Apple.</li>\n'
          '<li>Bật Bluetooth, Wi-Fi và Handoff (Handoff bật sẵn).</li>\n'
          '</ul>\n'
          '<p>Copy như bình thường trên máy này, dán như bình thường trên máy kia. Nội dung chỉ nằm đó một lúc, hoặc tới khi bạn copy thứ khác.</p>\n'
          '\n'
          '<h2 id="lich-su">Lấy lại thứ đã copy trước đó</h2>\n'
          '<p>Copy thứ mới là thứ cũ bị thay. Muốn xem thứ đang nằm trong clipboard, đọc bài <a href="{HOME}clipboard-o-dau-tren-mac/">clipboard trên Mac ở đâu</a>. Có hai cách lấy lại thứ cũ.</p>\n'
          '<h3>Spotlight, từ macOS 26</h3>\n'
          '<p>Nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, rồi <kbd>⌘</kbd> <kbd>4</kbd> để xem các lần copy gần đây. Chọn một mục, nhấn <kbd>⌘</kbd> <kbd>C</kbd>, rồi dán như thường. Lần đầu có thể phải bấm '
          '<b>Enable</b>.</p>\n'
          '<h3>Mintclip trong Tidymint</h3>\n'
          '<p>Mintclip giữ 100 lần copy gần nhất, cả ảnh và link. Nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd>, gõ một chữ bạn nhớ, bấm vào mục: Mintclip dán thẳng vào app bạn đang dùng.</p>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" '
          'loading="lazy"><figcaption>Mintclip trong Tidymint: các lần copy gần đây, mới nhất ở trên, xem trước ở dưới.</figcaption></figure>\n'
          '<p>Bật trong Tidymint ở <b>Công cụ → Mintclip</b>. Mọi thứ nằm trên máy bạn. Hướng dẫn đủ: <a href="{HOME}mintclip-lich-su-clipboard-mac/">lịch sử clipboard trên Mac</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>\n',
  'faq': [('Phím tắt copy, paste trên MacBook là gì?',
           'Command-C sao chép, Command-X cắt, Command-V dán. Option-Shift-Command-V dán và khớp kiểu chữ xung quanh. Các phím này dùng được ở hầu hết app.'),
          ('Cắt và dán file trên Mac thế nào?', 'Finder không có lệnh Cắt cho file. Chọn file, nhấn Command-C, mở thư mục mới rồi nhấn Option-Command-V. File được chuyển sang chứ không tạo bản sao.'),
          ('Vì sao không copy, dán được trong một app?',
           'Mỗi app tự quyết thứ gì được cắt, chép, dán. Khi không được, mục trong menu bị mờ và phím tắt không có tác dụng. Bài copy, paste không được trên Mac nói tiếp các bước.'),
          ('Clipboard trên Mac nằm ở đâu?', 'Mac chỉ nhớ lần copy cuối, xem được ở Finder, Sửa, Hiển thị Bảng nhớ tạm. Từ macOS 26, Spotlight hiện các lần copy gần đây: nhấn Command-Space rồi Command-4.')],
  'sources': [('Apple: Cách sao chép và dán trên máy Mac', 'https://support.apple.com/vi-vn/102553'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650'),
              ('Apple: Sử dụng Bảng nhớ tạm chung để sao chép và dán giữa các thiết bị Apple', 'https://support.apple.com/vi-vn/102430'),
              ('Apple: Tìm kiếm lịch sử Bảng nhớ tạm trên Mac (tiếng Anh)', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26')],
  'related': [],
  'more': [('Cách dán không định dạng trên Mac', '{HOME}dan-khong-dinh-dang-mac/', 'Chữ dán vào theo kiểu của tài liệu, ở mọi app.'),
           ('Copy, paste không được trên Mac', '{HOME}copy-paste-khong-duoc-mac/', 'Kiểm gì trước, khi ⌘C hay ⌘V không chạy.'),
           ('Lịch sử clipboard trên Mac', '{HOME}mintclip-lich-su-clipboard-mac/', 'Tìm và dán lại thứ đã copy từ mấy hôm trước.'),
           ('Gom file từ nhiều nơi về một kệ nổi', '{HOME}mintdrop-ke-tha-file-mac/', 'Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ.')],
  'alt': 'how-to-copy-and-paste-on-mac'},
 {'lang': 'vi',
  'slug': 'dan-khong-dinh-dang-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 phút đọc',
  'layout': 'A',
  'title': 'Cách dán không định dạng trên Mac (2026) | Tidymint',
  'desc': 'Dán chữ trên Mac không kèm phông, màu và link gốc: phím tắt Dán và khớp kiểu, các app dùng phím khác, đặt phím dễ bấm hơn và cách dán bằng một cú bấm.',
  'crumb': 'Dán không định dạng',
  'h1': 'Cách dán không định dạng trên Mac',
  'dek': 'Dán chữ mà không kèm phông, màu và link gốc. Phím tắt Dán và khớp kiểu của Mac, các app dùng phím khác, và cách đặt phím dễ bấm hơn.',
  'side': 'Giữ ⌥ rồi bấm để dán mọi thứ thành chữ thường.',
  'tldr': '',
  'toc': [('khop-kieu', 'Dùng Dán và khớp kiểu'), ('app-khac', 'App dùng phím khác'), ('phim-tat', 'Đặt phím dễ bấm hơn'), ('tidymint', 'Dán chữ thường bằng Mintclip'), ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Dán không định dạng trên Mac', ['Sao chép chữ bằng Command-C.', 'Bấm vào chỗ cần dán.', 'Nhấn Option-Shift-Command-V, hoặc chọn Sửa, Dán và khớp kiểu.']),
  'body': '\n'
          '<p>Bạn chép một đoạn trên web sang email, và nó hiện ra với phông khác, cỡ khác, kèm một link xanh bạn không cần.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> nhấn <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, hoặc chọn <b>Sửa → Dán và khớp kiểu</b>. Chữ sẽ theo phông, màu và cỡ của chữ xung quanh. '
          'Google Tài liệu dùng <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng được ở</th><th>Ghi chú</th></tr>\n'
          '<tr><td>⌥⇧⌘V hoặc Sửa → Dán và khớp kiểu</td><td>App có mục này</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>⇧⌘V</td><td>Google Tài liệu</td><td>Phím riêng của Google</td></tr>\n'
          '<tr><td>Phím tắt bạn tự đặt</td><td>App có mục này</td><td>Đặt trong cài đặt Bàn phím</td></tr>\n'
          '<tr><td>Mintclip: giữ ⌥ rồi bấm</td><td>Mọi app</td><td>Tidymint Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="khop-kieu">Dùng Dán và khớp kiểu</h2>\n'
          '<p>Đây là cách có sẵn, dùng được trong Mail, Ghi chú, Pages, TextEdit và đa số app trên Mac.</p>\n'
          '<ol>\n'
          '<li>Sao chép chữ bằng <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Bấm vào chỗ cần dán.</li>\n'
          '<li>Nhấn <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, hoặc chọn <b>Sửa → Dán và khớp kiểu</b>.</li>\n'
          '</ol>\n'
          '<p>Chữ vừa dán giờ giống chữ xung quanh. Menu Sửa không có mục này nghĩa là app đó không hỗ trợ.</p>\n'
          '<h3>Chỉ dán kiểu chữ</h3>\n'
          '<p>Nhiều app soạn thảo có cả chiều ngược lại: <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>C</kbd> chép kiểu của một đoạn chữ, <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> (Paste Style) áp kiểu đó cho chữ '
          'đang chọn.</p>\n'
          '\n'
          '<h2 id="app-khac">App dùng phím khác</h2>\n'
          '<p>Mỗi app tự đặt phím tắt. Xem menu Sửa của app trước.</p>\n'
          '<ul>\n'
          '<li><b>Google Tài liệu:</b> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>V</kbd> dán không kèm định dạng.</li>\n'
          '<li><b>App khác:</b> tìm trong menu Sửa mục kiểu Dán và khớp kiểu hay Dán đặc biệt (Paste Special).</li>\n'
          '</ul>\n'
          '<div class="ptip"><p><b>Mẹo:</b> gặp app khó tính, dán tạm vào một cửa sổ TextEdit đã chuyển sang chữ thường (<b>Định dạng → Tạo văn bản thuần túy</b>), chép lại từ đó rồi dán.</p></div>\n'
          '\n'
          '<h2 id="phim-tat">Đặt phím dễ bấm hơn</h2>\n'
          '<p>Bốn phím khá khó bấm. Bạn có thể đặt phím riêng cho Dán và khớp kiểu.</p>\n'
          '<ol>\n'
          '<li>Mở <b>Cài đặt hệ thống → Bàn phím → Phím tắt</b>, chọn <b>Phím tắt ứng dụng</b>.</li>\n'
          '<li>Bấm nút <b>Thêm</b> (<kbd>+</kbd>), ở menu Ứng dụng chọn <b>Tất cả ứng dụng</b>.</li>\n'
          '<li>Gõ đúng tên lệnh như trong menu vào ô <b>Tiêu đề menu</b>: <b>Dán và khớp kiểu</b>.</li>\n'
          '<li>Nhấn tổ hợp phím bạn muốn, rồi bấm <b>Xong</b>.</li>\n'
          '</ol>\n'
          '<p>Chọn phím chưa lệnh nào dùng. Apple ghi rõ: phím tắt trùng với lệnh khác sẽ không chạy.</p>\n'
          '\n'
          '<h2 id="tidymint">Dán chữ thường bằng Mintclip</h2>\n'
          '<p>Mintclip, phần lịch sử clipboard của Tidymint, giữ các lần copy gần đây. Bấm một mục là dán kèm định dạng. Có Tidymint Plus, giữ <kbd>⌥</kbd> khi bấm thì mục được dán thành chữ thường, '
          'vẫn giữ xuống dòng, ở mọi app.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd> để mở danh sách.</li>\n'
          '<li>Tìm mục cần dán, hoặc gõ một chữ trong đó.</li>\n'
          '<li>Giữ <kbd>⌥</kbd> rồi bấm vào mục.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" '
          'loading="lazy"><figcaption>Mintclip giữ các lần copy gần đây. Có Plus, giữ ⌥ rồi bấm để dán thành chữ thường.</figcaption></figure>\n<p>Xem thao tác này trong clip ngắn ở <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>\n'
          '<p>Dán thẳng vào app cần quyền Trợ năng cho Tidymint. Chưa cấp thì mục được đưa lên clipboard, bạn tự nhấn <kbd>⌘</kbd> <kbd>V</kbd>.</p>\n',
  'faq': [('Phím tắt dán không định dạng trên Mac là gì?',
           'Option-Shift-Command-V dán và khớp kiểu chữ xung quanh ở hầu hết app trên Mac, giống lệnh Sửa, Dán và khớp kiểu. Google Tài liệu dùng Shift-Command-V.'),
          ('Vì sao Option-Shift-Command-V không chạy ở vài app?', 'Mỗi app tự quyết có lệnh dán nào và phím gì. Menu Sửa không có mục Dán và khớp kiểu thì phím tắt này không làm gì ở app đó.'),
          ('Có cách nào để Mac luôn dán không định dạng?',
           'macOS không có cài đặt này. Bạn có thể đặt phím dễ bấm hơn cho Dán và khớp kiểu trong cài đặt Bàn phím, hoặc giữ Option rồi bấm một mục trong Mintclip để dán thành chữ thường.'),
          ('Dán và khớp kiểu làm gì?', 'Lệnh này dán lần copy cuối và cho nó phông, màu, cỡ chữ của đoạn chữ ở chỗ bạn dán, thay vì giữ kiểu chữ lúc copy.')],
  'sources': [('Apple: Cách sao chép và dán trên máy Mac', 'https://support.apple.com/vi-vn/102553'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650'),
              ('Apple: Tạo phím tắt cho ứng dụng trên Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp2271/mac'),
              ('Google: Phím tắt cho Google Tài liệu', 'https://support.google.com/docs/answer/179738?hl=vi'),
              ('Apple: Tạo, mở và chuyển đổi tài liệu trong TextEdit', 'https://support.apple.com/vi-vn/guide/textedit/txtee6663a0e/mac')],
  'related': [],
  'more': [('Cách copy, paste trên MacBook', '{HOME}cach-copy-paste-tren-macbook/', 'Đủ mọi cách chép, cắt, dán, cả với file.'),
           ('Copy, paste không được trên Mac', '{HOME}copy-paste-khong-duoc-mac/', 'Kiểm gì trước, khi ⌘C hay ⌘V không chạy.'),
           ('Lịch sử clipboard trên Mac', '{HOME}mintclip-lich-su-clipboard-mac/', 'Tìm và dán lại thứ đã copy từ mấy hôm trước.'),
           ('Chia đôi màn hình MacBook bằng một phím', '{HOME}mintangle-xep-cua-so-mac/', 'Hai cửa sổ cạnh nhau, chỉ một phím.')],
  'alt': 'paste-without-formatting-mac'},
 {'lang': 'vi',
  'slug': 'copy-paste-khong-duoc-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Copy, paste không được trên Mac: cách sửa | Tidymint',
  'desc': 'Copy, paste không được trên MacBook? Kiểm app, thoát rồi mở lại, cho phép app dán từ app khác, sửa Bảng nhớ tạm chung và cách xoá clipboard trên Mac.',
  'crumb': 'Copy, paste không được',
  'h1': 'Copy, paste không được trên Mac: cách sửa',
  'dek': 'Khi ⌘C hay ⌘V không làm gì trên Mac. Kiểm gì trước, cách lấy lại việc dán ở một app hay mọi app, sửa việc dán giữa các thiết bị, và cách xoá clipboard.',
  'side': 'Lịch sử clipboard tạm dừng được, xoá được.',
  'tldr': '',
  'toc': [('kiem-app', 'Xem app có cho làm không'),
          ('mo-lai', 'Thoát app, rồi khởi động lại máy'),
          ('cho-phep', 'Cho app dán từ app khác'),
          ('thiet-bi', 'Sửa việc dán giữa các thiết bị'),
          ('xoa', 'Xoá clipboard'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Sửa copy, paste trên Mac',
            ['Mở menu Sửa: Sao chép hay Dán bị mờ nghĩa là app không cho làm ở đó.',
             'Thoát app bằng Command-Q rồi mở lại.',
             'Vẫn lỗi thì khởi động lại máy.',
             'Với thiết bị khác, kiểm cùng Tài khoản Apple, Bluetooth, Wi-Fi và Handoff.']),
  'body': '\n'
          '<p>Bạn nhấn <kbd>⌘</kbd> <kbd>C</kbd> rồi <kbd>⌘</kbd> <kbd>V</kbd> mà chẳng có gì hiện ra. Hoặc dán ra thứ đã copy từ một tiếng trước.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> mở menu <b>Sửa</b> trước. Sao chép hay Dán bị mờ là app không cho làm ở đó. Không mờ thì thoát app bằng <kbd>⌘</kbd> <kbd>Q</kbd> rồi mở lại, vẫn '
          'lỗi thì khởi động lại máy. Dán sang iPhone cần cùng Tài khoản Apple, bật Bluetooth, Wi-Fi và Handoff ở cả hai máy.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Hiện tượng</th><th>Lý do hay gặp</th><th>Thử</th></tr>\n'
          '<tr><td>Sao chép hay Dán bị mờ</td><td>App không cho làm ở đó</td><td>Kéo thả, hoặc chép từ chỗ khác</td></tr>\n'
          '<tr><td>Một app không dán được</td><td>App đó bị treo</td><td>Thoát rồi mở lại</td></tr>\n'
          '<tr><td>Không app nào dán được</td><td>Máy cần khởi động lại</td><td>Khởi động lại</td></tr>\n'
          '<tr><td>App hỏi xin dán từ app khác</td><td>macOS kiểm quyền riêng tư</td><td>Cho phép, hoặc đổi trong Cài đặt</td></tr>\n'
          '<tr><td>iPhone không nhận nội dung</td><td>Bảng nhớ tạm chung chưa đủ điều kiện</td><td>Cùng tài khoản, Bluetooth, Wi-Fi, Handoff</td></tr></table></div>\n'
          '\n'
          '<h2 id="kiem-app">Xem app có cho làm không</h2>\n'
          '<p>Mỗi app tự quyết thứ gì được cắt, chép, dán và ở đâu. Khi không được, mục trong menu bị mờ và phím tắt không có tác dụng.</p>\n'
          '<ol>\n'
          '<li>Chọn lại thứ cần chép, rồi mở menu <b>Sửa</b>.</li>\n'
          '<li>Xem <b>Sao chép</b>, <b>Cắt</b>, <b>Dán</b>: bị mờ là không làm được ở đây.</li>\n'
          '</ol>\n'
          '<p>File và thư mục là trường hợp hay gặp: Finder không có lệnh Cắt cho chúng. Chép bằng <kbd>⌘</kbd> <kbd>C</kbd>, chuyển bằng <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd>, hoặc kéo file '
          'sang.</p>\n'
          '\n'
          '<h2 id="mo-lai">Thoát app, rồi khởi động lại máy</h2>\n'
          '<p>Menu vẫn có lệnh mà không có gì xảy ra thì thử từ bước nhỏ.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>Q</kbd> trong app, rồi mở lại app.</li>\n'
          '<li>App không chịu thoát: nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, chọn app, bấm <b>Bắt buộc thoát</b>. Với Finder, nút này là <b>Khởi chạy lại</b>.</li>\n'
          '<li>Mọi app đều lỗi: chọn <b>menu Apple → Khởi động lại</b>.</li>\n'
          '</ol>\n'
          '<p>Bắt buộc thoát không cho app kịp lưu, nên lưu bài trước nếu được.</p>\n'
          '\n'
          '<h2 id="cho-phep">Cho app dán từ app khác</h2>\n'
          '<p>Từ macOS 15.4, macOS hỏi trước khi một app tự đọc clipboard mà bạn không chọn Dán. App lịch sử clipboard và vài app chat, app điền biểu mẫu sẽ gặp hỏi này. Chọn cho phép với app bạn '
          'tin.</p>\n'
          '<p>Muốn đổi lại, mở <b>Cài đặt hệ thống → Quyền riêng tư &amp; Bảo mật</b>, tìm mục <b>Paste from Other Apps</b>. Lần <kbd>⌘</kbd> <kbd>V</kbd> do chính bạn nhấn thì không bao giờ bị '
          'chặn.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> dán ra thứ cũ thì copy lại và mở menu Sửa ngay. Sao chép bị mờ nghĩa là lần copy đầu chưa hề diễn ra.</p></div>\n'
          '\n'
          '<h2 id="thiet-bi">Sửa việc dán giữa các thiết bị</h2>\n'
          '<p>Bảng nhớ tạm chung đưa nội dung bạn copy sang iPhone, iPad hay Mac ở gần. Kiểm từng máy:</p>\n'
          '<ul>\n'
          '<li>Cùng đăng nhập một Tài khoản Apple.</li>\n'
          '<li>Bật Bluetooth, Wi-Fi và Handoff.</li>\n'
          '<li>Các máy ở gần nhau.</li>\n'
          '</ul>\n'
          '<p>Vẫn không được? Apple gợi ý cài bản cập nhật và khởi động lại cả hai máy. Nội dung chỉ nằm đó một lúc, nên dán ngay sau khi copy.</p>\n'
          '\n'
          '<h2 id="xoa">Xoá clipboard</h2>\n'
          '<p>Copy thứ mới là thứ cũ bị thay. Muốn xem clipboard đang giữ gì trước, đọc bài <a href="{HOME}clipboard-o-dau-tren-mac/">clipboard trên Mac ở đâu</a>. Từ macOS 26, Spotlight còn giữ các lần copy gần đây:</p>\n'
          '<ul>\n'
          '<li><b>Xem các lần copy gần đây:</b> nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, rồi <kbd>⌘</kbd> <kbd>4</kbd>.</li>\n'
          '<li><b>Xoá:</b> ở màn đó, bấm nút <b>Thêm</b> (More) cạnh ô tìm, chọn <b>Xoá lịch sử</b> (Clear History).</li>\n'
          '</ul>\n'
          '<h3>Với Mintclip</h3>\n'
          '<p>Mintclip, phần lịch sử clipboard của Tidymint, cho xoá một mục, 15 phút vừa qua, một giờ vừa qua hoặc tất cả. Mintclip bỏ qua nội dung trình quản lý mật khẩu đánh dấu bí mật, và các '
          'app bạn thêm vào danh sách loại trừ.</p>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" '
          'loading="lazy"><figcaption>Mintclip trong Tidymint: xoá một mục, một giờ vừa qua, hoặc mọi thứ bạn đã copy.</figcaption></figure>\n'
          '<p>Hướng dẫn đủ: <a href="{HOME}mintclip-lich-su-clipboard-mac/">lịch sử clipboard trên Mac</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>\n',
  'faq': [('Vì sao MacBook không copy, paste được?',
           'Hay gặp nhất là app không cho làm ở đó, mục trong menu Sửa bị mờ. Nếu không, thoát rồi mở lại app, rồi khởi động lại máy. Dán sang thiết bị khác cần thiết lập Bảng nhớ tạm chung.'),
          ('Xoá clipboard trên Mac thế nào?', 'Copy thứ mới là thứ cũ bị thay. Từ macOS 26, mở màn clipboard của Spotlight bằng Command-Space rồi Command-4, bấm nút Thêm và chọn Xoá lịch sử.'),
          ('Vì sao Mac hỏi app có được dán từ app khác không?',
           'Từ macOS 15.4, macOS hỏi trước khi một app đọc clipboard mà bạn không chọn Dán. Cho phép app bạn tin, đổi lại sau ở Cài đặt hệ thống, Quyền riêng tư & Bảo mật.'),
          ('Vì sao không dán được từ iPhone sang Mac?',
           'Bảng nhớ tạm chung cần hai máy ở gần, cùng Tài khoản Apple, bật Bluetooth, Wi-Fi và Handoff. Apple cũng gợi ý cập nhật và khởi động lại cả hai máy.')],
  'sources': [('Apple: Cách sao chép và dán trên máy Mac', 'https://support.apple.com/vi-vn/102553'),
              ('Apple: Cách bắt buộc thoát ứng dụng trên máy Mac', 'https://support.apple.com/vi-vn/102586'),
              ('Apple: Sử dụng Bảng nhớ tạm chung để sao chép và dán giữa các thiết bị Apple', 'https://support.apple.com/vi-vn/102430'),
              ('Apple: Tìm kiếm lịch sử Bảng nhớ tạm trên Mac (tiếng Anh)', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26'),
              ('Apple Developer: NSPasteboard access behavior, macOS 15.4 (tiếng Anh)', 'https://developer.apple.com/documentation/appkit/nspasteboard/accessbehavior-86972')],
  'related': [],
  'more': [('Cách copy, paste trên MacBook', '{HOME}cach-copy-paste-tren-macbook/', 'Đủ mọi cách chép, cắt, dán, cả với file.'),
           ('Cách dán không định dạng trên Mac', '{HOME}dan-khong-dinh-dang-mac/', 'Chữ dán vào theo kiểu của tài liệu, ở mọi app.'),
           ('Kéo thả không được trên Mac', '{HOME}keo-tha-khong-duoc-mac/', 'Kiểm gì khi file không kéo được.'),
           ('Lịch sử clipboard trên Mac', '{HOME}mintclip-lich-su-clipboard-mac/', 'Tìm và dán lại thứ đã copy từ mấy hôm trước.')],
  'alt': 'copy-paste-not-working-mac'},
 {'lang': 'en',
  'slug': 'customize-menu-bar-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'How to Customize the Menu Bar on Mac (2026) | Tidymint',
  'desc': 'Customize the Mac menu bar: choose which icons show, move or remove them with Command-drag, hide the menu bar, and gather app icons into groups.',
  'crumb': 'Customize the menu bar',
  'h1': 'How to Customize the Menu Bar on Mac',
  'dek': "Choose which icons sit in your Mac's menu bar, put them in the order you like, hide the bar itself, and deal with app icons that crowd it or slide behind the notch.",
  'side': 'Gather menu bar icons into groups, one click away.',
  'tldr': '',
  'toc': [('settings', 'Choose which icons show'),
          ('move', 'Move or remove an icon'),
          ('hide', 'Hide the menu bar'),
          ('crowded', 'When app icons crowd the bar'),
          ('mintbar', 'Gather icons into groups with Mintbar'),
          ('faq', 'FAQ')],
  'howto': ('Choose which icons show in the Mac menu bar',
            ['Choose Apple menu, System Settings, then click Menu Bar.', 'Under Menu Bar Controls, turn items on or off.', 'Under Allow in the Menu Bar, turn app icons on or off.']),
  'body': '\n'
          "<p>Wi-Fi, battery, a VPN, cloud sync, a chat app, a screen recorder: every app you install wants a spot at the top right of your screen, until you can't find the one you need.</p>\n"
          '<p class="answer"><b>The short answer:</b> open <b>System Settings → Menu Bar</b> to choose which system items and app icons appear. To rearrange icons, hold <kbd>⌘</kbd> and drag them; '
          'drag one off the bar while holding <kbd>⌘</kbd> to remove it. To keep app icons without the clutter, gather them into groups with Mintbar.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>What it does</th><th>Note</th></tr>\n'
          '<tr><td>Menu Bar settings</td><td>Shows or hides system items and app icons</td><td>Built into macOS</td></tr>\n'
          '<tr><td>⌘-drag</td><td>Moves or removes an icon</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Automatically hide the menu bar</td><td>Hides the whole bar until you point at it</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Mintbar groups</td><td>Puts app icons behind one group icon</td><td>Tidymint, 2 groups free</td></tr></table></div>\n'
          '\n'
          '<h2 id="settings">Choose which icons show</h2>\n'
          '<p>Most icons can be switched on or off in one place.</p>\n'
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings</b>, then click <b>Menu Bar</b> in the sidebar.</li>\n'
          '<li>Under <b>Menu Bar Controls</b>, turn items such as Wi-Fi, Bluetooth, Battery or Sound on or off.</li>\n'
          "<li>For some items, pick <b>Show When Active</b> to see the icon only while it's in use.</li>\n"
          "<li>Under <b>Allow in the Menu Bar</b>, turn off the apps whose icon you don't want.</li>\n"
          '</ol>\n'
          '<p>The clock always stays. More controls live in Control Center, and you can drag them to the menu bar when you customize Control Center.</p>\n'
          '<h3>Battery percentage</h3>\n'
          '<p>Click <b>Battery Options</b> next to Battery on the same page to show the percentage. It always shows when Battery sits in Control Center.</p>\n'
          '\n'
          '<h2 id="move">Move or remove an icon</h2>\n'
          '<ol>\n'
          '<li>Hold <kbd>⌘</kbd>.</li>\n'
          '<li>Drag an icon left or right, and let go where you want it.</li>\n'
          '<li>To remove it, keep holding <kbd>⌘</kbd> and drag the icon off the menu bar.</li>\n'
          '</ol>\n'
          '<p>An app you remove this way keeps running. To bring an app icon back, turn it on again under <b>Allow in the Menu Bar</b>.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> put the icons you use most at the right end, next to the clock. On a smaller screen, the ones at the left end are the first to get '
          'squeezed.</p></div>\n'
          '\n'
          '<h2 id="hide">Hide the menu bar</h2>\n'
          '<p>In <b>System Settings → Menu Bar</b>, set <b>Automatically hide and show the menu bar</b>:</p>\n'
          '<ul>\n'
          '<li><b>Always:</b> hidden until you move the pointer to the top of the screen.</li>\n'
          '<li><b>On Desktop Only</b> or <b>In Full Screen Only:</b> hidden in one case only.</li>\n'
          '<li><b>Never:</b> always shown.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="crowded">When app icons crowd the bar</h2>\n'
          '<p>App menus on the left and icons on the right share the same bar. When an app has long menus, icons at the left of the icon area can be pushed out of sight. On a MacBook with a notch, '
          'the space in the middle is taken, and users report icons hidden behind it.</p>\n'
          '<p>Turning icons off in Menu Bar settings frees space but you lose the icon. To keep every icon reachable, group them.</p>\n'
          '\n'
          '<h2 id="mintbar">Gather icons into groups with Mintbar</h2>\n'
          '<p>Mintbar, the menu bar tool in Tidymint, puts the icons of the apps you choose behind one group icon. Click the group and its apps open right below; click one to open its menu. No app '
          'is quit.</p>\n'
          '<ol>\n'
          '<li>In Tidymint, choose <b>Tools → Mintbar</b> and click <b>Turn on</b>.</li>\n'
          '<li>On macOS 27, allow Accessibility and Screen &amp; System Audio Recording for Tidymint when asked.</li>\n'
          '<li>Under <b>Groups</b>, click <b>New group</b>, then tick the apps to gather.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="The Mintbar page in Tidymint: the apps with a menu bar icon and two groups, AI and Connection" width="1600" height="1079" '
          'loading="lazy"><figcaption>The Mintbar page: which group each app is in, and the two groups in use.</figcaption></figure>\n'
          '<p>Two groups of 4 apps each are free; Plus has no limit. The full walk-through: <a href="{HOME}mintbar-tidy-menu-bar-mac/">tidy a crowded menu bar with Mintbar</a>. Each trick in a short clip: <a href="{HOME}mintbar-tips/">Mintbar tips</a>.</p>\n',
  'faq': [('How do I remove icons from the menu bar on Mac?',
           'Hold Command and drag the icon off the menu bar. Or open System Settings, Menu Bar, and turn the item off under Menu Bar Controls or Allow in the Menu Bar.'),
          ('How do I rearrange menu bar icons on Mac?', 'Hold the Command key and drag an icon to a new spot in the menu bar, then let go.'),
          ('How do I hide the menu bar on Mac?', 'Open System Settings, Menu Bar, and set Automatically hide and show the menu bar to Always. Move the pointer to the top of the screen to show it.'),
          ('Why are some menu bar icons missing?',
           "They may be turned off in Menu Bar settings, or pushed out of sight when an app's menus are long. On MacBooks with a notch, users also report icons hidden behind it.")],
  'sources': [("Apple: What's in the menu bar on Mac?", 'https://support.apple.com/guide/mac-help/mchlp1446/mac'),
              ('Apple: Change Menu Bar settings on Mac', 'https://support.apple.com/guide/mac-help/mchlad96d366/mac'),
              ('Apple Community: menu bar items hidden by the notch (user reports)', 'https://discussions.apple.com/thread/255503848')],
  'related': [],
  'more': [('Mintbar tips, with short clips', '{HOME}mintbar-tips/', 'Open a group, widgets, shortcuts, in short clips.'),            ('Tidy a crowded menu bar with Mintbar', '{HOME}mintbar-tidy-menu-bar-mac/', 'Gather icons into groups, each one click away.'),
           ('How to stop apps opening at startup', '{HOME}stop-apps-opening-at-startup-mac/', 'Fewer apps at login means fewer icons up top.'),
           ('How to split screen on Mac', '{HOME}mintangle-window-tiling-mac/', 'Two windows side by side, with one key.'),            ('Mintangle tips, with short clips', '{HOME}mintangle-tips/', 'Halves, corners, thirds, in short clips.'),
           ('How to copy and paste on Mac', '{HOME}how-to-copy-and-paste-on-mac/', 'Every way to copy, cut and paste, including files.')],
  'alt': 'tuy-chinh-thanh-menu-mac'},
 {'lang': 'en',
  'slug': 'drag-and-drop-not-working-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 min read',
  'layout': 'A',
  'title': 'Drag and Drop Not Working on Mac? How to Fix It | Tidymint',
  'desc': 'Drag and drop not working on Mac? Relaunch Finder, restart, check trackpad dragging settings, move files with the keyboard, or use a drop shelf.',
  'crumb': 'Drag and drop not working',
  'h1': 'Drag and Drop Not Working on Mac? How to Fix It',
  'dek': "When files won't drag, or snap back when you let go. Relaunch Finder, restart, check how your trackpad drags, and move files with the keyboard or a shelf when dragging is awkward.",
  'side': 'Gather files on a shelf, then drop each where it belongs.',
  'tldr': '',
  'toc': [('finder', 'Relaunch Finder'),
          ('restart', 'Restart your Mac'),
          ('trackpad', 'Check how your trackpad drags'),
          ('keyboard', 'Move files with the keyboard instead'),
          ('shelf', 'Use a shelf for long drags'),
          ('faq', 'FAQ')],
  'howto': ('Fix drag and drop on Mac',
            ['Press Option-Command-Esc, select Finder and click Relaunch.',
             'If it still fails, choose Apple menu, Restart.',
             'On a trackpad, check Accessibility, Pointer Control, Trackpad Options for the dragging style.',
             'Move files with Command-C, then Option-Command-V.']),
  'body': '\n'
          "<p>You drag a file to a folder and nothing happens: it won't lift, or it jumps back the moment you let go.</p>\n"
          '<p class="answer"><b>The short answer:</b> press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, select <b>Finder</b> and click <b>Relaunch</b>. If that doesn\'t help, restart your Mac. On a '
          'trackpad, check whether you set three finger drag in <b>Accessibility → Pointer Control → Trackpad Options</b>. Meanwhile, move files with <kbd>⌘</kbd> <kbd>C</kbd> then <kbd>⌥</kbd> '
          '<kbd>⌘</kbd> <kbd>V</kbd>.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Try</th><th>Fixes</th><th>Note</th></tr>\n'
          '<tr><td>Relaunch Finder</td><td>Finder stuck</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Restart</td><td>Dragging broken in every app</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Trackpad Options</td><td>Drags that start or end at the wrong time</td><td>Built into macOS</td></tr>\n'
          '<tr><td>⌘C, then ⌥⌘V</td><td>Moving files without dragging</td><td>Finder</td></tr>\n'
          '<tr><td>Mintdrop shelf</td><td>Long drags between far folders</td><td>Tidymint</td></tr></table></div>\n'
          '\n'
          '<h2 id="finder">Relaunch Finder</h2>\n'
          '<p>Finder handles every file drag on your desktop and in its windows. When it stops responding, drags stop too.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, or choose <b>Apple menu → Force Quit</b>.</li>\n'
          '<li>Select <b>Finder</b>.</li>\n'
          '<li>Click <b>Relaunch</b>.</li>\n'
          '</ol>\n'
          '<p>Finder windows close and Finder opens again. Your files are not touched.</p>\n'
          '\n'
          '<h2 id="restart">Restart your Mac</h2>\n'
          "<p>If dragging fails in every app, not only in Finder, choose <b>Apple menu → Restart</b>. Save your work first. If the Mac won't restart, Apple's advice is to hold the power button for "
          'up to 10 seconds until it turns off, then press it again.</p>\n'
          '\n'
          '<h2 id="trackpad">Check how your trackpad drags</h2>\n'
          '<p>On trackpads that support Force Touch, macOS offers other dragging styles, such as three finger drag. If you or someone else turned one on, a normal click-and-drag may not behave as '
          'you expect.</p>\n'
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings → Accessibility → Pointer Control</b>.</li>\n'
          '<li>Click <b>Trackpad Options</b>.</li>\n'
          '<li>Look at <b>Use trackpad for dragging</b> and the dragging style next to it. Turn it off, or pick the style you want, then click <b>OK</b>.</li>\n'
          '</ol>\n'
          '<p>With three finger drag on, you drag items with three fingers, then click or tap to drop them.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> in Finder, dropping a file on a folder of the same disk moves it. Hold <kbd>⌥</kbd> as you drop to make a copy instead.</p></div>\n'
          '\n'
          '<h2 id="keyboard">Move files with the keyboard instead</h2>\n'
          '<ol>\n'
          '<li>Select the file in Finder and press <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Open the folder it should go to.</li>\n'
          '<li>Press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> to move it there.</li>\n'
          '</ol>\n'
          "<p>A plain <kbd>⌘</kbd> <kbd>V</kbd> makes a copy instead. Both work when dragging doesn't.</p>\n"
          '\n'
          '<h2 id="shelf">Use a shelf for long drags</h2>\n'
          '<p>Dragging fails most often on long trips: from Downloads to a folder buried three levels down, or across desktops. Mintdrop, the drop shelf in Tidymint, splits the trip in two.</p>\n'
          '<ol>\n'
          '<li>In Tidymint, choose <b>Tools → Mintdrop</b> and click <b>Turn on</b>. No permission is needed.</li>\n'
          '<li>Drag files and shake the pointer, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>: the shelf appears. Drop the files on it.</li>\n'
          '<li>Open the destination, then drag each file off the shelf to where it belongs.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintdrop.jpg" alt="The Mintdrop page in Tidymint with the floating shelf holding four files: a photo, an image, a PDF and a text file" '
          'width="1600" height="891" loading="lazy"><figcaption>Mintdrop in Tidymint: files wait on the shelf until you drop each one where it goes.</figcaption></figure>\n'
          '<p>Dropped in the wrong place? Undo on the shelf puts the file back. The full walk-through: <a href="{HOME}mintdrop-drop-shelf-mac/">gather files on one floating shelf</a>. Each trick in a short clip: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>\n',
  'faq': [('Why is drag and drop not working on my Mac?',
           'Finder may have stopped responding: relaunch it from the Force Quit window. If dragging fails in every app, restart. On a trackpad, check the dragging style in Pointer Control, Trackpad '
           'Options.'),
          ('How do I relaunch Finder?', 'Press Option-Command-Esc, or choose Force Quit from the Apple menu. Select Finder and click Relaunch. Finder windows close and Finder opens again.'),
          ('How do I turn on three finger drag?',
           'Open System Settings, Accessibility, Pointer Control, Trackpad Options. Turn on Use trackpad for dragging, choose Three Finger Drag, then click OK. It needs a Force Touch trackpad.'),
          ('How can I move files without dragging?', 'Select the file, press Command-C, open the new folder and press Option-Command-V. The file moves. Command-V alone makes a copy instead.')],
  'sources': [('Apple: How to force an app to quit on Mac (Relaunch Finder)', 'https://support.apple.com/102586'),
              ('Apple: Turn on three finger drag for your Mac trackpad', 'https://support.apple.com/102341'),
              ('Apple: Use Multi-Touch gestures on Mac', 'https://support.apple.com/102482'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/102650'),
              ('Apple: How to copy and paste on Mac', 'https://support.apple.com/102553')],
  'related': [],
  'more': [('Gather files on one floating shelf', '{HOME}mintdrop-drop-shelf-mac/', 'Drag files from several folders, then drop each where it goes.'),
           ('How to copy and paste on Mac', '{HOME}how-to-copy-and-paste-on-mac/', 'Every way to copy, cut and paste, including files.'),
           ('Copy and paste not working on Mac?', '{HOME}copy-paste-not-working-mac/', 'What to check, in order, when ⌘C or ⌘V does nothing.'),
           ('How to split screen on Mac', '{HOME}mintangle-window-tiling-mac/', 'Two windows side by side, so you can drag between them.')],
  'alt': 'keo-tha-khong-duoc-mac'},
 {'lang': 'en',
  'slug': 'find-large-files-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'How to Find Large Files on Mac and Free Up Space | Tidymint',
  'desc': 'Find large files on Mac: Storage settings sorted by size, the File Browser, and a disk map that shows which folders take the most space. Nothing is ticked.',
  'crumb': 'Find large files',
  'h1': 'How to Find Large Files on Mac',
  'dek': 'See which files and folders take the most space on your Mac. Storage settings sorted by size, the File Browser, and a map of your disk, before you delete anything.',
  'side': 'See which folders take the most space, then decide.',
  'tldr': '',
  'toc': [('storage', 'Sort your documents by size'), ('browser', 'Look folder by folder'), ('before', 'Before you delete'), ('tidymint', 'Find large files with Tidymint'), ('faq', 'FAQ')],
  'howto': ('Find large files on Mac',
            ['Choose Apple menu, System Settings, General, Storage.',
             'Click the Info button next to Documents.',
             'Click the large files button, or sort by Size.',
             "Select a file you don't need and click Delete, or Show in Finder."]),
  'body': '\n'
          '<p>Your Mac says the disk is almost full, and you have no idea which files are doing it. A few large videos or old exports often take more space than thousands of small files.</p>\n'
          '<p class="answer"><b>The short answer:</b> open <b>System Settings → General → Storage</b>, click the <b>Info</b> button next to <b>Documents</b>, then view large files or sort by '
          '<b>Size</b>. <b>File Browser</b> in the same window shows how much each folder takes. To see your whole disk as a map, use Space Lens and Large Files in Tidymint.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>Shows</th><th>Note</th></tr>\n'
          '<tr><td>Storage → Documents</td><td>Your files, largest first</td><td>Built into macOS</td></tr>\n'
          '<tr><td>File Browser</td><td>Space used by each folder</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Large Files in Tidymint</td><td>Files over 100 MB, nothing ticked</td><td>Free</td></tr>\n'
          '<tr><td>Space Lens in Tidymint</td><td>Every folder as a bubble, by size</td><td>Free</td></tr></table></div>\n'
          '\n'
          '<h2 id="storage">Sort your documents by size</h2>\n'
          '<p>macOS already lists your files by size. It takes four clicks.</p>\n'
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings</b>, click <b>General</b>, then <b>Storage</b>.</li>\n'
          '<li>Next to <b>Documents</b>, click the <b>Info</b> button.</li>\n'
          '<li>Click the button for large files, or click <b>Size</b> at the top to sort.</li>\n'
          "<li>Select a file you don't need, then click <b>Delete</b>. To look first, click <b>Show in Finder</b>.</li>\n"
          '</ol>\n'
          "<p>Documents covers files in your home folder that aren't in another category, including videos and photos outside your photo library.</p>\n"
          '<h3>Other categories</h3>\n'
          '<p>The same Storage page has Info buttons for Applications, iOS files, Mail, Messages and more. Messages often holds large videos from old chats.</p>\n'
          '\n'
          '<h2 id="browser">Look folder by folder</h2>\n'
          '<p>In the Documents window, click <b>File Browser</b>. It shows the folders in your file system and how much space each one uses. Open the largest, then the largest inside it.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> sort by <b>Last Accessed</b> instead of Size. A big file you haven\'t opened in a year is usually the easiest one to let go.</p></div>\n'
          '\n'
          '<h2 id="before">Before you delete</h2>\n'
          '<ul>\n'
          '<li><b>Open it first.</b> A file named "export-final" can still be the only copy.</li>\n'
          "<li><b>Leave app folders alone.</b> Large files inside an app's own folder are often part of how it works. Clean those from the app or with a tool that knows them.</li>\n"
          '<li><b>Check System Data separately.</b> macOS manages it and you can\'t delete files there from Storage. Our guide to <a href="{HOME}clear-system-data-mac/">clearing System Data</a> '
          'covers what you can do.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tidymint">Find large files with Tidymint</h2>\n'
          '<p>Tidymint has two pages for this, both free to clean, both sending files to the Trash so you can put them back.</p>\n'
          '<ol>\n'
          '<li><b>Large Files:</b> click <b>Scan</b>. It lists files over 100 MB, by size or by how long since you opened them. Nothing is ticked: you choose.</li>\n'
          "<li><b>Space Lens:</b> shows each folder as a bubble, larger for more space. Click a folder to open it, tick what you don't need, and move it to the Trash.</li>\n"
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../lens.jpg" alt="Space Lens in Tidymint: each folder is a bubble, sized by the space it takes" width="1600" height="1079" '
          'loading="lazy"><figcaption>Space Lens in Tidymint: the bigger the bubble, the more space the folder takes.</figcaption></figure>\n'
          '<p>Space Lens marks protected folders and won\'t remove them. For a full clean-up plan, see <a href="{HOME}free-up-space-mac/">10 safe ways to free up space</a>.</p>\n',
  'faq': [('How do I find large files on my Mac?',
           'Open System Settings, General, Storage. Click the Info button next to Documents, then view large files or sort by Size. File Browser shows which folders use the most space.'),
          ('How do I see what is taking up space on my Mac?',
           'The Storage page shows a bar by category: Applications, Documents, Photos, System Data and more. Open a category with its Info button to see and remove its files.'),
          ('Is it safe to delete large files on a Mac?',
           "Your own files, such as old videos and exports, yes, once you've checked you don't need them. Leave files inside app folders and system folders to the app or macOS."),
          ('What counts as a large file in Tidymint?', 'The Large Files page lists files over 100 MB. Nothing is ticked, and everything you remove goes to the Trash first.')],
  'sources': [('Apple: Change Storage settings on Mac', 'https://support.apple.com/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Find and delete files on your Mac', 'https://support.apple.com/guide/mac-help/syspf5a64aa6/mac'),
              ('Apple: Free up storage space on Mac', 'https://support.apple.com/102624')],
  'related': [],
  'more': [('How to free up space on Mac: 10 safe ways', '{HOME}free-up-space-mac/', 'Caches, downloads, large and duplicate files, old apps.'),
           ('How to clear System Data on Mac', '{HOME}clear-system-data-mac/', 'What it contains, and 7 safe ways to shrink it.'),
           ('How to remove duplicate files on Mac', '{HOME}remove-duplicate-files-mac/', 'Find copies without breaking a project.'),
           ('Why your Mac keeps filling up on its own', '{HOME}mac-storage-keeps-filling-up/', 'Six things that quietly eat space.')],
  'alt': 'tim-file-lon-tren-mac'},
 {'lang': 'vi',
  'slug': 'tuy-chinh-thanh-menu-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Cách tuỳ chỉnh thanh menu trên Mac (2026) | Tidymint',
  'desc': 'Tuỳ chỉnh thanh menu trên Mac: chọn icon nào hiện, giữ Command để kéo đổi chỗ hay bỏ icon, tự ẩn thanh menu, và gom icon app vào nhóm cho gọn.',
  'crumb': 'Tuỳ chỉnh thanh menu',
  'h1': 'Cách tuỳ chỉnh menu bar (thanh menu) trên Mac',
  'dek': 'Chọn icon nào nằm trên menu bar, xếp theo thứ tự bạn muốn, tự ẩn cả thanh, và xử lý icon app chiếm chỗ hay bị tai thỏ che.',
  'side': 'Gom icon menu bar vào nhóm, bấm là mở.',
  'tldr': '',
  'toc': [('cai-dat', 'Chọn icon nào hiện'),
          ('doi-cho', 'Đổi chỗ hoặc bỏ một icon'),
          ('an', 'Tự ẩn menu bar'),
          ('chat', 'Khi icon app chiếm chỗ'),
          ('mintbar', 'Gom icon vào nhóm với Mintbar'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Chọn icon hiện trên menu bar của Mac',
            ['Chọn menu Apple, Cài đặt hệ thống, rồi bấm Thanh menu.', 'Ở Điều khiển thanh menu, bật hoặc tắt từng mục.', 'Ở Cho phép trong thanh menu, bật hoặc tắt icon của từng app.']),
  'body': '\n'
          '<p>Wi-Fi, pin, VPN, ổ đám mây, app chat, app quay màn hình: app nào cài vào cũng muốn một chỗ ở góc trên bên phải, tới lúc bạn không tìm ra icon mình cần.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> mở <b>Cài đặt hệ thống → Thanh menu</b> để chọn mục hệ thống và icon app nào được hiện. Đổi chỗ icon: giữ <kbd>⌘</kbd> rồi kéo; vẫn giữ <kbd>⌘</kbd> '
          'và kéo icon ra khỏi thanh là bỏ. Muốn giữ icon mà vẫn gọn, gom chúng vào nhóm bằng Mintbar.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Làm được gì</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Cài đặt Thanh menu</td><td>Hiện hoặc ẩn mục hệ thống, icon app</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Giữ ⌘ rồi kéo</td><td>Đổi chỗ hoặc bỏ icon</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Tự động ẩn thanh menu</td><td>Ẩn cả thanh tới khi trỏ chuột lên</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Nhóm của Mintbar</td><td>Gom icon app sau một icon nhóm</td><td>Tidymint, 2 nhóm miễn phí</td></tr></table></div>\n'
          '\n'
          '<h2 id="cai-dat">Chọn icon nào hiện</h2>\n'
          '<p>Phần lớn icon bật tắt được ở một chỗ.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, bấm <b>Thanh menu</b> ở thanh bên.</li>\n'
          '<li>Ở <b>Điều khiển thanh menu</b>, bật hoặc tắt các mục như Wi-Fi, Bluetooth, Pin, Âm thanh.</li>\n'
          '<li>Với vài mục, chọn <b>Hiển thị khi đang hoạt động</b> để icon chỉ hiện lúc đang dùng.</li>\n'
          '<li>Ở <b>Cho phép trong thanh menu</b>, tắt những app bạn không muốn thấy icon.</li>\n'
          '</ol>\n'
          '<p>Đồng hồ luôn hiện. Các điều khiển khác nằm trong Trung tâm điều khiển; khi tuỳ chỉnh Trung tâm điều khiển, bạn kéo được chúng lên menu bar.</p>\n'
          '<h3>Hiện phần trăm pin</h3>\n'
          '<p>Ở cùng trang, bấm <b>Tùy chọn pin</b> cạnh mục Pin để hiện phần trăm. Phần trăm luôn hiện khi Pin nằm trong Trung tâm điều khiển.</p>\n'
          '\n'
          '<h2 id="doi-cho">Đổi chỗ hoặc bỏ một icon</h2>\n'
          '<ol>\n'
          '<li>Giữ phím <kbd>⌘</kbd>.</li>\n'
          '<li>Kéo icon sang trái hay phải, thả ở chỗ bạn muốn.</li>\n'
          '<li>Muốn bỏ, vẫn giữ <kbd>⌘</kbd> và kéo icon ra khỏi menu bar.</li>\n'
          '</ol>\n'
          '<p>App bị bỏ icon kiểu này vẫn chạy. Muốn icon app hiện lại, bật lại ở <b>Cho phép trong thanh menu</b>.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> để icon hay dùng nhất ở đầu bên phải, cạnh đồng hồ. Trên màn hình nhỏ, icon ở đầu bên trái là icon bị chèn mất trước.</p></div>\n'
          '\n'
          '<h2 id="an">Tự ẩn menu bar</h2>\n'
          '<p>Ở <b>Cài đặt hệ thống → Thanh menu</b>, chọn <b>Tự động ẩn và hiển thị thanh menu</b>:</p>\n'
          '<ul>\n'
          '<li><b>Luôn luôn:</b> ẩn tới khi bạn đưa con trỏ lên mép trên màn hình.</li>\n'
          '<li><b>Chỉ trên màn hình nền</b> hoặc <b>Chỉ khi ở toàn màn hình:</b> ẩn trong một trường hợp.</li>\n'
          '<li><b>Không:</b> luôn hiện.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="chat">Khi icon app chiếm chỗ</h2>\n'
          '<p>Menu của app bên trái và icon bên phải dùng chung một thanh. App có menu dài thì icon ở phía trái vùng icon có thể bị đẩy khuất. Trên MacBook có tai thỏ, phần giữa thanh bị chiếm, và '
          'người dùng báo có icon bị khuất sau tai thỏ.</p>\n'
          '<p>Tắt icon trong cài đặt Thanh menu thì thoáng hơn nhưng mất icon. Muốn icon nào cũng bấm tới được, hãy gom nhóm.</p>\n'
          '\n'
          '<h2 id="mintbar">Gom icon vào nhóm với Mintbar</h2>\n'
          '<p>Mintbar, phần gom icon menu bar của Tidymint, đưa icon các app bạn chọn vào sau một icon nhóm. Bấm icon nhóm là các app mở ra ngay bên dưới; bấm một app để mở menu của nó. Không app '
          'nào bị tắt.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, chọn <b>Công cụ → Mintbar</b>, bấm <b>Bật Mintbar</b>.</li>\n'
          '<li>Trên macOS 27, cho phép Trợ năng và Ghi màn hình cho Tidymint khi được hỏi.</li>\n'
          '<li>Ở mục <b>Nhóm</b>, bấm <b>Thêm nhóm</b>, rồi tick các app muốn gom.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="Trang Mintbar của Tidymint: danh sách app có icon trên menu bar và hai nhóm AI, Kết nối" width="1600" height="1079" '
          'loading="lazy"><figcaption>Trang Mintbar: mỗi app nằm trong nhóm nào, và hai nhóm đang dùng.</figcaption></figure>\n'
          '<p>2 nhóm, mỗi nhóm 4 app là miễn phí; Plus không giới hạn. Hướng dẫn đủ: <a href="{HOME}mintbar-gon-thanh-menu-mac/">gom icon thanh menu Mac bằng Mintbar</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintbar/">Mẹo Mintbar</a>.</p>\n',
  'faq': [('Làm sao bỏ icon trên thanh menu Mac?',
           'Giữ Command rồi kéo icon ra khỏi menu bar. Hoặc mở Cài đặt hệ thống, Thanh menu, tắt mục đó ở Điều khiển thanh menu hay Cho phép trong thanh menu.'),
          ('Đổi chỗ icon trên thanh menu Mac thế nào?', 'Giữ phím Command, kéo icon tới chỗ mới trên menu bar rồi thả ra.'),
          ('Ẩn thanh menu trên Mac thế nào?', 'Mở Cài đặt hệ thống, Thanh menu, chọn Tự động ẩn và hiển thị thanh menu là Luôn luôn. Đưa con trỏ lên mép trên màn hình để hiện lại.'),
          ('Vì sao vài icon trên thanh menu biến mất?',
           'Có thể icon đã bị tắt trong cài đặt Thanh menu, hoặc bị đẩy khuất khi menu của app dài. Trên MacBook có tai thỏ, người dùng còn báo icon bị khuất sau tai thỏ.')],
  'sources': [('Apple: Có gì trên thanh menu trên máy Mac?', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp1446/mac'),
              ('Apple: Thay đổi cài đặt Thanh menu trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlad96d366/mac'),
              ('Apple Community: icon bị tai thỏ che (người dùng báo, tiếng Anh)', 'https://discussions.apple.com/thread/255503848')],
  'related': [],
  'more': [('Mẹo Mintbar, có clip ngắn', '{HOME}meo-mintbar/', 'Mở nhóm, tiện ích, phím tắt, trong clip ngắn.'),            ('Gom icon thanh menu Mac bằng Mintbar', '{HOME}mintbar-gon-thanh-menu-mac/', 'Gom icon theo nhóm, bấm là mở.'),
           ('Cách tắt app tự mở khi khởi động MacBook', '{HOME}tat-app-tu-mo-khi-khoi-dong-mac/', 'Ít app tự mở thì ít icon trên menu bar.'),
           ('Chia đôi màn hình MacBook bằng một phím', '{HOME}mintangle-xep-cua-so-mac/', 'Hai cửa sổ cạnh nhau, chỉ một phím.'),
           ('Cách copy, paste trên MacBook', '{HOME}cach-copy-paste-tren-macbook/', 'Đủ mọi cách chép, cắt, dán, cả với file.')],
  'alt': 'customize-menu-bar-mac'},
 {'lang': 'vi',
  'slug': 'keo-tha-khong-duoc-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 phút đọc',
  'layout': 'A',
  'title': 'Kéo thả file không được trên MacBook: cách sửa | Tidymint',
  'desc': 'Kéo thả file không được trên MacBook? Khởi chạy lại Finder, khởi động lại máy, kiểm kiểu kéo của bàn di chuột, chuyển file bằng phím, hoặc dùng kệ thả file.',
  'crumb': 'Kéo thả không được',
  'h1': 'Kéo thả không được trên Mac: cách sửa',
  'dek': 'Khi file không kéo được, hoặc bật về chỗ cũ lúc thả tay. Khởi chạy lại Finder, khởi động lại máy, kiểm kiểu kéo của bàn di chuột, và chuyển file bằng phím hay kệ khi kéo xa khó.',
  'side': 'Gom file lên kệ, rồi thả từng file đúng chỗ.',
  'tldr': '',
  'toc': [('finder', 'Khởi chạy lại Finder'),
          ('khoi-dong', 'Khởi động lại máy'),
          ('ban-di-chuot', 'Kiểm kiểu kéo của bàn di chuột'),
          ('ban-phim', 'Chuyển file bằng phím'),
          ('ke', 'Dùng kệ cho những lần kéo xa'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Sửa kéo thả trên Mac',
            ['Nhấn Option-Command-Esc, chọn Finder, bấm Khởi chạy lại.',
             'Vẫn lỗi thì chọn menu Apple, Khởi động lại.',
             'Với bàn di chuột, kiểm Trợ năng, Điều khiển con trỏ, Tùy chọn bàn di chuột.',
             'Chuyển file bằng Command-C rồi Option-Command-V.']),
  'body': '\n'
          '<p>Bạn kéo một file vào thư mục mà không có gì xảy ra: file không nhấc lên được, hoặc bật về chỗ cũ ngay lúc thả tay.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, chọn <b>Finder</b>, bấm <b>Khởi chạy lại</b>. Không đỡ thì khởi động lại máy. Dùng bàn di chuột thì '
          'kiểm xem có bật kéo bằng ba ngón ở <b>Trợ năng → Điều khiển con trỏ → Tùy chọn bàn di chuột</b> không. Trong lúc đó, chuyển file bằng <kbd>⌘</kbd> <kbd>C</kbd> rồi <kbd>⌥</kbd> '
          '<kbd>⌘</kbd> <kbd>V</kbd>.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Thử</th><th>Sửa được</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Khởi chạy lại Finder</td><td>Finder bị treo</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Khởi động lại</td><td>Mọi app đều không kéo được</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Tùy chọn bàn di chuột</td><td>Kéo bắt đầu hay dừng sai lúc</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>⌘C rồi ⌥⌘V</td><td>Chuyển file không cần kéo</td><td>Finder</td></tr>\n'
          '<tr><td>Kệ Mintdrop</td><td>Kéo xa giữa các thư mục</td><td>Tidymint</td></tr></table></div>\n'
          '\n'
          '<h2 id="finder">Khởi chạy lại Finder</h2>\n'
          '<p>Finder lo mọi lần kéo file trên màn hình nền và trong cửa sổ của nó. Finder treo thì kéo thả cũng dừng.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, hoặc chọn <b>menu Apple → Bắt buộc thoát</b>.</li>\n'
          '<li>Chọn <b>Finder</b>.</li>\n'
          '<li>Bấm <b>Khởi chạy lại</b>.</li>\n'
          '</ol>\n'
          '<p>Các cửa sổ Finder đóng lại rồi Finder mở lại. File của bạn không bị đụng tới.</p>\n'
          '\n'
          '<h2 id="khoi-dong">Khởi động lại máy</h2>\n'
          '<p>Không chỉ Finder mà app nào cũng không kéo được thì chọn <b>menu Apple → Khởi động lại</b>. Lưu bài trước. Máy không chịu khởi động lại thì theo Apple: giữ nút nguồn tối đa 10 giây tới '
          'khi máy tắt, rồi bấm lại để mở.</p>\n'
          '\n'
          '<h2 id="ban-di-chuot">Kiểm kiểu kéo của bàn di chuột</h2>\n'
          '<p>Với bàn di chuột hỗ trợ Force Touch, macOS có thêm kiểu kéo khác, như kéo bằng ba ngón tay. Nếu bạn hay ai đó đã bật, cách bấm rồi kéo quen thuộc có thể không chạy như bạn nghĩ.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống → Trợ năng → Điều khiển con trỏ</b>.</li>\n'
          '<li>Bấm <b>Tùy chọn bàn di chuột</b>.</li>\n'
          '<li>Xem mục <b>Sử dụng bàn di chuột để kéo</b> và kiểu kéo bên cạnh. Tắt đi, hoặc chọn kiểu bạn muốn, rồi bấm <b>OK</b>.</li>\n'
          '</ol>\n'
          '<p>Bật kéo bằng ba ngón tay thì bạn kéo mục bằng ba ngón, rồi bấm hoặc chạm để thả.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> trong Finder, thả file vào thư mục cùng ổ là chuyển file. Giữ <kbd>⌥</kbd> lúc thả để chép thay vì chuyển.</p></div>\n'
          '\n'
          '<h2 id="ban-phim">Chuyển file bằng phím</h2>\n'
          '<ol>\n'
          '<li>Chọn file trong Finder, nhấn <kbd>⌘</kbd> <kbd>C</kbd>.</li>\n'
          '<li>Mở thư mục cần chuyển tới.</li>\n'
          '<li>Nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> để chuyển file sang.</li>\n'
          '</ol>\n'
          '<p>Chỉ nhấn <kbd>⌘</kbd> <kbd>V</kbd> thì Finder tạo bản sao. Cả hai cách đều dùng được khi kéo không ăn.</p>\n'
          '\n'
          '<h2 id="ke">Dùng kệ cho những lần kéo xa</h2>\n'
          '<p>Kéo hay hỏng nhất ở những lần đi xa: từ Tải về tới một thư mục nằm sâu ba tầng, hoặc sang màn hình nền khác. Mintdrop, kệ thả file của Tidymint, chia chặng đường làm hai.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, chọn <b>Công cụ → Mintdrop</b>, bấm <b>Bật Mintdrop</b>. Không cần cấp quyền gì.</li>\n'
          '<li>Kéo file rồi lắc con trỏ, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>: kệ hiện ra. Thả file lên kệ.</li>\n'
          '<li>Mở nơi cần tới, rồi kéo từng file trên kệ thả vào đúng chỗ.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintdrop.jpg" alt="Trang Mintdrop của Tidymint với chiếc kệ nổi đang giữ bốn file: một ảnh chụp, một ảnh, một PDF và một file chữ" width="1600" '
          'height="891" loading="lazy"><figcaption>Mintdrop trong Tidymint: file nằm chờ trên kệ tới khi bạn thả từng file đúng chỗ.</figcaption></figure>\n'
          '<p>Thả nhầm chỗ? Nút Hoàn tác trên kệ đưa file về chỗ cũ. Hướng dẫn đủ: <a href="{HOME}mintdrop-ke-tha-file-mac/">gom file từ nhiều nơi về một kệ nổi</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>\n',
  'faq': [('Vì sao MacBook không kéo thả được?',
           'Có thể Finder đã treo: khởi chạy lại Finder từ cửa sổ Bắt buộc thoát. Mọi app đều không kéo được thì khởi động lại máy. Dùng bàn di chuột thì kiểm kiểu kéo ở Điều khiển con trỏ, Tùy chọn '
           'bàn di chuột.'),
          ('Khởi chạy lại Finder thế nào?', 'Nhấn Option-Command-Esc, hoặc chọn Bắt buộc thoát trong menu Apple. Chọn Finder, bấm Khởi chạy lại. Các cửa sổ Finder đóng lại rồi Finder mở lại.'),
          ('Bật kéo bằng ba ngón tay thế nào?',
           'Mở Cài đặt hệ thống, Trợ năng, Điều khiển con trỏ, Tùy chọn bàn di chuột. Bật Sử dụng bàn di chuột để kéo, chọn Kéo bằng ba ngón tay, rồi bấm OK. Cần bàn di chuột Force Touch.'),
          ('Chuyển file mà không cần kéo được không?', 'Được. Chọn file, nhấn Command-C, mở thư mục mới rồi nhấn Option-Command-V để chuyển. Chỉ nhấn Command-V thì Finder tạo bản sao.')],
  'sources': [('Apple: Cách bắt buộc thoát ứng dụng trên máy Mac (Khởi chạy lại Finder)', 'https://support.apple.com/vi-vn/102586'),
              ('Apple: Bật tính năng kéo bằng ba ngón tay cho bàn di chuột Mac', 'https://support.apple.com/vi-vn/102341'),
              ('Apple: Sử dụng các cử chỉ Multi-Touch trên Mac', 'https://support.apple.com/vi-vn/102482'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650'),
              ('Apple: Cách sao chép và dán trên máy Mac', 'https://support.apple.com/vi-vn/102553')],
  'related': [],
  'more': [('Gom file từ nhiều nơi về một kệ nổi', '{HOME}mintdrop-ke-tha-file-mac/', 'Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ.'),
           ('Cách copy, paste trên MacBook', '{HOME}cach-copy-paste-tren-macbook/', 'Đủ mọi cách chép, cắt, dán, cả với file.'),
           ('Copy, paste không được trên Mac', '{HOME}copy-paste-khong-duoc-mac/', 'Kiểm gì trước, khi ⌘C hay ⌘V không chạy.'),
           ('Chia đôi màn hình MacBook bằng một phím', '{HOME}mintangle-xep-cua-so-mac/', 'Hai cửa sổ cạnh nhau, kéo qua lại dễ hơn.')],
  'alt': 'drag-and-drop-not-working-mac'},
 {'lang': 'vi',
  'slug': 'tim-file-lon-tren-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Cách tìm file lớn chiếm dung lượng Mac (2026) | Tidymint',
  'desc': 'Tìm file lớn trên MacBook: cài đặt Dung lượng xếp theo kích cỡ, Trình duyệt tệp, và bản đồ ổ đĩa cho thấy thư mục nào chiếm nhiều chỗ nhất. Không tick sẵn.',
  'crumb': 'Tìm file lớn',
  'h1': 'Cách tìm file lớn trên Mac',
  'dek': 'Xem file và thư mục nào chiếm nhiều chỗ nhất trên Mac. Cài đặt Dung lượng xếp theo kích cỡ, Trình duyệt tệp, và bản đồ ổ đĩa, trước khi xoá bất cứ thứ gì.',
  'side': 'Xem thư mục nào chiếm nhiều chỗ nhất, rồi mới quyết.',
  'tldr': '',
  'toc': [('dung-luong', 'Xếp tài liệu theo kích cỡ'),
          ('trinh-duyet', 'Xem từng thư mục'),
          ('truoc-khi-xoa', 'Trước khi xoá'),
          ('tidymint', 'Tìm file lớn bằng Tidymint'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Tìm file lớn trên Mac',
            ['Chọn menu Apple, Cài đặt hệ thống, Cài đặt chung, Dung lượng.',
             'Bấm nút Thông tin cạnh Tài liệu.',
             'Bấm nút xem tệp lớn, hoặc xếp theo Kích cỡ.',
             'Chọn file không cần rồi bấm Xoá, hoặc Hiển thị trong Finder.']),
  'body': '\n'
          '<p>Mac báo ổ gần đầy, mà bạn không biết file nào gây ra. Vài video lớn hay bản xuất cũ thường chiếm chỗ hơn cả nghìn file nhỏ.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> mở <b>Cài đặt hệ thống → Cài đặt chung → Dung lượng</b>, bấm nút <b>Thông tin</b> cạnh <b>Tài liệu</b>, rồi xem tệp lớn hoặc xếp theo <b>Kích '
          'cỡ</b>. <b>Trình duyệt tệp</b> trong cùng cửa sổ cho biết mỗi thư mục chiếm bao nhiêu. Muốn xem cả ổ như một tấm bản đồ, dùng Bản đồ ổ đĩa và File lớn trong Tidymint.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Cho thấy</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Dung lượng → Tài liệu</td><td>File của bạn, lớn nhất trước</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Trình duyệt tệp</td><td>Dung lượng từng thư mục</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>File lớn trong Tidymint</td><td>File trên 100 MB, không tick sẵn</td><td>Miễn phí</td></tr>\n'
          '<tr><td>Bản đồ ổ đĩa trong Tidymint</td><td>Mỗi thư mục một bong bóng, to nhỏ theo dung lượng</td><td>Miễn phí</td></tr></table></div>\n'
          '\n'
          '<h2 id="dung-luong">Xếp tài liệu theo kích cỡ</h2>\n'
          '<p>macOS đã liệt kê sẵn file theo kích cỡ, chỉ cần bốn cú bấm.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, bấm <b>Cài đặt chung</b>, rồi <b>Dung lượng</b>.</li>\n'
          '<li>Cạnh <b>Tài liệu</b>, bấm nút <b>Thông tin</b>.</li>\n'
          '<li>Bấm nút xem tệp lớn, hoặc bấm <b>Kích cỡ</b> ở trên cùng để xếp.</li>\n'
          '<li>Chọn file không cần, bấm <b>Xoá</b>. Muốn xem trước, bấm <b>Hiển thị trong Finder</b>.</li>\n'
          '</ol>\n'
          '<p>Tài liệu gồm các file trong thư mục chính của bạn không thuộc nhóm nào khác, kể cả video và ảnh nằm ngoài thư viện Ảnh.</p>\n'
          '<h3>Các nhóm khác</h3>\n'
          '<p>Cùng trang Dung lượng có nút Thông tin cho Ứng dụng, Tệp iOS, Mail, Tin nhắn và nhiều nhóm khác. Tin nhắn hay giữ video nặng từ các cuộc trò chuyện cũ.</p>\n'
          '\n'
          '<h2 id="trinh-duyet">Xem từng thư mục</h2>\n'
          '<p>Trong cửa sổ Tài liệu, bấm <b>Trình duyệt tệp</b>. Màn này hiện các thư mục trong hệ thống tệp và dung lượng mỗi thư mục dùng. Mở thư mục nặng nhất, rồi thư mục nặng nhất bên trong '
          'nó.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> xếp theo <b>Truy cập sau cùng</b> thay vì Kích cỡ. File lớn mà cả năm chưa mở thường là file dễ bỏ nhất.</p></div>\n'
          '\n'
          '<h2 id="truoc-khi-xoa">Trước khi xoá</h2>\n'
          '<ul>\n'
          '<li><b>Mở ra xem trước.</b> File tên "ban-xuat-cuoi" vẫn có thể là bản duy nhất.</li>\n'
          '<li><b>Để yên thư mục của app.</b> File lớn trong thư mục riêng của app thường là một phần để app chạy. Dọn những file đó trong chính app, hoặc bằng công cụ biết rõ chúng.</li>\n'
          '<li><b>Dữ liệu hệ thống xem riêng.</b> macOS tự quản phần này, trang Dung lượng không cho xoá file trong đó. Bài <a href="{HOME}du-lieu-he-thong-mac/">dữ liệu hệ thống trên Mac</a> nói '
          'những gì bạn làm được.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tidymint">Tìm file lớn bằng Tidymint</h2>\n'
          '<p>Tidymint có hai trang cho việc này, đều dọn dẹp miễn phí, đều chuyển file vào Thùng rác để bạn lấy lại được.</p>\n'
          '<ol>\n'
          '<li><b>File lớn:</b> bấm <b>Quét</b>. Trang liệt kê file trên 100 MB, xếp theo dung lượng hoặc theo lâu không mở. Không tick sẵn: bạn tự chọn.</li>\n'
          '<li><b>Bản đồ ổ đĩa:</b> mỗi thư mục là một bong bóng, càng to càng nặng. Bấm vào thư mục để mở, tick thứ không cần, chuyển vào Thùng rác.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../lens.jpg" alt="Bản đồ ổ đĩa của Tidymint: mỗi thư mục là một bong bóng, to nhỏ theo dung lượng" width="1600" height="1079" '
          'loading="lazy"><figcaption>Bản đồ ổ đĩa trong Tidymint: bong bóng càng to, thư mục càng nặng.</figcaption></figure>\n'
          '<p>Bản đồ ổ đĩa đánh dấu thư mục được bảo vệ và không xoá chúng. Muốn dọn cả máy theo thứ tự, xem <a href="{HOME}giai-phong-dung-luong-macbook/">10 cách giải phóng dung lượng '
          'MacBook</a>.</p>\n',
  'faq': [('Làm sao tìm file lớn trên Mac?',
           'Mở Cài đặt hệ thống, Cài đặt chung, Dung lượng. Bấm nút Thông tin cạnh Tài liệu, rồi xem tệp lớn hoặc xếp theo Kích cỡ. Trình duyệt tệp cho biết thư mục nào dùng nhiều chỗ nhất.'),
          ('Xem thứ gì chiếm dung lượng Mac ở đâu?',
           'Trang Dung lượng có thanh màu theo nhóm: Ứng dụng, Tài liệu, Ảnh, Dữ liệu hệ thống và các nhóm khác. Mở một nhóm bằng nút Thông tin để xem và xoá file trong đó.'),
          ('Xoá file lớn trên Mac có an toàn không?',
           'File của chính bạn, như video và bản xuất cũ, thì được, sau khi đã chắc không cần. File trong thư mục app và thư mục hệ thống thì để app hoặc macOS lo.'),
          ('Tidymint coi file bao nhiêu là file lớn?', 'Trang File lớn liệt kê file trên 100 MB. Không tick sẵn, và mọi thứ bạn bỏ đều vào Thùng rác trước.')],
  'sources': [('Apple: Thay đổi cài đặt Dung lượng trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Tìm và xóa tệp trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/syspf5a64aa6/mac'),
              ('Apple: Giải phóng dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/102624')],
  'related': [],
  'more': [('10 cách giải phóng dung lượng MacBook', '{HOME}giai-phong-dung-luong-macbook/', 'Bộ nhớ đệm, file tải về, file lớn, file trùng, app cũ.'),
           ('Dữ liệu hệ thống trên Mac là gì', '{HOME}du-lieu-he-thong-mac/', 'Bên trong có gì, và 7 cách dọn an toàn.'),
           ('Cách xoá file trùng trên Mac', '{HOME}xoa-file-trung-mac/', 'Tìm bản trùng mà không làm hỏng dự án.'),
           ('Vì sao Mac tự đầy ổ', '{HOME}mac-tu-day-o/', 'Sáu thứ âm thầm chiếm chỗ.')],
  'alt': 'find-large-files-mac'}])

# Wave 1, where is the clipboard (EN, VI), 18/12/2026
GUIDES.extend([{'lang': 'en',
  'slug': 'where-is-the-clipboard-on-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 min read',
  'layout': 'A',
  'title': 'Where Is the Clipboard on Mac? How to See It | Tidymint',
  'desc': 'Where is the clipboard on a Mac? See your last copy in Finder, recent copies in Spotlight on macOS 26, copy screenshots to it, and keep a longer history.',
  'crumb': 'Where is the clipboard',
  'h1': 'Where Is the Clipboard on Mac?',
  'dek': "The clipboard isn't an app you can open, but you can see what's on it. Your last copy in Finder, recent copies in Spotlight, screenshots straight to the clipboard, and a history that "
         'lasts.',
  'side': 'See everything you copied, not only the last item.',
  'tldr': '',
  'toc': [('finder', 'See your last copy in Finder'),
          ('spotlight', 'See recent copies in Spotlight'),
          ('screenshot', 'Copy a screenshot to the clipboard'),
          ('devices', 'The clipboard on your other devices'),
          ('mintclip', 'Keep a longer history with Mintclip'),
          ('faq', 'FAQ')],
  'howto': ('See the clipboard on Mac', ['Click Finder in the Dock.', 'Choose Edit, Show Clipboard in the menu bar.', 'A window shows what you copied last.']),
  'body': '\n'
          "<p>You copied something an hour ago and want to check it's still there before you paste it into an email. On a Mac there is no clipboard icon to click.</p>\n"
          '<p class="answer"><b>The short answer:</b> the clipboard holds only your last copy. To see it, click Finder and choose <b>Edit → Show Clipboard</b>. On macOS 26 and later, press '
          '<kbd>⌘</kbd> <kbd>Space</kbd>, then <kbd>⌘</kbd> <kbd>4</kbd> to see recent copies in Spotlight. For a history that lasts days, use a clipboard manager such as Mintclip.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>Shows</th><th>Note</th></tr>\n'
          '<tr><td>Finder → Edit → Show Clipboard</td><td>Your last copy</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Spotlight, ⌘Space then ⌘4</td><td>Recent copies</td><td>macOS 26 and later</td></tr>\n'
          '<tr><td>Mintclip in Tidymint</td><td>Your last 100 copies, images too</td><td>macOS 14 and later</td></tr></table></div>\n'
          '\n'
          '<h2 id="finder">See your last copy in Finder</h2>\n'
          "<p>Finder has a small window that shows what's on the clipboard right now.</p>\n"
          '<ol>\n'
          '<li>Click <b>Finder</b> in the Dock, so its menus show in the menu bar.</li>\n'
          '<li>Choose <b>Edit → Show Clipboard</b>.</li>\n'
          '</ol>\n'
          '<p>The window shows the text or picture you copied last. We checked this menu item on macOS 27.3. It shows one item only: copy something new and the old one is gone.</p>\n'
          '\n'
          '<h2 id="spotlight">See recent copies in Spotlight</h2>\n'
          '<p>Since macOS 26 Tahoe, Spotlight keeps a list of things you copied.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>Space</kbd> to open Spotlight.</li>\n'
          '<li>Click the Clipboard button next to the search field, or press <kbd>⌘</kbd> <kbd>4</kbd>. The first time, you may need to click <b>Enable</b>.</li>\n'
          '<li>Select an item and press <kbd>⌘</kbd> <kbd>C</kbd>, then paste as usual.</li>\n'
          '</ol>\n'
          '<p>To empty the list, click the <b>More</b> button next to the search field and choose <b>Clear History</b>. Apple notes that sensitive information may appear on the clipboard.</p>\n'
          '\n'
          '<h2 id="screenshot">Copy a screenshot to the clipboard</h2>\n'
          '<p>A screenshot can go straight to the clipboard instead of your desktop, ready to paste into a chat or a document.</p>\n'
          '<ul>\n'
          '<li><b>Whole screen:</b> press <kbd>⌃</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>3</kbd>.</li>\n'
          '<li><b>Part of the screen:</b> press <kbd>⌃</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>4</kbd>, then drag to select.</li>\n'
          '</ul>\n'
          '<p>The extra Control key is the only difference from a normal screenshot. Then paste with <kbd>⌘</kbd> <kbd>V</kbd>.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> already took a normal screenshot? Control-click the thumbnail that appears in the corner of the screen and choose <b>Save to Clipboard</b>.</p></div>\n'
          '\n'
          '<h2 id="devices">The clipboard on your other devices</h2>\n'
          '<p>With Universal Clipboard, what you copy on your Mac can be pasted on a nearby iPhone or iPad signed in with the same Apple Account, with Bluetooth, Wi-Fi and Handoff on. It stays there '
          'briefly. The steps are in <a href="{HOME}how-to-copy-and-paste-on-mac/">how to copy and paste on Mac</a>.</p>\n'
          '\n'
          '<h2 id="mintclip">Keep a longer history with Mintclip</h2>\n'
          "<p>Mintclip, the clipboard history in Tidymint, keeps your last 100 copies on your Mac: text, links, images and files. It runs on macOS 14 and later, so you don't need Tahoe.</p>\n"
          '<ol>\n'
          '<li>In Tidymint, choose <b>Tools → Mintclip</b> and click <b>Turn on Mintclip</b>.</li>\n'
          '<li>Press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd>, or click the paperclip icon in the menu bar.</li>\n'
          '<li>Type a word you remember, even one inside an image, then click the item to paste it.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint\'s Mintclip page, holding text, links, an image and a colour code" width="1600" '
          'height="1050" loading="lazy"><figcaption>Mintclip in Tidymint: your recent copies, newest at the top, with a preview below.</figcaption></figure>\n'
          '<p>Everything stays on your Mac. The full walk-through: <a href="{HOME}mintclip-clipboard-history-mac/">clipboard history on Mac</a>. Each trick in a short clip: <a href="{HOME}mintclip-tips/">Mintclip tips</a>.</p>\n',
  'faq': [('Where is the clipboard on a Mac?', "It isn't an app or a folder. The Mac keeps your last copy in memory. To see it, click Finder and choose Edit, Show Clipboard."),
          ('How do I see clipboard history on Mac?',
           'On macOS 26 and later, press Command-Space, then Command-4, to see recent copies in Spotlight. On older versions, or for a longer history, use a clipboard manager such as Mintclip.'),
          ('How do I clear the clipboard on Mac?',
           "Copy something new and the old item is replaced. In Spotlight's clipboard view, click More and choose Clear History. Mintclip can delete one item, the last hour or everything."),
          ('How do I copy a screenshot to the clipboard on Mac?',
           'Add the Control key: Control-Shift-Command-3 for the whole screen, Control-Shift-Command-4 for part of it. The picture goes to the clipboard instead of the desktop.')],
  'sources': [('Apple: Search your Clipboard history on Mac', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26'),
              ('Apple: Take a screenshot on Mac', 'https://support.apple.com/102646'),
              ('Apple: Use Universal Clipboard to copy and paste between your Apple devices', 'https://support.apple.com/102430'),
              ('Apple: How to copy and paste on Mac', 'https://support.apple.com/102553')],
  'related': [],
  'more': [('Clipboard history on Mac', '{HOME}mintclip-clipboard-history-mac/', 'Find and paste back things you copied days ago.'),
           ('How to copy and paste on Mac', '{HOME}how-to-copy-and-paste-on-mac/', 'Every way to copy, cut and paste, including files.'),
           ('Copy and paste not working on Mac?', '{HOME}copy-paste-not-working-mac/', 'What to check, in order, when ⌘C or ⌘V does nothing.'),
           ('How to paste without formatting on Mac', '{HOME}paste-without-formatting-mac/', 'Make pasted text match the document, in any app.')],
  'alt': 'clipboard-o-dau-tren-mac'},
 {'lang': 'vi',
  'slug': 'clipboard-o-dau-tren-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '4 phút đọc',
  'layout': 'A',
  'title': 'Clipboard trên Mac ở đâu? Cách xem lại (2026) | Tidymint',
  'desc': 'Clipboard trên Mac ở đâu? Xem lần copy cuối trong Finder, các lần copy gần đây trong Spotlight macOS 26, chép ảnh chụp màn hình vào clipboard, giữ lâu hơn.',
  'crumb': 'Clipboard ở đâu',
  'h1': 'Clipboard trên Mac ở đâu?',
  'dek': 'Clipboard (bảng nhớ tạm) không phải app để mở, nhưng bạn vẫn xem được thứ đang nằm trong đó. Lần copy cuối trong Finder, các lần gần đây trong Spotlight, chụp màn hình thẳng vào clipboard, '
         'và lịch sử giữ lâu.',
  'side': 'Xem mọi thứ bạn đã copy, không chỉ lần cuối.',
  'tldr': '',
  'toc': [('finder', 'Xem lần copy cuối trong Finder'),
          ('spotlight', 'Xem các lần copy gần đây trong Spotlight'),
          ('chup-man-hinh', 'Chép ảnh chụp màn hình vào clipboard'),
          ('thiet-bi', 'Clipboard trên thiết bị khác'),
          ('mintclip', 'Giữ lịch sử lâu hơn với Mintclip'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Xem clipboard trên Mac', ['Bấm Finder trên Dock.', 'Chọn Sửa, Hiển thị Bảng nhớ tạm trên menu bar.', 'Một cửa sổ hiện thứ bạn copy lần cuối.']),
  'body': '\n'
          '<p>Bạn copy một thứ từ một tiếng trước và muốn xem nó còn không trước khi dán vào email. Trên Mac không có icon clipboard nào để bấm.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> clipboard chỉ giữ lần copy cuối. Muốn xem, bấm Finder rồi chọn <b>Sửa → Hiển thị Bảng nhớ tạm</b>. Từ macOS 26, nhấn <kbd>⌘</kbd> <kbd>Space</kbd> '
          'rồi <kbd>⌘</kbd> <kbd>4</kbd> để xem các lần copy gần đây trong Spotlight. Muốn lịch sử giữ nhiều ngày, dùng app lịch sử clipboard như Mintclip.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Cho thấy</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Finder → Sửa → Hiển thị Bảng nhớ tạm</td><td>Lần copy cuối</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Spotlight, ⌘Space rồi ⌘4</td><td>Các lần copy gần đây</td><td>Từ macOS 26</td></tr>\n'
          '<tr><td>Mintclip trong Tidymint</td><td>100 lần copy gần nhất, cả ảnh</td><td>Từ macOS 14</td></tr></table></div>\n'
          '\n'
          '<h2 id="finder">Xem lần copy cuối trong Finder</h2>\n'
          '<p>Finder có một cửa sổ nhỏ hiện thứ đang nằm trong clipboard.</p>\n'
          '<ol>\n'
          '<li>Bấm <b>Finder</b> trên Dock để menu của Finder hiện trên menu bar (thanh menu).</li>\n'
          '<li>Chọn <b>Sửa → Hiển thị Bảng nhớ tạm</b>.</li>\n'
          '</ol>\n'
          '<p>Cửa sổ hiện chữ hoặc ảnh bạn copy lần cuối. Chúng tôi đã kiểm mục này trên macOS 27.3. Cửa sổ chỉ hiện một mục: copy thứ mới là thứ cũ mất.</p>\n'
          '\n'
          '<h2 id="spotlight">Xem các lần copy gần đây trong Spotlight</h2>\n'
          '<p>Từ macOS 26 Tahoe, Spotlight giữ danh sách những thứ bạn đã copy.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>Space</kbd> để mở Spotlight.</li>\n'
          '<li>Bấm nút Clipboard cạnh ô tìm, hoặc nhấn <kbd>⌘</kbd> <kbd>4</kbd>. Lần đầu có thể phải bấm <b>Enable</b>.</li>\n'
          '<li>Chọn một mục, nhấn <kbd>⌘</kbd> <kbd>C</kbd>, rồi dán như thường.</li>\n'
          '</ol>\n'
          '<p>Muốn xoá danh sách, bấm nút <b>Thêm</b> (More) cạnh ô tìm, chọn <b>Xoá lịch sử</b> (Clear History). Apple lưu ý thông tin nhạy cảm có thể nằm trong clipboard.</p>\n'
          '\n'
          '<h2 id="chup-man-hinh">Chép ảnh chụp màn hình vào clipboard</h2>\n'
          '<p>Ảnh chụp màn hình có thể vào thẳng clipboard thay vì nằm trên màn hình nền, để dán ngay vào khung chat hay tài liệu.</p>\n'
          '<ul>\n'
          '<li><b>Cả màn hình:</b> nhấn <kbd>⌃</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>3</kbd>.</li>\n'
          '<li><b>Một phần màn hình:</b> nhấn <kbd>⌃</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>4</kbd>, rồi kéo để chọn vùng.</li>\n'
          '</ul>\n'
          '<p>Khác với chụp thường chỉ là thêm phím Control. Sau đó dán bằng <kbd>⌘</kbd> <kbd>V</kbd>.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> lỡ chụp kiểu thường rồi? Giữ Control khi bấm vào ảnh thu nhỏ hiện ở góc màn hình, chọn <b>Lưu vào Bảng nhớ tạm</b> (Save to Clipboard).</p></div>\n'
          '\n'
          '<h2 id="thiet-bi">Clipboard trên thiết bị khác</h2>\n'
          '<p>Với Bảng nhớ tạm chung, thứ bạn copy trên Mac dán được trên iPhone, iPad ở gần, cùng Tài khoản Apple, bật Bluetooth, Wi-Fi và Handoff. Nội dung chỉ nằm đó một lúc. Các bước có trong '
          'bài <a href="{HOME}cach-copy-paste-tren-macbook/">cách copy, paste trên MacBook</a>.</p>\n'
          '\n'
          '<h2 id="mintclip">Giữ lịch sử lâu hơn với Mintclip</h2>\n'
          '<p>Mintclip, phần lịch sử clipboard của Tidymint, giữ 100 lần copy gần nhất ngay trên máy: chữ, link, ảnh và file. Mintclip chạy từ macOS 14, không cần lên Tahoe.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, chọn <b>Công cụ → Mintclip</b>, bấm <b>Bật Mintclip</b>.</li>\n'
          '<li>Nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd>, hoặc bấm icon kẹp giấy trên menu bar.</li>\n'
          '<li>Gõ một chữ bạn nhớ, kể cả chữ nằm trong ảnh, rồi bấm vào mục để dán.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" '
          'loading="lazy"><figcaption>Mintclip trong Tidymint: các lần copy gần đây, mới nhất ở trên, xem trước ở dưới.</figcaption></figure>\n'
          '<p>Mọi thứ nằm trên máy bạn. Hướng dẫn đủ: <a href="{HOME}mintclip-lich-su-clipboard-mac/">lịch sử clipboard trên Mac</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>\n',
  'faq': [('Clipboard trên Mac nằm ở đâu?', 'Clipboard không phải app hay thư mục. Mac giữ lần copy cuối trong bộ nhớ. Muốn xem, bấm Finder rồi chọn Sửa, Hiển thị Bảng nhớ tạm.'),
          ('Xem lịch sử clipboard trên Mac thế nào?',
           'Từ macOS 26, nhấn Command-Space rồi Command-4 để xem các lần copy gần đây trong Spotlight. Bản macOS cũ hơn, hoặc muốn giữ lâu hơn, dùng app lịch sử clipboard như Mintclip.'),
          ('Xoá clipboard trên Mac thế nào?', 'Copy thứ mới là thứ cũ bị thay. Ở màn clipboard của Spotlight, bấm Thêm rồi chọn Xoá lịch sử. Mintclip xoá được một mục, một giờ vừa qua hoặc tất cả.'),
          ('Chép ảnh chụp màn hình vào clipboard trên Mac thế nào?',
           'Thêm phím Control: Control-Shift-Command-3 để chụp cả màn hình, Control-Shift-Command-4 để chụp một phần. Ảnh vào clipboard thay vì nằm trên màn hình nền.')],
  'sources': [('Apple: Tìm kiếm lịch sử Bảng nhớ tạm trên Mac (tiếng Anh)', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26'),
              ('Apple: Chụp ảnh màn hình trên máy Mac', 'https://support.apple.com/vi-vn/102646'),
              ('Apple: Sử dụng Bảng nhớ tạm chung để sao chép và dán giữa các thiết bị Apple', 'https://support.apple.com/vi-vn/102430'),
              ('Apple: Cách sao chép và dán trên máy Mac', 'https://support.apple.com/vi-vn/102553')],
  'related': [],
  'more': [('Lịch sử clipboard trên Mac', '{HOME}mintclip-lich-su-clipboard-mac/', 'Tìm và dán lại thứ đã copy từ mấy hôm trước.'),
           ('Cách copy, paste trên MacBook', '{HOME}cach-copy-paste-tren-macbook/', 'Đủ mọi cách chép, cắt, dán, cả với file.'),
           ('Copy, paste không được trên Mac', '{HOME}copy-paste-khong-duoc-mac/', 'Kiểm gì trước, khi ⌘C hay ⌘V không chạy.'),
           ('Cách dán không định dạng trên Mac', '{HOME}dan-khong-dinh-dang-mac/', 'Chữ dán vào theo kiểu của tài liệu, ở mọi app.')],
  'alt': 'where-is-the-clipboard-on-mac'}])

# Wave 2: comparisons, layout B (Paste's comparison post) in the layout A shell, 18/12/2026
GUIDES.extend([{'lang': 'en',
  'slug': 'clipboard-managers-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 min read',
  'layout': 'A',
  'title': 'Clipboard Managers for Mac Compared (2026) | Tidymint',
  'desc': "Clipboard managers for Mac compared: Spotlight's history, Maccy, CopyClip 2, Paste, Raycast and Mintclip. What each keeps, what it costs, what it runs on.",
  'crumb': 'Clipboard managers compared',
  'h1': 'Clipboard Managers for Mac, Compared',
  'dek': 'A Mac remembers only the last thing you copied. These apps keep the rest. What each one keeps, what it costs, what it runs on, and how to choose.',
  'side': 'Keep your last 100 copies, images included, on your Mac.',
  'tldr': '',
  'toc': [('matters', 'What matters in a clipboard manager'), ('apps', 'The apps worth considering'), ('glance', 'At a glance'), ('start', 'Getting started with Mintclip'), ('faq', 'FAQ')],
  'body': '\n'
          '<p>Copy a link, then copy a line of text, and the link is gone. A clipboard manager fixes that: it keeps a history of what you copy, so you can find it and paste it again.</p>\n'
          '<p>The apps below all do that core job. They differ in what they keep (text only, or images and files too), how long they keep it, whether it follows you to your iPhone, and what they '
          'cost.</p>\n'
          '<p>A clipboard sees passwords and private notes, so trust matters as much as features. Mintclip, part of Tidymint, is ours; we say so where it appears. Prices and versions are as listed '
          "on each app's site or the App Store on December 18, 2026. Check them before you buy.</p>\n"
          '\n'
          '<h2 id="matters">What matters in a clipboard manager</h2>\n'
          '<ul>\n'
          '<li><b>Privacy:</b> where your history is stored, and whether password managers are skipped.</li>\n'
          '<li><b>What it keeps:</b> text only, or also images, links and files.</li>\n'
          '<li><b>How long:</b> a few hours, a set number of items, or until you delete.</li>\n'
          '<li><b>Finding things:</b> search, filters, and text inside images.</li>\n'
          "<li><b>Pasting:</b> one click into the app you're using, and plain text when you need it.</li>\n"
          '<li><b>Other devices:</b> whether the history reaches your iPhone or iPad.</li>\n'
          '<li><b>Price:</b> free, pay once, or a subscription.</li>\n'
          '<li><b>Upkeep:</b> when the app was last updated.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="apps">The apps worth considering</h2>\n'
          '<h3>Spotlight clipboard history (built in)</h3>\n'
          "<p>Start with what's already on your Mac. Since macOS 26 Tahoe, Spotlight keeps recent copies: press ⌘Space, then ⌘4. You select an item, press ⌘C, then paste. Apple says it covers text "
          'and files you copied.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> light use on macOS 26 or later.</li>\n'
          '<li><b>Trade-offs:</b> pasting takes an extra step, and clearing removes the whole history. Not on macOS 15 or earlier.</li>\n'
          '<li><b>Price:</b> free, built in.</li>\n'
          '<li><b>Runs on:</b> macOS 26 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://maccy.app" rel="nofollow">Maccy</a></h3>\n'
          '<p>Maccy is a free, open-source clipboard manager (MIT licence) that does one job: keeping your copy history at hand. You open it with ⇧⌘C, type, and press Return. Its App Store listing '
          'says password managers are not logged and data never leaves your Mac. Version 2.8.0 came out on October 26, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a fast, keyboard-first history on one Mac, for free.</li>\n'
          '<li><b>Trade-offs:</b> deliberately minimal, with no sync to other devices.</li>\n'
          '<li><b>Price:</b> free on GitHub or Homebrew; $9.99 on the Mac App Store, same features, to support the developer.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://fiplab.com/apps/copyclip-for-mac" rel="nofollow">CopyClip 2</a></h3>\n'
          '<p>CopyClip 2 from FIPLAB is a menu bar history for text. Its App Store listing describes up to 9,999 text clippings, pasting as plain text, pinning, excluding apps and skipping password '
          'fields. It was last updated on November 18, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a cheap, simple text history on one Mac.</li>\n'
          "<li><b>Trade-offs:</b> text only: images and files aren't kept. No iPhone app.</li>\n"
          '<li><b>Price:</b> $7.99, one-time, on the Mac App Store.</li>\n'
          '<li><b>Runs on:</b> macOS 12 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://pasteapp.io" rel="nofollow">Paste</a></h3>\n'
          '<p>Paste keeps text, links, images and files, and syncs them through your private iCloud to your iPhone and iPad. It adds pinboards, editing and a keyboard for iPhone. The current App '
          'Store version needs macOS 26.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> people who copy on a Mac and paste on an iPhone or iPad.</li>\n'
          '<li><b>Trade-offs:</b> a subscription unless you pay for the lifetime plan; the App Store version needs macOS 26.</li>\n'
          '<li><b>Price:</b> free to try for 7 days, then $3.99 a month, $29.99 a year, or $89.99 once.</li>\n'
          '<li><b>Runs on:</b> macOS 26 and later (App Store), iPhone, iPad.</li>\n'
          '</ul>\n'
          '<h3><a href="https://www.raycast.com" rel="nofollow">Raycast</a></h3>\n'
          '<p>Raycast is an app launcher with a clipboard history built in. The free personal plan keeps three months of history; Raycast Pro keeps it without a limit and adds AI features.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> people who already use Raycast as their launcher.</li>\n'
          '<li><b>Trade-offs:</b> you take on a whole launcher to get the history; unlimited history is a Pro feature.</li>\n'
          '<li><b>Price:</b> free; Pro is a subscription.</li>\n'
          '<li><b>Runs on:</b> Mac.</li>\n'
          '</ul>\n'
          '<h3>Mintclip (in Tidymint)</h3>\n'
          '<p>Mintclip is the clipboard history in Tidymint, the Mac app we make. It keeps your last 100 copies on your Mac: text, links, images and files. Press ⌃⌥V, type a word, even one inside an '
          "image, and click to paste straight into the app you're using. It skips content password managers mark as secret, and apps you add to its list.</p>\n"
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="The Mintclip list floating over Tidymint\'s Mintclip page, holding text, links, an image and a colour code" width="1600" '
          'height="1050" loading="lazy"><figcaption>Mintclip: your recent copies, newest at the top, with a preview below.</figcaption></figure>\n'
          '<ul>\n'
          "<li><b>Good for:</b> a private history with images on macOS 14 or later, alongside Tidymint's other tools.</li>\n"
          '<li><b>Trade-offs:</b> Mac only. Plain-text paste, 500 items, pinboards and iCloud sync between Macs need Plus.</li>\n'
          '<li><b>Price:</b> free for 100 items. Tidymint Plus is a one-time purchase: $3.99 per tool or $10.99 for all five.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="glance">At a glance</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Keeps</th><th>Price</th><th>Runs on</th><th>iPhone, iPad</th></tr>\n'
          '<tr><td>Spotlight</td><td>Text, files</td><td>Free</td><td>macOS 26+</td><td>No</td></tr>\n'
          '<tr><td>Maccy</td><td>Copy history</td><td>Free (App Store $9.99)</td><td>macOS 14+</td><td>No</td></tr>\n'
          '<tr><td>CopyClip 2</td><td>Text, up to 9,999</td><td>$7.99 once</td><td>macOS 12+</td><td>No</td></tr>\n'
          '<tr><td>Paste</td><td>Text, links, images, files</td><td>From $29.99 a year, or $89.99 once</td><td>macOS 26+</td><td>Yes</td></tr>\n'
          '<tr><td>Raycast</td><td>3 months free</td><td>Free, Pro paid</td><td>Mac</td><td>No</td></tr>\n'
          '<tr><td>Mintclip</td><td>100 items, images too</td><td>Free; Plus paid once</td><td>macOS 14+</td><td>No</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Pro tip:</b> whichever app you pick, add your banking app and password manager to its ignore list on day one.</p></div>\n'
          '\n'
          '<h2 id="start">Getting started with Mintclip</h2>\n'
          '<ol>\n'
          '<li>Download Tidymint and open it.</li>\n'
          '<li>Choose <b>Tools → Mintclip</b> and click <b>Turn on Mintclip</b>. Allow pasting from other apps when macOS asks.</li>\n'
          '<li>Copy as usual, then press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd> to see your history.</li>\n'
          '</ol>\n'
          '<p>The full walk-through: <a href="{HOME}mintclip-clipboard-history-mac/">clipboard history on Mac</a>. Each trick in a short clip: <a href="{HOME}mintclip-tips/">Mintclip tips</a>.</p>\n',
  'faq': [('What is a clipboard manager?', 'An app that keeps a history of what you copy, so you can find an older copy and paste it again. A Mac on its own keeps only the last one.'),
          ('Does macOS have a clipboard history?', 'Yes, since macOS 26 Tahoe: press Command-Space, then Command-4, to see recent copies in Spotlight. Older versions keep only the last copy.'),
          ('Which clipboard managers are free?', "Spotlight's history (macOS 26+), Maccy from GitHub, Raycast's free plan with three months of history, and Mintclip for 100 items."),
          ('Is a clipboard manager safe?',
           'It sees everything you copy, so check where it stores the history and whether it skips password managers. Maccy, Mintclip and CopyClip 2 say they skip passwords; add sensitive apps to '
           'the ignore list too.')],
  'sources': [('Maccy (GitHub)', 'https://github.com/p0deje/Maccy'),
              ('Maccy on the Mac App Store', 'https://apps.apple.com/app/id1527619437'),
              ('CopyClip 2 on the Mac App Store', 'https://apps.apple.com/app/id1020812363'),
              ('Paste pricing', 'https://pasteapp.io/pricing'),
              ('Paste on the Mac App Store', 'https://apps.apple.com/app/id967805235'),
              ('Raycast pricing', 'https://www.raycast.com/pricing'),
              ('Apple: Search your Clipboard history on Mac', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26')],
  'related': [],
  'more': [('Clipboard history on Mac', '{HOME}mintclip-clipboard-history-mac/', 'Find and paste back things you copied days ago.'),
           ('Where is the clipboard on Mac?', '{HOME}where-is-the-clipboard-on-mac/', 'See your last copy, and recent ones.'),
           ('How to paste without formatting on Mac', '{HOME}paste-without-formatting-mac/', 'Make pasted text match the document, in any app.'),
           ('Menu bar apps compared', '{HOME}menu-bar-apps-mac/', 'Bartender, Ice, Hidden Bar and Mintbar.')],
  'alt': 'app-lich-su-clipboard-mac'},
 {'lang': 'en',
  'slug': 'menu-bar-apps-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 min read',
  'layout': 'A',
  'title': 'Bartender, Ice or Hidden Bar? Menu Bar Apps | Tidymint',
  'desc': 'Menu bar apps for Mac compared: macOS settings, Bartender, Ice, Hidden Bar and Mintbar. How each hides icons, what it costs, and which macOS it supports.',
  'crumb': 'Menu bar apps compared',
  'h1': 'Bartender, Ice or Hidden Bar? Menu Bar Apps Compared',
  'dek': 'Every app wants an icon at the top of your screen. These tools hide, group or tidy them. How each one works, what it costs, which macOS it supports, and how to choose.',
  'side': 'Gather menu bar icons into groups, one click away.',
  'tldr': '',
  'toc': [('matters', 'What matters in a menu bar app'), ('apps', 'The apps worth considering'), ('glance', 'At a glance'), ('start', 'Getting started with Mintbar'), ('faq', 'FAQ')],
  'body': '\n'
          '<p>Wi-Fi, battery, a VPN, cloud sync, a chat app: the right side of the menu bar fills up, and on a MacBook with a notch some icons end up out of reach.</p>\n'
          '<p>The tools below take two approaches. Most hide icons you rarely need behind an arrow or a second bar. Mintbar groups icons instead, so each one stays a click away. They also differ in '
          'price and in which macOS they support, which matters more since macOS 27 changed how the menu bar works.</p>\n'
          '<p>A menu bar tool needs permissions such as Accessibility, so trust matters. Mintbar, part of Tidymint, is ours; we say so where it appears. Prices and versions are as listed on each '
          "app's site, GitHub or the App Store on December 18, 2026.</p>\n"
          '\n'
          '<h2 id="matters">What matters in a menu bar app</h2>\n'
          '<ul>\n'
          '<li><b>How it tidies:</b> hides icons behind an arrow, moves them to a second bar, or groups them.</li>\n'
          '<li><b>Reaching hidden icons:</b> a click, a hover, a shortcut or a search.</li>\n'
          '<li><b>Your macOS:</b> support for the version you run, macOS 27 included.</li>\n'
          '<li><b>Permissions:</b> what it asks for, and why.</li>\n'
          '<li><b>Price:</b> free, pay once, or a subscription.</li>\n'
          '<li><b>Upkeep:</b> when it was last updated.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="apps">The apps worth considering</h2>\n'
          '<h3>macOS Menu Bar settings (built in)</h3>\n'
          '<p>In System Settings → Menu Bar you choose which system items and app icons appear, and hold ⌘ to drag icons into order or off the bar. You can also hide the whole menu bar until you '
          'point at it.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a few icons you can switch off for good.</li>\n'
          '<li><b>Trade-offs:</b> an icon you turn off is gone until you turn it back on; nothing is grouped.</li>\n'
          '<li><b>Price:</b> free, built in.</li>\n'
          '<li><b>Runs on:</b> every Mac.</li>\n'
          '</ul>\n'
          '<h3><a href="https://www.macbartender.com" rel="nofollow">Bartender</a></h3>\n'
          '<p>Bartender is the long-standing paid menu bar manager. Its site sells Bartender 7 as a one-time purchase, Bartender Pro as a yearly plan with a 14-day free trial, and a lifetime option, '
          'for macOS 26 Tahoe and macOS 27.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> people who want the most settings and automation.</li>\n'
          '<li><b>Trade-offs:</b> paid; prices load on the site and change with offers.</li>\n'
          '<li><b>Price:</b> one-time, yearly or lifetime; see the Bartender site.</li>\n'
          '<li><b>Runs on:</b> macOS 26 and 27.</li>\n'
          '</ul>\n'
          '<h3><a href="https://github.com/jordanbaird/Ice" rel="nofollow">Ice</a></h3>\n'
          '<p>Ice is a free, open-source menu bar manager (GPL-3.0) that hides icons and can show them on hover. Its last stable release, 0.11.12, came out on October 29, 2024; test builds followed '
          'in 2025.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a free, open-source tool on macOS 14 or later.</li>\n'
          '<li><b>Trade-offs:</b> no stable release since October 2024, so check it works on your macOS.</li>\n'
          '<li><b>Price:</b> free.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://github.com/dwarvesf/hidden" rel="nofollow">Hidden Bar</a></h3>\n'
          '<p>Hidden Bar is a free, open-source app (MIT) that hides icons behind an arrow: click it to show or hide them. Its README notes that the App Store build cannot hide icons on macOS 27; '
          'there, use the GitHub or Homebrew build. Version 1.14.0 came out on December 17, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a simple, free arrow to tuck icons away.</li>\n'
          "<li><b>Trade-offs:</b> on macOS 27, the App Store version doesn't hide icons.</li>\n"
          '<li><b>Price:</b> free.</li>\n'
          '<li><b>Runs on:</b> macOS 13 Ventura and later.</li>\n'
          '</ul>\n'
          '<h3>Mintbar (in Tidymint)</h3>\n'
          '<p>Mintbar is the menu bar tool in Tidymint, the Mac app we make. On macOS 27 it puts the icons of the apps you choose behind one group icon: click the group and its apps open right '
          'below, click one to open its menu. No app is quit. On macOS 14 to 26 it uses an arrow and a divider instead.</p>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="The Mintbar page in Tidymint: the apps with a menu bar icon and two groups, AI and Connection" width="1600" height="1079" '
          'loading="lazy"><figcaption>The Mintbar page: which group each app is in, and the two groups in use.</figcaption></figure>\n'
          '<ul>\n'
          '<li><b>Good for:</b> keeping every icon reachable in groups, on macOS 27.</li>\n'
          '<li><b>Trade-offs:</b> on macOS 27 it needs Accessibility and Screen Recording. Free is 2 groups of 4 apps; more needs Plus.</li>\n'
          '<li><b>Price:</b> free for 2 groups. Tidymint Plus is a one-time purchase: $3.99 per tool or $10.99 for all five.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later; groups on macOS 27.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="glance">At a glance</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>How it tidies</th><th>Price</th><th>Runs on</th><th>Last update</th></tr>\n'
          '<tr><td>Menu Bar settings</td><td>Turn icons off</td><td>Free</td><td>Every Mac</td><td>With macOS</td></tr>\n'
          '<tr><td>Bartender</td><td>Hide, second bar</td><td>Paid</td><td>macOS 26, 27</td><td>Bartender 7</td></tr>\n'
          '<tr><td>Ice</td><td>Hide, show on hover</td><td>Free</td><td>macOS 14+</td><td>Oct 2024 (stable)</td></tr>\n'
          '<tr><td>Hidden Bar</td><td>Arrow</td><td>Free</td><td>macOS 13+</td><td>Dec 2026</td></tr>\n'
          '<tr><td>Mintbar</td><td>Groups (macOS 27)</td><td>Free; Plus paid once</td><td>macOS 14+</td><td>Dec 2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Pro tip:</b> run only one menu bar manager at a time. Two tools moving the same icons fight each other.</p></div>\n'
          '\n'
          '<h2 id="start">Getting started with Mintbar</h2>\n'
          '<ol>\n'
          '<li>Download Tidymint, move it to Applications and open it.</li>\n'
          '<li>Choose <b>Tools → Mintbar</b> and click <b>Turn on</b>. On macOS 27, allow Accessibility and Screen &amp; System Audio Recording.</li>\n'
          '<li>Under <b>Groups</b>, click <b>New group</b> and tick the apps to gather.</li>\n'
          '</ol>\n'
          '<p>The full walk-through: <a href="{HOME}mintbar-tidy-menu-bar-mac/">tidy a crowded menu bar with Mintbar</a>. Each trick in a short clip: <a href="{HOME}mintbar-tips/">Mintbar tips</a>.</p>\n',
  'faq': [('Is there a free alternative to Bartender?',
           "Ice and Hidden Bar are free and open source, and Mintbar is free for two groups. On macOS 27, use the GitHub build of Hidden Bar: its App Store build can't hide icons there."),
          ('Can I hide menu bar icons without an app?',
           'You can turn icons off in System Settings, Menu Bar, or hold Command and drag them off the bar. They are gone, not hidden, until you turn them back on.'),
          ('Why do menu bar icons disappear behind the notch?',
           'The notch takes the middle of the bar, and when app menus are long the icons at the left of the icon area run out of room. Users report icons hidden behind it.'),
          ('Can I run two menu bar managers at once?', "It's not a good idea: both try to move the same icons. Pick one, and quit the other before you switch.")],
  'sources': [('Bartender: purchase options', 'https://www.macbartender.com/purchase/'),
              ('Ice (GitHub)', 'https://github.com/jordanbaird/Ice'),
              ('Hidden Bar (GitHub)', 'https://github.com/dwarvesf/hidden'),
              ('Hidden Bar on the Mac App Store', 'https://apps.apple.com/app/id1452453066'),
              ('Apple: Change Menu Bar settings on Mac', 'https://support.apple.com/guide/mac-help/mchlad96d366/mac')],
  'related': [],
  'more': [('How to customize the menu bar on Mac', '{HOME}customize-menu-bar-mac/', 'The settings macOS already has.'),
           ('Mintbar tips, with short clips', '{HOME}mintbar-tips/', 'Open a group, widgets, shortcuts, in short clips.'),            ('Tidy a crowded menu bar with Mintbar', '{HOME}mintbar-tidy-menu-bar-mac/', 'Gather icons into groups, each one click away.'),
           ('Window managers for Mac compared', '{HOME}window-manager-mac/', 'Rectangle, Magnet, BetterSnapTool and Mintangle.'),
           ('Clipboard managers compared', '{HOME}clipboard-managers-mac/', 'Maccy, CopyClip, Paste, Raycast and Mintclip.')],
  'alt': 'app-gon-thanh-menu-mac'},
 {'lang': 'en',
  'slug': 'window-manager-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 min read',
  'layout': 'A',
  'title': 'Rectangle vs Magnet: Window Managers for Mac | Tidymint',
  'desc': 'Window managers for Mac compared: macOS tiling, Rectangle, Magnet, BetterSnapTool and Mintangle. Shortcuts, snap areas, price and the macOS each needs.',
  'crumb': 'Window managers compared',
  'h1': 'Rectangle vs Magnet: Window Managers for Mac, Compared',
  'dek': 'Snap windows to halves and corners with a key or a drag. What macOS already does, what Rectangle, Magnet, BetterSnapTool and Mintangle add, what they cost, and how to choose.',
  'side': 'Snap windows to halves and corners with one key.',
  'tldr': '',
  'toc': [('matters', 'What matters in a window manager'), ('apps', 'The apps worth considering'), ('glance', 'At a glance'), ('start', 'Getting started with Mintangle'), ('faq', 'FAQ')],
  'body': '\n'
          '<p>You want a document on the left and a browser on the right, and you end up dragging window edges by hand, again, every morning.</p>\n'
          '<p>Since macOS 15, a Mac can tile windows on its own. The apps below add more positions (corners, thirds), more ways to trigger them (shortcuts, snap areas), and settings to make them '
          'yours. They differ in price, in how many layouts they offer, and in the macOS they need.</p>\n'
          '<p>A window manager needs the Accessibility permission to move windows, so trust matters. Mintangle, part of Tidymint, is ours; we say so where it appears. Prices and versions are as '
          "listed on each app's site, GitHub or the App Store on December 18, 2026.</p>\n"
          '\n'
          '<h2 id="matters">What matters in a window manager</h2>\n'
          '<ul>\n'
          '<li><b>Positions:</b> halves only, or corners, thirds and centre too.</li>\n'
          '<li><b>Triggers:</b> keyboard shortcuts, dragging to an edge, or a menu.</li>\n'
          '<li><b>Shortcuts you remember:</b> a clear default set you can change.</li>\n'
          '<li><b>Several displays:</b> moving a window to the next screen.</li>\n'
          '<li><b>Price:</b> free, pay once, or paid upgrades.</li>\n'
          "<li><b>Your macOS:</b> the version it needs, and how it lives with macOS's own tiling.</li>\n"
          '</ul>\n'
          '\n'
          '<h2 id="apps">The apps worth considering</h2>\n'
          '<h3>macOS tiling (built in)</h3>\n'
          '<p>On macOS 15 and later, drag a window to the left or right edge, use the Window menu, or press Fn-Control with an arrow key. Split View also puts two apps side by side in full '
          'screen.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> halves on macOS 15 or later, with nothing to install.</li>\n'
          '<li><b>Trade-offs:</b> no keys for the four corners; not on macOS 14.</li>\n'
          '<li><b>Price:</b> free, built in.</li>\n'
          '<li><b>Runs on:</b> macOS 15 and later (tiling).</li>\n'
          '</ul>\n'
          '<h3><a href="https://rectangleapp.com" rel="nofollow">Rectangle</a></h3>\n'
          '<p>Rectangle is free and open source. It moves and resizes windows with keyboard shortcuts or snap areas when you drag. A paid Rectangle Pro adds more, with a 10-day free trial. Version '
          '2.0.6 came out on December 16, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a free, full set of shortcuts and snap areas.</li>\n'
          '<li><b>Trade-offs:</b> the extra features are in the separate paid Pro app.</li>\n'
          '<li><b>Price:</b> free; Rectangle Pro is paid.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://magnet.crowdcafe.com" rel="nofollow">Magnet</a></h3>\n'
          '<p>Magnet arranges windows with trigger areas, keyboard shortcuts or the green button, and lets you add custom commands. Its App Store listing says perpetual licence, no subscription, no '
          'in-app purchases. The last update was April 12, 2025.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a one-time purchase from the App Store.</li>\n'
          '<li><b>Trade-offs:</b> paid, and updated less often lately.</li>\n'
          '<li><b>Price:</b> $4.99, one-time, on the Mac App Store.</li>\n'
          '<li><b>Runs on:</b> macOS 13 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://folivora.ai" rel="nofollow">BetterSnapTool</a></h3>\n'
          '<p>BetterSnapTool snaps windows when you drag them to a corner or edge, and lets you draw your own snap areas and give them shortcuts. Version 1.10.2 came out on October 18, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> custom snap areas for little money.</li>\n'
          '<li><b>Trade-offs:</b> built around dragging; fewer ready-made shortcuts.</li>\n'
          '<li><b>Price:</b> $1.99, one-time, on the Mac App Store.</li>\n'
          '<li><b>Runs on:</b> macOS 12 and later.</li>\n'
          '</ul>\n'
          '<h3>Mintangle (in Tidymint)</h3>\n'
          '<p>Mintangle is the window tool in Tidymint, the Mac app we make. One key puts the front window in a half, a corner, the centre or full size: <kbd>⌃</kbd> <kbd>⌥</kbd> with an arrow for '
          "halves, <kbd>⌃</kbd> <kbd>⌥</kbd> U, I, J, K for corners. You can also drag a window to an edge. It's off until you turn it on.</p>\n"
          '<figure class="fig-app wide"><img src="../mintangle.jpg" alt="The Mintangle page in Tidymint with its keyboard shortcuts" width="1600" height="1079" loading="lazy"><figcaption>The '
          'Mintangle page: every shortcut, with a small picture of where the window goes.</figcaption></figure>\n'
          '<ul>\n'
          "<li><b>Good for:</b> halves and corners with one key, on macOS 14 or later, next to Tidymint's other tools.</li>\n"
          '<li><b>Trade-offs:</b> thirds, moving to the next screen or desktop, and pressing a key again to change width need Plus.</li>\n'
          '<li><b>Price:</b> free for the basic positions. Tidymint Plus is a one-time purchase: $3.99 per tool or $10.99 for all five.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="glance">At a glance</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Triggers</th><th>Price</th><th>Runs on</th><th>Last update</th></tr>\n'
          '<tr><td>macOS tiling</td><td>Drag, Window menu, Fn-Control</td><td>Free</td><td>macOS 15+</td><td>With macOS</td></tr>\n'
          '<tr><td>Rectangle</td><td>Shortcuts, snap areas</td><td>Free (Pro paid)</td><td>macOS 14+</td><td>Dec 2026</td></tr>\n'
          '<tr><td>Magnet</td><td>Trigger areas, shortcuts, green button</td><td>$4.99 once</td><td>macOS 13+</td><td>Apr 2025</td></tr>\n'
          '<tr><td>BetterSnapTool</td><td>Drag, custom areas, shortcuts</td><td>$1.99 once</td><td>macOS 12+</td><td>Oct 2026</td></tr>\n'
          '<tr><td>Mintangle</td><td>Shortcuts, drag to an edge</td><td>Free; Plus paid once</td><td>macOS 14+</td><td>Dec 2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Pro tip:</b> on macOS 15 and later, turn off macOS\'s own drag-to-tile if your window manager also snaps on drag, so the two don\'t both react.</p></div>\n'
          '\n'
          '<h2 id="start">Getting started with Mintangle</h2>\n'
          '<ol>\n'
          '<li>Download Tidymint and open it.</li>\n'
          '<li>Choose <b>Tools → Mintangle</b> and click <b>Turn on and grant permission</b>. Switch Tidymint on under Accessibility.</li>\n'
          '<li>Press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>←</kbd> to put the front window on the left half.</li>\n'
          '</ol>\n'
          '<p>The full walk-through: <a href="{HOME}mintangle-window-tiling-mac/">how to split screen on Mac with one key</a>. Each shortcut in a short clip: <a href="{HOME}mintangle-tips/">Mintangle tips</a>.</p>\n',
  'faq': [('Is there a free window manager for Mac?',
           'Yes. macOS 15 and later tile windows on their own, Rectangle is free and open source, and Mintangle is free for halves, corners, centre and full size.'),
          ('What is the difference between Rectangle and Magnet?',
           'Rectangle is free and open source, with a separate paid Pro app. Magnet is a $4.99 one-time purchase on the App Store. Both use shortcuts and dragging to snap windows.'),
          ('Does macOS have window snapping?',
           'Since macOS 15, yes: drag a window to the left or right edge, use the Window menu, or press Fn-Control with an arrow key. There are no keys for corners.'),
          ('Why does a window manager need Accessibility permission?',
           "macOS only lets an app move and resize other apps' windows when you allow it under Privacy & Security, Accessibility. Grant it only to apps you trust.")],
  'sources': [('Rectangle', 'https://rectangleapp.com'),
              ('Rectangle (GitHub)', 'https://github.com/rxhanson/Rectangle'),
              ('Magnet on the Mac App Store', 'https://apps.apple.com/app/id441258766'),
              ('BetterSnapTool on the Mac App Store', 'https://apps.apple.com/app/id417375580'),
              ('Apple: Tile windows on Mac', 'https://support.apple.com/guide/mac-help/mchlef287e5d/mac'),
              ('Apple: Allow accessibility apps to access your Mac', 'https://support.apple.com/guide/mac-help/mh43185/mac')],
  'related': [],
  'more': [('How to split screen on Mac', '{HOME}mintangle-window-tiling-mac/', 'Two windows side by side, with one key.'),            ('Mintangle tips, with short clips', '{HOME}mintangle-tips/', 'Halves, corners, thirds, in short clips.'),
           ('Menu bar apps compared', '{HOME}menu-bar-apps-mac/', 'Bartender, Ice, Hidden Bar and Mintbar.'),
           ('Drop shelf apps compared', '{HOME}drop-shelf-apps-mac/', 'Dropover, Yoink and Mintdrop.'),
           ('Clipboard managers compared', '{HOME}clipboard-managers-mac/', 'Maccy, CopyClip, Paste, Raycast and Mintclip.')],
  'alt': 'app-xep-cua-so-mac'},
 {'lang': 'en',
  'slug': 'drop-shelf-apps-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '6 min read',
  'layout': 'A',
  'title': 'Dropover vs Yoink: Drop Shelf Apps for Mac (2026) | Tidymint',
  'desc': 'Drop shelf apps for Mac compared: Dropover, Yoink and Mintdrop. How each opens its shelf, what it does with files, what it costs and the macOS it needs.',
  'crumb': 'Drop shelf apps compared',
  'h1': 'Dropover vs Yoink: Drop Shelf Apps for Mac, Compared',
  'dek': 'A drop shelf holds files while you get to where they belong. How Dropover, Yoink and Mintdrop open their shelf, what else they do, what they cost, and how to choose.',
  'side': 'Gather files on a shelf, then drop each where it belongs.',
  'tldr': '',
  'toc': [('matters', 'What matters in a drop shelf'), ('apps', 'The apps worth considering'), ('glance', 'At a glance'), ('start', 'Getting started with Mintdrop'), ('faq', 'FAQ')],
  'body': '\n'
          '<p>Photos in Downloads, a PDF on the Desktop, a logo buried in a project folder, and an email that needs all three. Dragging them one by one means juggling windows.</p>\n'
          '<p>macOS has no shelf of its own. The apps below give you a small floating window: drop files on it from anywhere, then drag them out where they belong. They differ in how you open the '
          'shelf, what else they do with files, and how they charge.</p>\n'
          "<p>A shelf sees the files you drop, so it helps to know where they go. Mintdrop, part of Tidymint, is ours; we say so where it appears. Prices and versions are as listed on each app's "
          'site or the App Store on December 18, 2026.</p>\n'
          '\n'
          '<h2 id="matters">What matters in a drop shelf</h2>\n'
          '<ul>\n'
          '<li><b>Opening the shelf:</b> a shake while dragging, a shortcut, the menu bar or the notch.</li>\n'
          '<li><b>Several shelves:</b> one shelf, or many you can pin and name.</li>\n'
          '<li><b>Actions on files:</b> share, upload, resize, convert, zip.</li>\n'
          '<li><b>Undo:</b> putting a file back after a wrong drop.</li>\n'
          '<li><b>Price:</b> free, a free version with limits, or pay once.</li>\n'
          '<li><b>Your macOS:</b> the version it needs.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="apps">The apps worth considering</h2>\n'
          '<h3><a href="https://dropoverapp.com" rel="nofollow">Dropover</a></h3>\n'
          "<p>Dropover opens a shelf when you shake while dragging, from the menu bar, the notch, a shortcut or your clipboard. Shelves can be pinned, docked and named. It's free to download: every "
          'feature works for 14 days, then it stays free with a 3-second wait before you can use a shelf, which the Pro upgrade removes. Version 5.4.1 came out on December 6, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> many shelves and lots of ways to open them.</li>\n'
          '<li><b>Trade-offs:</b> after 14 days, the free version waits 3 seconds per shelf.</li>\n'
          '<li><b>Price:</b> free; Pro is a one-time $7.99 (US).</li>\n'
          '<li><b>Runs on:</b> macOS 13 and later.</li>\n'
          '</ul>\n'
          '<h3><a href="https://eternalstorms.at/yoink/mac/" rel="nofollow">Yoink</a></h3>\n'
          '<p>Yoink is a shelf at the edge of your screen that turns several items into stacks. With its separate iPhone and iPad app, it moves files between your devices. Version 3.7.7 came out on '
          'December 9, 2026.</p>\n'
          '<ul>\n'
          '<li><b>Good for:</b> a long-standing shelf, and files between Mac and iPhone.</li>\n'
          '<li><b>Trade-offs:</b> paid after the trial; the iPhone app is separate.</li>\n'
          "<li><b>Price:</b> $8.99, one-time, on the Mac App Store or the developer's site, with a free trial.</li>\n"
          '<li><b>Runs on:</b> macOS 12 and later.</li>\n'
          '</ul>\n'
          '<h3>Mintdrop (in Tidymint)</h3>\n'
          '<p>Mintdrop is the drop shelf in Tidymint, the Mac app we make. Shake while dragging files, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>, and the shelf appears. Drop files on it, then '
          'drag each one to its folder or app. Undo puts a moved file back. It needs no macOS permission.</p>\n'
          '<figure class="fig-app wide"><img src="../mintdrop.jpg" alt="The Mintdrop page in Tidymint with the floating shelf holding four files: a photo, an image, a PDF and a text file" '
          'width="1600" height="891" loading="lazy"><figcaption>Mintdrop: files wait on the shelf until you drop each one where it goes.</figcaption></figure>\n'
          '<ul>\n'
          "<li><b>Good for:</b> a light shelf with Undo, next to Tidymint's other tools.</li>\n"
          '<li><b>Trade-offs:</b> one shelf. Free holds 5 files; dragging all at once, Move to, and image actions (resize, convert, text, zip) need Plus.</li>\n'
          '<li><b>Price:</b> free for 5 files. Tidymint Plus is a one-time purchase: $3.99 per tool or $10.99 for all five.</li>\n'
          '<li><b>Runs on:</b> macOS 14 and later.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="glance">At a glance</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Opens with</th><th>Price</th><th>Runs on</th><th>Last update</th></tr>\n'
          '<tr><td>Dropover</td><td>Shake, menu bar, notch, shortcut</td><td>Free with a wait, Pro $7.99 once</td><td>macOS 13+</td><td>Dec 2026</td></tr>\n'
          '<tr><td>Yoink</td><td>Screen edge</td><td>$8.99 once</td><td>macOS 12+</td><td>Dec 2026</td></tr>\n'
          '<tr><td>Mintdrop</td><td>Shake, ⌃⌥S</td><td>Free for 5 files; Plus paid once</td><td>macOS 14+</td><td>Dec 2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Pro tip:</b> in Finder, a file dropped on a folder of the same disk moves; hold <kbd>⌥</kbd> as you drop to copy it instead. Shelves follow the same '
          'rule.</p></div>\n'
          '\n'
          '<h2 id="start">Getting started with Mintdrop</h2>\n'
          '<ol>\n'
          '<li>Download Tidymint and open it.</li>\n'
          '<li>Choose <b>Tools → Mintdrop</b> and click <b>Turn on</b>.</li>\n'
          '<li>Drag a file and shake the pointer: the shelf appears under it.</li>\n'
          '</ol>\n'
          '<p>The full walk-through: <a href="{HOME}mintdrop-drop-shelf-mac/">gather files on one floating shelf</a>. Each trick in a short clip: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>\n',
  'faq': [('What is a drop shelf on Mac?',
           'A small floating window that holds files while you get to where they belong. You drop files on it from several places, then drag each one out to a folder or an app.'),
          ('Is Dropover free?',
           "It's free to download. Every feature works for 14 days; after that it stays free with a 3-second wait before you can use a shelf. Dropover Pro, a one-time $7.99 in the US, removes the "
           'wait.'),
          ('Does macOS have a drop shelf?', 'No. You can park files on the Desktop or in a Finder window, but there is no floating shelf built in.'),
          ('Does a shelf move or copy my files?', 'Where you drop decides, as in Finder: a folder on the same disk moves the file, another disk copies it, and an app such as Mail takes a copy.')],
  'sources': [('Dropover: FAQ (pricing)', 'https://dropoverapp.com/faq'),
              ('Dropover on the Mac App Store', 'https://apps.apple.com/app/id1355679052'),
              ('Yoink for Mac', 'https://eternalstorms.at/yoink/mac/'),
              ('Yoink on the Mac App Store', 'https://apps.apple.com/app/id457622435')],
  'related': [],
  'more': [('Gather files on one floating shelf', '{HOME}mintdrop-drop-shelf-mac/', 'Drag files from several folders, then drop each where it goes.'),
           ('Drag and drop not working on Mac?', '{HOME}drag-and-drop-not-working-mac/', "What to check when files won't drag."),
           ('Window managers for Mac compared', '{HOME}window-manager-mac/', 'Rectangle, Magnet, BetterSnapTool and Mintangle.'),
           ('Clipboard managers compared', '{HOME}clipboard-managers-mac/', 'Maccy, CopyClip, Paste, Raycast and Mintclip.')],
  'alt': 'app-ke-tha-file-mac'},
 {'lang': 'vi',
  'slug': 'app-lich-su-clipboard-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 phút đọc',
  'layout': 'A',
  'title': 'So sánh app lịch sử clipboard cho Mac (2026) | Tidymint',
  'desc': 'So sánh app lịch sử clipboard cho Mac: lịch sử trong Spotlight, Maccy, CopyClip 2, Paste, Raycast và Mintclip. Mỗi app giữ gì, giá bao nhiêu, chạy trên đâu.',
  'crumb': 'So sánh app clipboard',
  'h1': 'So sánh app lịch sử clipboard cho Mac',
  'dek': 'Mac chỉ nhớ thứ bạn copy lần cuối. Các app dưới đây giữ phần còn lại. Mỗi app giữ gì, giá bao nhiêu, chạy trên bản macOS nào, và chọn thế nào.',
  'side': 'Giữ 100 lần copy gần nhất, cả ảnh, ngay trên máy bạn.',
  'tldr': '',
  'toc': [('tieu-chi', 'Nên xem gì ở app clipboard'), ('cac-app', 'Các app đáng cân nhắc'), ('tom-tat', 'Bảng tóm tắt'), ('bat-dau', 'Bắt đầu với Mintclip'), ('faq', 'Câu hỏi thường gặp')],
  'body': '\n'
          '<p>Copy một link, rồi copy một dòng chữ, là link mất. App lịch sử clipboard sửa chuyện đó: app giữ lại những gì bạn copy để bạn tìm và dán lại.</p>\n'
          '<p>Các app dưới đây cùng làm việc chính đó. Chúng khác nhau ở thứ được giữ (chỉ chữ, hay cả ảnh và file), giữ bao lâu, có sang được iPhone không, và giá.</p>\n'
          '<p>Clipboard thấy cả mật khẩu và ghi chú riêng, nên độ tin cậy quan trọng như tính năng. Mintclip, một phần của Tidymint, là app của chúng tôi; chúng tôi ghi rõ ở chỗ nhắc tới. Giá và '
          'phiên bản lấy theo trang của từng app hoặc App Store ngày 18/12/2026. Hãy kiểm lại trước khi mua.</p>\n'
          '\n'
          '<h2 id="tieu-chi">Nên xem gì ở app clipboard</h2>\n'
          '<ul>\n'
          '<li><b>Riêng tư:</b> lịch sử lưu ở đâu, có bỏ qua trình quản lý mật khẩu không.</li>\n'
          '<li><b>Giữ gì:</b> chỉ chữ, hay cả ảnh, link, file.</li>\n'
          '<li><b>Giữ bao lâu:</b> vài giờ, một số mục nhất định, hay tới khi bạn xoá.</li>\n'
          '<li><b>Tìm lại:</b> ô tìm, bộ lọc, chữ trong ảnh.</li>\n'
          '<li><b>Dán:</b> một cú bấm vào app đang dùng, và dán chữ thường khi cần.</li>\n'
          '<li><b>Thiết bị khác:</b> lịch sử có sang iPhone, iPad không.</li>\n'
          '<li><b>Giá:</b> miễn phí, mua một lần hay thuê bao.</li>\n'
          '<li><b>Bảo trì:</b> lần cập nhật gần nhất.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="cac-app">Các app đáng cân nhắc</h2>\n'
          '<h3>Lịch sử clipboard trong Spotlight (có sẵn)</h3>\n'
          '<p>Bắt đầu từ thứ có sẵn trên máy. Từ macOS 26 Tahoe, Spotlight giữ các lần copy gần đây: nhấn ⌘Space, rồi ⌘4. Bạn chọn một mục, nhấn ⌘C rồi mới dán. Apple ghi tính năng này giữ chữ và '
          'file bạn đã copy.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> dùng nhẹ trên macOS 26 trở lên.</li>\n'
          '<li><b>Đổi lại:</b> dán cần thêm một bước, xoá là xoá cả lịch sử. Không có trên macOS 15 trở về trước.</li>\n'
          '<li><b>Giá:</b> miễn phí, có sẵn.</li>\n'
          '<li><b>Chạy trên:</b> macOS 26 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://maccy.app" rel="nofollow">Maccy</a></h3>\n'
          '<p>Maccy là app clipboard miễn phí, mã nguồn mở (giấy phép MIT), làm đúng một việc: giữ lịch sử copy trong tầm tay. Mở bằng ⇧⌘C, gõ, nhấn Return. Trang App Store của Maccy ghi app không '
          'ghi lại trình quản lý mật khẩu và dữ liệu không rời máy. Bản 2.8.0 ra ngày 26/10/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> lịch sử nhanh, dùng bàn phím là chính, trên một máy, miễn phí.</li>\n'
          '<li><b>Đổi lại:</b> cố ý tối giản, không đồng bộ sang thiết bị khác.</li>\n'
          '<li><b>Giá:</b> miễn phí trên GitHub hoặc Homebrew; 9,99 USD trên Mac App Store, cùng tính năng, để ủng hộ người làm.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://fiplab.com/apps/copyclip-for-mac" rel="nofollow">CopyClip 2</a></h3>\n'
          '<p>CopyClip 2 của FIPLAB là lịch sử chữ nằm trên menu bar. Trang App Store ghi giữ tối đa 9.999 đoạn chữ, dán chữ thường, ghim, loại trừ app, bỏ qua ô mật khẩu. Lần cập nhật gần nhất ngày '
          '18/11/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> lịch sử chữ đơn giản, rẻ, trên một máy.</li>\n'
          '<li><b>Đổi lại:</b> chỉ giữ chữ, không giữ ảnh và file. Không có app iPhone.</li>\n'
          '<li><b>Giá:</b> 7,99 USD, mua một lần trên Mac App Store.</li>\n'
          '<li><b>Chạy trên:</b> macOS 12 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://pasteapp.io" rel="nofollow">Paste</a></h3>\n'
          '<p>Paste giữ chữ, link, ảnh và file, đồng bộ qua iCloud riêng của bạn sang iPhone và iPad. Có thêm bảng ghim, sửa nội dung, bàn phím cho iPhone. Bản App Store hiện tại cần macOS 26.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> người copy trên Mac rồi dán trên iPhone, iPad.</li>\n'
          '<li><b>Đổi lại:</b> là thuê bao, trừ khi mua gói trọn đời; bản App Store cần macOS 26.</li>\n'
          '<li><b>Giá:</b> dùng thử 7 ngày, sau đó 3,99 USD/tháng, 29,99 USD/năm, hoặc 89,99 USD một lần.</li>\n'
          '<li><b>Chạy trên:</b> macOS 26 trở lên (App Store), iPhone, iPad.</li>\n'
          '</ul>\n'
          '<h3><a href="https://www.raycast.com" rel="nofollow">Raycast</a></h3>\n'
          '<p>Raycast là app mở nhanh (launcher) có sẵn lịch sử clipboard. Gói cá nhân miễn phí giữ lịch sử 3 tháng; Raycast Pro giữ không giới hạn và thêm tính năng AI.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> người đang dùng Raycast làm launcher.</li>\n'
          '<li><b>Đổi lại:</b> phải dùng cả một launcher để có lịch sử; lịch sử không giới hạn là tính năng Pro.</li>\n'
          '<li><b>Giá:</b> miễn phí; Pro là thuê bao.</li>\n'
          '<li><b>Chạy trên:</b> Mac.</li>\n'
          '</ul>\n'
          '<h3>Mintclip (trong Tidymint)</h3>\n'
          '<p>Mintclip là phần lịch sử clipboard của Tidymint, app Mac do chúng tôi làm. Mintclip giữ 100 lần copy gần nhất ngay trên máy: chữ, link, ảnh và file. Nhấn ⌃⌥V, gõ một chữ, kể cả chữ '
          'trong ảnh, rồi bấm để dán thẳng vào app đang dùng. Mintclip bỏ qua nội dung trình quản lý mật khẩu đánh dấu bí mật, và các app bạn thêm vào danh sách.</p>\n'
          '<figure class="fig-app wide"><img src="../mintclip.jpg" alt="Danh sách Mintclip nổi trên trang Mintclip của Tidymint, đang giữ chữ, link, một ảnh và một mã màu" width="1600" height="1050" '
          'loading="lazy"><figcaption>Mintclip: các lần copy gần đây, mới nhất ở trên, xem trước ở dưới.</figcaption></figure>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> lịch sử riêng tư có cả ảnh, trên macOS 14 trở lên, đi cùng các công cụ khác của Tidymint.</li>\n'
          '<li><b>Đổi lại:</b> chỉ có trên Mac. Dán chữ thường, 500 mục, bảng ghim và đồng bộ iCloud cần Plus.</li>\n'
          '<li><b>Giá:</b> miễn phí 100 mục. Tidymint Plus mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tom-tat">Bảng tóm tắt</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Giữ</th><th>Giá</th><th>Chạy trên</th><th>iPhone, iPad</th></tr>\n'
          '<tr><td>Spotlight</td><td>Chữ, file</td><td>Miễn phí</td><td>macOS 26+</td><td>Không</td></tr>\n'
          '<tr><td>Maccy</td><td>Lịch sử copy</td><td>Miễn phí (App Store 9,99 USD)</td><td>macOS 14+</td><td>Không</td></tr>\n'
          '<tr><td>CopyClip 2</td><td>Chữ, tối đa 9.999</td><td>7,99 USD một lần</td><td>macOS 12+</td><td>Không</td></tr>\n'
          '<tr><td>Paste</td><td>Chữ, link, ảnh, file</td><td>Từ 29,99 USD/năm, hoặc 89,99 USD một lần</td><td>macOS 26+</td><td>Có</td></tr>\n'
          '<tr><td>Raycast</td><td>3 tháng miễn phí</td><td>Miễn phí, Pro trả phí</td><td>Mac</td><td>Không</td></tr>\n'
          '<tr><td>Mintclip</td><td>100 mục, cả ảnh</td><td>Miễn phí; Plus mua một lần</td><td>macOS 14+</td><td>Không</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Mẹo:</b> chọn app nào cũng vậy, ngày đầu hãy thêm app ngân hàng và trình quản lý mật khẩu vào danh sách bỏ qua.</p></div>\n'
          '\n'
          '<h2 id="bat-dau">Bắt đầu với Mintclip</h2>\n'
          '<ol>\n'
          '<li>Tải Tidymint và mở app.</li>\n'
          '<li>Chọn <b>Công cụ → Mintclip</b>, bấm <b>Bật Mintclip</b>. Khi macOS hỏi, cho phép dán từ app khác.</li>\n'
          '<li>Copy như thường, rồi nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>V</kbd> để xem lịch sử.</li>\n'
          '</ol>\n'
          '<p>Hướng dẫn đủ: <a href="{HOME}mintclip-lich-su-clipboard-mac/">lịch sử clipboard trên Mac</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintclip/">Mẹo Mintclip</a>.</p>\n',
  'faq': [('App lịch sử clipboard là gì?', 'Là app giữ lại những gì bạn copy, để bạn tìm một lần copy cũ và dán lại. Riêng Mac chỉ nhớ lần copy cuối.'),
          ('macOS có lịch sử clipboard không?', 'Có, từ macOS 26 Tahoe: nhấn Command-Space rồi Command-4 để xem các lần copy gần đây trong Spotlight. Bản cũ hơn chỉ giữ lần copy cuối.'),
          ('App clipboard nào miễn phí?', 'Lịch sử trong Spotlight (macOS 26 trở lên), Maccy bản GitHub, gói miễn phí của Raycast với lịch sử 3 tháng, và Mintclip với 100 mục.'),
          ('Dùng app clipboard có an toàn không?',
           'App thấy mọi thứ bạn copy, nên xem lịch sử lưu ở đâu và có bỏ qua trình quản lý mật khẩu không. Maccy, Mintclip, CopyClip 2 đều ghi có bỏ qua mật khẩu; thêm app nhạy cảm vào danh sách bỏ '
           'qua.')],
  'sources': [('Maccy (GitHub)', 'https://github.com/p0deje/Maccy'),
              ('Maccy trên Mac App Store', 'https://apps.apple.com/app/id1527619437'),
              ('CopyClip 2 trên Mac App Store', 'https://apps.apple.com/app/id1020812363'),
              ('Bảng giá Paste', 'https://pasteapp.io/pricing'),
              ('Paste trên Mac App Store', 'https://apps.apple.com/app/id967805235'),
              ('Bảng giá Raycast', 'https://www.raycast.com/pricing'),
              ('Apple: Tìm kiếm lịch sử Bảng nhớ tạm trên Mac (tiếng Anh)', 'https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/26/mac/26')],
  'related': [],
  'more': [('Lịch sử clipboard trên Mac', '{HOME}mintclip-lich-su-clipboard-mac/', 'Tìm và dán lại thứ đã copy từ mấy hôm trước.'),
           ('Clipboard trên Mac ở đâu?', '{HOME}clipboard-o-dau-tren-mac/', 'Xem lần copy cuối, và các lần gần đây.'),
           ('Cách dán không định dạng trên Mac', '{HOME}dan-khong-dinh-dang-mac/', 'Chữ dán vào theo kiểu của tài liệu, ở mọi app.'),
           ('So sánh app gọn thanh menu', '{HOME}app-gon-thanh-menu-mac/', 'Bartender, Ice, Hidden Bar và Mintbar.')],
  'alt': 'clipboard-managers-mac'},
 {'lang': 'vi',
  'slug': 'app-gon-thanh-menu-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 phút đọc',
  'layout': 'A',
  'title': 'App gọn thanh menu: Bartender, Ice, Hidden Bar | Tidymint',
  'desc': 'So sánh app gọn thanh menu Mac: cài đặt sẵn của macOS, Bartender, Ice, Hidden Bar và Mintbar. Cách mỗi app giấu icon, giá, và bản macOS được hỗ trợ.',
  'crumb': 'So sánh app gọn thanh menu',
  'h1': 'So sánh app gọn menu bar (thanh menu): Bartender, Ice, Hidden Bar',
  'dek': 'App nào cũng muốn một icon trên đầu màn hình. Các công cụ này giấu, gom nhóm hoặc dọn gọn chúng. Mỗi app làm thế nào, giá bao nhiêu, hỗ trợ macOS nào, và chọn ra sao.',
  'side': 'Gom icon menu bar vào nhóm, bấm là mở.',
  'tldr': '',
  'toc': [('tieu-chi', 'Nên xem gì ở app menu bar'), ('cac-app', 'Các app đáng cân nhắc'), ('tom-tat', 'Bảng tóm tắt'), ('bat-dau', 'Bắt đầu với Mintbar'), ('faq', 'Câu hỏi thường gặp')],
  'body': '\n'
          '<p>Wi-Fi, pin, VPN, ổ đám mây, app chat: phía phải menu bar đầy dần, và trên MacBook có tai thỏ, vài icon không còn bấm tới được.</p>\n'
          '<p>Các công cụ dưới đây đi theo hai hướng. Phần lớn giấu icon ít dùng sau một mũi tên hay một thanh phụ. Mintbar thì gom icon thành nhóm, để icon nào cũng chỉ một cú bấm. Chúng còn khác '
          'nhau ở giá và ở bản macOS hỗ trợ, điều quan trọng hơn từ khi macOS 27 đổi cách menu bar hoạt động.</p>\n'
          '<p>App menu bar cần các quyền như Trợ năng, nên độ tin cậy quan trọng. Mintbar, một phần của Tidymint, là app của chúng tôi; chúng tôi ghi rõ ở chỗ nhắc tới. Giá và phiên bản lấy theo '
          'trang của từng app, GitHub hoặc App Store ngày 18/12/2026.</p>\n'
          '\n'
          '<h2 id="tieu-chi">Nên xem gì ở app menu bar</h2>\n'
          '<ul>\n'
          '<li><b>Cách dọn:</b> giấu icon sau mũi tên, chuyển sang thanh phụ, hay gom nhóm.</li>\n'
          '<li><b>Mở icon đã giấu:</b> một cú bấm, rê chuột, phím tắt hay ô tìm.</li>\n'
          '<li><b>Bản macOS của bạn:</b> có hỗ trợ bản bạn dùng, kể cả macOS 27 không.</li>\n'
          '<li><b>Quyền:</b> app xin quyền gì, để làm gì.</li>\n'
          '<li><b>Giá:</b> miễn phí, mua một lần hay thuê bao.</li>\n'
          '<li><b>Bảo trì:</b> lần cập nhật gần nhất.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="cac-app">Các app đáng cân nhắc</h2>\n'
          '<h3>Cài đặt Thanh menu của macOS (có sẵn)</h3>\n'
          '<p>Ở Cài đặt hệ thống → Thanh menu, bạn chọn mục hệ thống và icon app nào được hiện, giữ ⌘ để kéo icon đổi chỗ hay ra khỏi thanh. Bạn cũng có thể ẩn cả thanh tới khi trỏ chuột lên.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> vài icon bạn tắt hẳn được.</li>\n'
          '<li><b>Đổi lại:</b> icon đã tắt là mất tới khi bật lại; không gom nhóm được.</li>\n'
          '<li><b>Giá:</b> miễn phí, có sẵn.</li>\n'
          '<li><b>Chạy trên:</b> mọi máy Mac.</li>\n'
          '</ul>\n'
          '<h3><a href="https://www.macbartender.com" rel="nofollow">Bartender</a></h3>\n'
          '<p>Bartender là app quản lý menu bar trả phí lâu năm. Trang của hãng bán Bartender 7 mua một lần, Bartender Pro theo năm có dùng thử 14 ngày, và gói trọn đời, cho macOS 26 Tahoe và macOS '
          '27.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> người muốn nhiều cài đặt và tự động hoá nhất.</li>\n'
          '<li><b>Đổi lại:</b> trả phí; giá tải động trên trang và đổi theo ưu đãi.</li>\n'
          '<li><b>Giá:</b> mua một lần, theo năm hoặc trọn đời; xem trang Bartender.</li>\n'
          '<li><b>Chạy trên:</b> macOS 26 và 27.</li>\n'
          '</ul>\n'
          '<h3><a href="https://github.com/jordanbaird/Ice" rel="nofollow">Ice</a></h3>\n'
          '<p>Ice là app quản lý menu bar miễn phí, mã nguồn mở (GPL-3.0), giấu icon và hiện lại khi rê chuột. Bản ổn định gần nhất, 0.11.12, ra ngày 29/10/2024; các bản thử nghiệm có trong năm '
          '2025.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> công cụ miễn phí, mã nguồn mở trên macOS 14 trở lên.</li>\n'
          '<li><b>Đổi lại:</b> chưa có bản ổn định mới từ 10/2024, nên kiểm xem có chạy trên bản macOS của bạn không.</li>\n'
          '<li><b>Giá:</b> miễn phí.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://github.com/dwarvesf/hidden" rel="nofollow">Hidden Bar</a></h3>\n'
          '<p>Hidden Bar là app miễn phí, mã nguồn mở (MIT), giấu icon sau một mũi tên: bấm để hiện hoặc ẩn. README của app ghi bản App Store không giấu được icon trên macOS 27; trên bản này hãy '
          'dùng bản GitHub hoặc Homebrew. Bản 1.14.0 ra ngày 17/12/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> một mũi tên đơn giản, miễn phí để cất icon.</li>\n'
          '<li><b>Đổi lại:</b> trên macOS 27, bản App Store không giấu được icon.</li>\n'
          '<li><b>Giá:</b> miễn phí.</li>\n'
          '<li><b>Chạy trên:</b> macOS 13 Ventura trở lên.</li>\n'
          '</ul>\n'
          '<h3>Mintbar (trong Tidymint)</h3>\n'
          '<p>Mintbar là phần gom icon menu bar của Tidymint, app Mac do chúng tôi làm. Trên macOS 27, Mintbar đưa icon các app bạn chọn vào sau một icon nhóm: bấm nhóm là các app mở ra ngay bên '
          'dưới, bấm một app để mở menu của nó. Không app nào bị tắt. Trên macOS 14 tới 26, Mintbar dùng một mũi tên và một vạch ngăn.</p>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="Trang Mintbar của Tidymint: danh sách app có icon trên menu bar và hai nhóm AI, Kết nối" width="1600" height="1079" '
          'loading="lazy"><figcaption>Trang Mintbar: mỗi app nằm trong nhóm nào, và hai nhóm đang dùng.</figcaption></figure>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> giữ icon nào cũng bấm tới được theo nhóm, trên macOS 27.</li>\n'
          '<li><b>Đổi lại:</b> trên macOS 27 cần quyền Trợ năng và Ghi màn hình. Miễn phí 2 nhóm, mỗi nhóm 4 app; nhiều hơn cần Plus.</li>\n'
          '<li><b>Giá:</b> miễn phí 2 nhóm. Tidymint Plus mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên; nhóm có trên macOS 27.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tom-tat">Bảng tóm tắt</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Cách dọn</th><th>Giá</th><th>Chạy trên</th><th>Cập nhật gần nhất</th></tr>\n'
          '<tr><td>Cài đặt Thanh menu</td><td>Tắt icon</td><td>Miễn phí</td><td>Mọi máy Mac</td><td>Theo macOS</td></tr>\n'
          '<tr><td>Bartender</td><td>Giấu, thanh phụ</td><td>Trả phí</td><td>macOS 26, 27</td><td>Bartender 7</td></tr>\n'
          '<tr><td>Ice</td><td>Giấu, hiện khi rê chuột</td><td>Miễn phí</td><td>macOS 14+</td><td>10/2024 (bản ổn định)</td></tr>\n'
          '<tr><td>Hidden Bar</td><td>Mũi tên</td><td>Miễn phí</td><td>macOS 13+</td><td>12/2026</td></tr>\n'
          '<tr><td>Mintbar</td><td>Nhóm (macOS 27)</td><td>Miễn phí; Plus mua một lần</td><td>macOS 14+</td><td>12/2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Mẹo:</b> chỉ chạy một app quản lý menu bar mỗi lúc. Hai app cùng dời icon sẽ giành nhau.</p></div>\n'
          '\n'
          '<h2 id="bat-dau">Bắt đầu với Mintbar</h2>\n'
          '<ol>\n'
          '<li>Tải Tidymint, chuyển vào thư mục Ứng dụng rồi mở app.</li>\n'
          '<li>Chọn <b>Công cụ → Mintbar</b>, bấm <b>Bật Mintbar</b>. Trên macOS 27, cho phép Trợ năng và Ghi màn hình.</li>\n'
          '<li>Ở mục <b>Nhóm</b>, bấm <b>Thêm nhóm</b>, tick các app muốn gom.</li>\n'
          '</ol>\n'
          '<p>Hướng dẫn đủ: <a href="{HOME}mintbar-gon-thanh-menu-mac/">gom icon thanh menu Mac bằng Mintbar</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintbar/">Mẹo Mintbar</a>.</p>\n',
  'faq': [('Có app miễn phí thay Bartender không?',
           'Ice và Hidden Bar miễn phí, mã nguồn mở, Mintbar miễn phí 2 nhóm. Trên macOS 27, dùng Hidden Bar bản GitHub: bản App Store không giấu được icon ở đó.'),
          ('Giấu icon thanh menu mà không cần app được không?',
           'Bạn tắt icon được trong Cài đặt hệ thống, Thanh menu, hoặc giữ Command rồi kéo icon ra khỏi thanh. Icon khi đó mất hẳn, không phải bị giấu, tới khi bạn bật lại.'),
          ('Vì sao icon thanh menu khuất sau tai thỏ?', 'Tai thỏ chiếm phần giữa thanh; khi menu của app dài, icon ở phía trái vùng icon hết chỗ. Người dùng báo có icon bị khuất sau tai thỏ.'),
          ('Chạy hai app quản lý thanh menu cùng lúc được không?', 'Không nên: cả hai cùng cố dời những icon giống nhau. Chọn một app, và thoát app kia trước khi đổi.')],
  'sources': [('Bartender: các gói mua', 'https://www.macbartender.com/purchase/'),
              ('Ice (GitHub)', 'https://github.com/jordanbaird/Ice'),
              ('Hidden Bar (GitHub)', 'https://github.com/dwarvesf/hidden'),
              ('Hidden Bar trên Mac App Store', 'https://apps.apple.com/app/id1452453066'),
              ('Apple: Thay đổi cài đặt Thanh menu trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlad96d366/mac')],
  'related': [],
  'more': [('Cách tuỳ chỉnh thanh menu trên Mac', '{HOME}tuy-chinh-thanh-menu-mac/', 'Các cài đặt macOS có sẵn.'),
           ('Mẹo Mintbar, có clip ngắn', '{HOME}meo-mintbar/', 'Mở nhóm, tiện ích, phím tắt, trong clip ngắn.'),            ('Gom icon thanh menu Mac bằng Mintbar', '{HOME}mintbar-gon-thanh-menu-mac/', 'Gom icon theo nhóm, bấm là mở.'),
           ('So sánh app xếp cửa sổ Mac', '{HOME}app-xep-cua-so-mac/', 'Rectangle, Magnet, BetterSnapTool và Mintangle.'),
           ('So sánh app lịch sử clipboard', '{HOME}app-lich-su-clipboard-mac/', 'Maccy, CopyClip, Paste, Raycast và Mintclip.')],
  'alt': 'menu-bar-apps-mac'},
 {'lang': 'vi',
  'slug': 'app-xep-cua-so-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '7 phút đọc',
  'layout': 'A',
  'title': 'So sánh app xếp cửa sổ Mac: Rectangle, Magnet | Tidymint',
  'desc': 'So sánh app xếp cửa sổ Mac: tính năng xếp sẵn của macOS, Rectangle, Magnet, BetterSnapTool và Mintangle. Phím tắt, vùng kéo, giá và bản macOS cần có.',
  'crumb': 'So sánh app xếp cửa sổ',
  'h1': 'So sánh app xếp cửa sổ Mac: Rectangle, Magnet',
  'dek': 'Đưa cửa sổ về nửa màn hình hay một góc bằng một phím hoặc một cú kéo. macOS làm sẵn được gì, Rectangle, Magnet, BetterSnapTool và Mintangle thêm gì, giá bao nhiêu, chọn thế nào.',
  'side': 'Đưa cửa sổ về nửa màn hình, một góc, chỉ một phím.',
  'tldr': '',
  'toc': [('tieu-chi', 'Nên xem gì ở app xếp cửa sổ'), ('cac-app', 'Các app đáng cân nhắc'), ('tom-tat', 'Bảng tóm tắt'), ('bat-dau', 'Bắt đầu với Mintangle'), ('faq', 'Câu hỏi thường gặp')],
  'body': '\n'
          '<p>Bạn muốn tài liệu bên trái, trình duyệt bên phải, và sáng nào cũng ngồi kéo mép cửa sổ bằng tay.</p>\n'
          '<p>Từ macOS 15, Mac tự xếp cửa sổ được. Các app dưới đây thêm vị trí (góc, một phần ba), thêm cách gọi (phím tắt, vùng kéo) và cài đặt riêng. Chúng khác nhau ở giá, số kiểu bố cục và bản '
          'macOS cần có.</p>\n'
          '<p>App xếp cửa sổ cần quyền Trợ năng để dời cửa sổ, nên độ tin cậy quan trọng. Mintangle, một phần của Tidymint, là app của chúng tôi; chúng tôi ghi rõ ở chỗ nhắc tới. Giá và phiên bản '
          'lấy theo trang của từng app, GitHub hoặc App Store ngày 18/12/2026.</p>\n'
          '\n'
          '<h2 id="tieu-chi">Nên xem gì ở app xếp cửa sổ</h2>\n'
          '<ul>\n'
          '<li><b>Vị trí:</b> chỉ nửa màn hình, hay cả góc, một phần ba, căn giữa.</li>\n'
          '<li><b>Cách gọi:</b> phím tắt, kéo vào mép, hay menu.</li>\n'
          '<li><b>Phím dễ nhớ:</b> bộ phím mặc định rõ ràng, đổi được.</li>\n'
          '<li><b>Nhiều màn hình:</b> chuyển cửa sổ sang màn hình kế bên.</li>\n'
          '<li><b>Giá:</b> miễn phí, mua một lần hay nâng cấp trả phí.</li>\n'
          '<li><b>Bản macOS:</b> bản cần có, và cách sống chung với tính năng xếp của macOS.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="cac-app">Các app đáng cân nhắc</h2>\n'
          '<h3>Xếp cửa sổ của macOS (có sẵn)</h3>\n'
          '<p>Từ macOS 15, kéo cửa sổ vào mép trái hay phải, dùng menu Cửa sổ, hoặc nhấn Fn-Control kèm phím mũi tên. Split View cũng đặt hai app cạnh nhau ở chế độ toàn màn hình.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> nửa màn hình trên macOS 15 trở lên, không cần cài gì.</li>\n'
          '<li><b>Đổi lại:</b> không có phím cho bốn góc; không có trên macOS 14.</li>\n'
          '<li><b>Giá:</b> miễn phí, có sẵn.</li>\n'
          '<li><b>Chạy trên:</b> macOS 15 trở lên (xếp cửa sổ).</li>\n'
          '</ul>\n'
          '<h3><a href="https://rectangleapp.com" rel="nofollow">Rectangle</a></h3>\n'
          '<p>Rectangle miễn phí, mã nguồn mở. App dời và đổi cỡ cửa sổ bằng phím tắt hoặc vùng kéo. Rectangle Pro trả phí có thêm tính năng, dùng thử 10 ngày. Bản 2.0.6 ra ngày 16/12/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> bộ phím tắt và vùng kéo đầy đủ, miễn phí.</li>\n'
          '<li><b>Đổi lại:</b> tính năng thêm nằm trong app Pro trả phí riêng.</li>\n'
          '<li><b>Giá:</b> miễn phí; Rectangle Pro trả phí.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://magnet.crowdcafe.com" rel="nofollow">Magnet</a></h3>\n'
          '<p>Magnet xếp cửa sổ bằng vùng kéo, phím tắt hoặc nút xanh, và cho thêm lệnh tự tạo. Trang App Store ghi giấy phép vĩnh viễn, không thuê bao, không mua thêm trong app. Lần cập nhật gần '
          'nhất ngày 12/04/2025.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> mua một lần trên App Store.</li>\n'
          '<li><b>Đổi lại:</b> trả phí, và gần đây ít cập nhật hơn.</li>\n'
          '<li><b>Giá:</b> 4,99 USD, mua một lần trên Mac App Store.</li>\n'
          '<li><b>Chạy trên:</b> macOS 13 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://folivora.ai" rel="nofollow">BetterSnapTool</a></h3>\n'
          '<p>BetterSnapTool xếp cửa sổ khi bạn kéo vào góc hay mép, và cho tự vẽ vùng xếp riêng, gán phím tắt. Bản 1.10.2 ra ngày 18/10/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> vùng xếp tự tạo với giá rẻ.</li>\n'
          '<li><b>Đổi lại:</b> dựa vào thao tác kéo là chính; ít phím tắt dựng sẵn.</li>\n'
          '<li><b>Giá:</b> 1,99 USD, mua một lần trên Mac App Store.</li>\n'
          '<li><b>Chạy trên:</b> macOS 12 trở lên.</li>\n'
          '</ul>\n'
          '<h3>Mintangle (trong Tidymint)</h3>\n'
          '<p>Mintangle là phần xếp cửa sổ của Tidymint, app Mac do chúng tôi làm. Một phím đưa cửa sổ đang dùng về nửa màn hình, một góc, giữa màn hình hay phóng to: <kbd>⌃</kbd> <kbd>⌥</kbd> kèm '
          'mũi tên cho nửa màn hình, <kbd>⌃</kbd> <kbd>⌥</kbd> U, I, J, K cho bốn góc. Bạn cũng kéo cửa sổ vào mép được. Mintangle tắt sẵn tới khi bạn bật.</p>\n'
          '<figure class="fig-app wide"><img src="../mintangle.jpg" alt="Trang Mintangle của Tidymint với bảng phím tắt" width="1600" height="1079" loading="lazy"><figcaption>Trang Mintangle: mỗi '
          'phím tắt kèm hình nhỏ cho biết cửa sổ sẽ nằm ở đâu.</figcaption></figure>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> nửa màn hình và góc chỉ một phím, trên macOS 14 trở lên, đi cùng các công cụ khác của Tidymint.</li>\n'
          '<li><b>Đổi lại:</b> một phần ba màn hình, chuyển sang màn hình hay Desktop khác, bấm lại phím để đổi độ rộng cần Plus.</li>\n'
          '<li><b>Giá:</b> miễn phí cho các vị trí cơ bản. Tidymint Plus mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tom-tat">Bảng tóm tắt</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Cách gọi</th><th>Giá</th><th>Chạy trên</th><th>Cập nhật gần nhất</th></tr>\n'
          '<tr><td>macOS</td><td>Kéo, menu Cửa sổ, Fn-Control</td><td>Miễn phí</td><td>macOS 15+</td><td>Theo macOS</td></tr>\n'
          '<tr><td>Rectangle</td><td>Phím tắt, vùng kéo</td><td>Miễn phí (Pro trả phí)</td><td>macOS 14+</td><td>12/2026</td></tr>\n'
          '<tr><td>Magnet</td><td>Vùng kéo, phím tắt, nút xanh</td><td>4,99 USD một lần</td><td>macOS 13+</td><td>04/2025</td></tr>\n'
          '<tr><td>BetterSnapTool</td><td>Kéo, vùng tự tạo, phím tắt</td><td>1,99 USD một lần</td><td>macOS 12+</td><td>10/2026</td></tr>\n'
          '<tr><td>Mintangle</td><td>Phím tắt, kéo vào mép</td><td>Miễn phí; Plus mua một lần</td><td>macOS 14+</td><td>12/2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Mẹo:</b> từ macOS 15, nếu app xếp cửa sổ của bạn cũng xếp khi kéo, hãy tắt tính năng kéo để xếp của macOS, để hai bên không cùng phản ứng.</p></div>\n'
          '\n'
          '<h2 id="bat-dau">Bắt đầu với Mintangle</h2>\n'
          '<ol>\n'
          '<li>Tải Tidymint và mở app.</li>\n'
          '<li>Chọn <b>Công cụ → Mintangle</b>, bấm <b>Bật và cấp quyền</b>. Bật Tidymint trong mục Trợ năng.</li>\n'
          '<li>Nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>←</kbd> để đưa cửa sổ đang dùng về nửa trái.</li>\n'
          '</ol>\n'
          '<p>Hướng dẫn đủ: <a href="{HOME}mintangle-xep-cua-so-mac/">cách chia đôi màn hình MacBook bằng một phím</a>. Xem từng phím trong clip ngắn: <a href="{HOME}meo-mintangle/">Mẹo Mintangle</a>.</p>\n',
  'faq': [('Có app xếp cửa sổ miễn phí cho Mac không?', 'Có. macOS 15 trở lên tự xếp cửa sổ, Rectangle miễn phí và mã nguồn mở, Mintangle miễn phí cho nửa màn hình, góc, giữa màn hình và phóng to.'),
          ('Rectangle và Magnet khác nhau thế nào?',
           'Rectangle miễn phí, mã nguồn mở, có app Pro trả phí riêng. Magnet là 4,99 USD mua một lần trên App Store. Cả hai dùng phím tắt và thao tác kéo để xếp cửa sổ.'),
          ('macOS có tự xếp cửa sổ không?', 'Từ macOS 15 thì có: kéo cửa sổ vào mép trái hay phải, dùng menu Cửa sổ, hoặc nhấn Fn-Control kèm phím mũi tên. macOS chưa có phím cho bốn góc.'),
          ('Vì sao app xếp cửa sổ cần quyền Trợ năng?', 'macOS chỉ cho một app dời và đổi cỡ cửa sổ của app khác khi bạn cho phép ở Quyền riêng tư & Bảo mật, Trợ năng. Chỉ cấp cho app bạn tin.')],
  'sources': [('Rectangle', 'https://rectangleapp.com'),
              ('Rectangle (GitHub)', 'https://github.com/rxhanson/Rectangle'),
              ('Magnet trên Mac App Store', 'https://apps.apple.com/app/id441258766'),
              ('BetterSnapTool trên Mac App Store', 'https://apps.apple.com/app/id417375580'),
              ('Apple: Xếp cửa sổ trên Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlef287e5d/mac'),
              ('Apple: Cho phép ứng dụng trợ năng truy cập vào máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mh43185/mac')],
  'related': [],
  'more': [('Cách chia đôi màn hình MacBook bằng một phím', '{HOME}mintangle-xep-cua-so-mac/', 'Hai cửa sổ cạnh nhau, chỉ một phím.'),            ('Mẹo Mintangle, có clip ngắn', '{HOME}meo-mintangle/', 'Nửa màn hình, góc, chia ba, trong clip ngắn.'),
           ('So sánh app gọn thanh menu', '{HOME}app-gon-thanh-menu-mac/', 'Bartender, Ice, Hidden Bar và Mintbar.'),
           ('So sánh app kệ thả file', '{HOME}app-ke-tha-file-mac/', 'Dropover, Yoink và Mintdrop.'),
           ('So sánh app lịch sử clipboard', '{HOME}app-lich-su-clipboard-mac/', 'Maccy, CopyClip, Paste, Raycast và Mintclip.')],
  'alt': 'window-manager-mac'},
 {'lang': 'vi',
  'slug': 'app-ke-tha-file-mac',
  'topic': 'compare',
  'date': '2026-12-18',
  'read': '6 phút đọc',
  'layout': 'A',
  'title': 'So sánh app kệ thả file Mac: Dropover, Yoink | Tidymint',
  'desc': 'So sánh app kệ thả file cho Mac: Dropover, Yoink và Mintdrop. Cách mỗi app mở kệ, làm được gì với file, giá bao nhiêu và cần bản macOS nào nữa.',
  'crumb': 'So sánh app kệ thả file',
  'h1': 'So sánh app kệ thả file Mac: Dropover, Yoink',
  'dek': 'Kệ thả file giữ file giúp bạn trong lúc đi tới chỗ cần đặt. Dropover, Yoink và Mintdrop mở kệ thế nào, làm thêm được gì, giá bao nhiêu, và chọn ra sao.',
  'side': 'Gom file lên kệ, rồi thả từng file đúng chỗ.',
  'tldr': '',
  'toc': [('tieu-chi', 'Nên xem gì ở app kệ thả file'), ('cac-app', 'Các app đáng cân nhắc'), ('tom-tat', 'Bảng tóm tắt'), ('bat-dau', 'Bắt đầu với Mintdrop'), ('faq', 'Câu hỏi thường gặp')],
  'body': '\n'
          '<p>Ảnh trong Tải về, một PDF trên màn hình nền, logo nằm sâu trong thư mục dự án, và một email cần cả ba. Kéo từng file một là phải xoay xở giữa các cửa sổ.</p>\n'
          '<p>macOS không có kệ riêng. Các app dưới đây cho bạn một cửa sổ nhỏ nổi trên màn hình: thả file vào từ bất cứ đâu, rồi kéo ra đúng chỗ. Chúng khác nhau ở cách mở kệ, việc làm thêm được '
          'với file, và cách thu tiền.</p>\n'
          '<p>Kệ thấy các file bạn thả vào, nên cần biết file đi đâu. Mintdrop, một phần của Tidymint, là app của chúng tôi; chúng tôi ghi rõ ở chỗ nhắc tới. Giá và phiên bản lấy theo trang của từng '
          'app hoặc App Store ngày 18/12/2026.</p>\n'
          '\n'
          '<h2 id="tieu-chi">Nên xem gì ở app kệ thả file</h2>\n'
          '<ul>\n'
          '<li><b>Mở kệ:</b> lắc khi kéo, phím tắt, menu bar hay tai thỏ.</li>\n'
          '<li><b>Nhiều kệ:</b> một kệ, hay nhiều kệ ghim và đặt tên được.</li>\n'
          '<li><b>Thao tác với file:</b> chia sẻ, tải lên, đổi cỡ, đổi định dạng, nén.</li>\n'
          '<li><b>Hoàn tác:</b> trả file về chỗ cũ khi thả nhầm.</li>\n'
          '<li><b>Giá:</b> miễn phí, bản miễn phí có giới hạn, hay mua một lần.</li>\n'
          '<li><b>Bản macOS:</b> bản cần có.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="cac-app">Các app đáng cân nhắc</h2>\n'
          '<h3><a href="https://dropoverapp.com" rel="nofollow">Dropover</a></h3>\n'
          '<p>Dropover mở kệ khi bạn lắc lúc đang kéo, từ menu bar, tai thỏ, phím tắt hoặc từ clipboard. Kệ ghim, gắn mép và đặt tên được. Tải miễn phí: 14 ngày đầu đủ tính năng, sau đó vẫn miễn phí '
          'nhưng phải chờ 3 giây trước khi thao tác với kệ; bản Pro bỏ thời gian chờ này. Bản 5.4.1 ra ngày 06/12/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> nhiều kệ và nhiều cách mở kệ.</li>\n'
          '<li><b>Đổi lại:</b> sau 14 ngày, bản miễn phí phải chờ 3 giây mỗi kệ.</li>\n'
          '<li><b>Giá:</b> miễn phí; Pro mua một lần 7,99 USD (tại Mỹ).</li>\n'
          '<li><b>Chạy trên:</b> macOS 13 trở lên.</li>\n'
          '</ul>\n'
          '<h3><a href="https://eternalstorms.at/yoink/mac/" rel="nofollow">Yoink</a></h3>\n'
          '<p>Yoink là kệ nằm ở mép màn hình, gom nhiều mục thành chồng. Kèm app iPhone, iPad bán riêng, Yoink chuyển file qua lại giữa các thiết bị. Bản 3.7.7 ra ngày 09/12/2026.</p>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> kệ lâu năm, và chuyển file giữa Mac với iPhone.</li>\n'
          '<li><b>Đổi lại:</b> trả phí sau thời gian dùng thử; app iPhone bán riêng.</li>\n'
          '<li><b>Giá:</b> 8,99 USD mua một lần trên Mac App Store hoặc trang của người làm, có dùng thử.</li>\n'
          '<li><b>Chạy trên:</b> macOS 12 trở lên.</li>\n'
          '</ul>\n'
          '<h3>Mintdrop (trong Tidymint)</h3>\n'
          '<p>Mintdrop là kệ thả file của Tidymint, app Mac do chúng tôi làm. Lắc khi đang kéo file, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>, là kệ hiện ra. Thả file lên kệ, rồi kéo từng '
          'file vào thư mục hay app. Hoàn tác đưa file đã chuyển về chỗ cũ. Mintdrop không cần quyền nào của macOS.</p>\n'
          '<figure class="fig-app wide"><img src="../mintdrop.jpg" alt="Trang Mintdrop của Tidymint với chiếc kệ nổi đang giữ bốn file: một ảnh chụp, một ảnh, một PDF và một file chữ" width="1600" '
          'height="891" loading="lazy"><figcaption>Mintdrop: file nằm chờ trên kệ tới khi bạn thả từng file đúng chỗ.</figcaption></figure>\n'
          '<ul>\n'
          '<li><b>Hợp với:</b> một kệ nhẹ có Hoàn tác, đi cùng các công cụ khác của Tidymint.</li>\n'
          '<li><b>Đổi lại:</b> một kệ. Miễn phí giữ 5 file; kéo cả nhóm, Chuyển tới, và thao tác ảnh (đổi cỡ, đổi định dạng, lấy chữ, nén) cần Plus.</li>\n'
          '<li><b>Giá:</b> miễn phí 5 file. Tidymint Plus mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói.</li>\n'
          '<li><b>Chạy trên:</b> macOS 14 trở lên.</li>\n'
          '</ul>\n'
          '\n'
          '<h2 id="tom-tat">Bảng tóm tắt</h2>\n'
          '<div class="tbl"><table><tr><th>App</th><th>Mở bằng</th><th>Giá</th><th>Chạy trên</th><th>Cập nhật gần nhất</th></tr>\n'
          '<tr><td>Dropover</td><td>Lắc, menu bar, tai thỏ, phím tắt</td><td>Miễn phí có thời gian chờ, Pro 7,99 USD một lần</td><td>macOS 13+</td><td>12/2026</td></tr>\n'
          '<tr><td>Yoink</td><td>Mép màn hình</td><td>8,99 USD một lần</td><td>macOS 12+</td><td>12/2026</td></tr>\n'
          '<tr><td>Mintdrop</td><td>Lắc, ⌃⌥S</td><td>Miễn phí 5 file; Plus mua một lần</td><td>macOS 14+</td><td>12/2026</td></tr></table></div>\n'
          '<div class="ptip"><p><b>Mẹo:</b> trong Finder, thả file vào thư mục cùng ổ là chuyển file; giữ <kbd>⌥</kbd> lúc thả để chép. Kệ cũng theo đúng luật này.</p></div>\n'
          '\n'
          '<h2 id="bat-dau">Bắt đầu với Mintdrop</h2>\n'
          '<ol>\n'
          '<li>Tải Tidymint và mở app.</li>\n'
          '<li>Chọn <b>Công cụ → Mintdrop</b>, bấm <b>Bật Mintdrop</b>.</li>\n'
          '<li>Kéo một file rồi lắc con trỏ: kệ hiện ngay bên dưới.</li>\n'
          '</ol>\n'
          '<p>Hướng dẫn đủ: <a href="{HOME}mintdrop-ke-tha-file-mac/">gom file từ nhiều nơi về một kệ nổi</a>. Xem từng mẹo trong clip ngắn: <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>\n',
  'faq': [('Kệ thả file trên Mac là gì?', 'Là một cửa sổ nhỏ nổi trên màn hình, giữ file giúp bạn trong lúc đi tới chỗ cần đặt. Bạn thả file vào từ nhiều nơi, rồi kéo từng file ra thư mục hay app.'),
          ('Dropover có miễn phí không?',
           'Tải miễn phí. 14 ngày đầu đủ tính năng; sau đó vẫn miễn phí nhưng phải chờ 3 giây trước khi thao tác với kệ. Dropover Pro, mua một lần 7,99 USD tại Mỹ, bỏ thời gian chờ.'),
          ('macOS có kệ thả file không?', 'Không. Bạn có thể để tạm file trên màn hình nền hay trong một cửa sổ Finder, nhưng macOS không có kệ nổi.'),
          ('Kệ chuyển hay chép file của tôi?', 'Chỗ bạn thả quyết định, giống Finder: thư mục cùng ổ thì chuyển, ổ khác thì chép, còn app như Mail thì nhận một bản sao.')],
  'sources': [('Dropover: hỏi đáp (giá)', 'https://dropoverapp.com/faq'),
              ('Dropover trên Mac App Store', 'https://apps.apple.com/app/id1355679052'),
              ('Yoink cho Mac', 'https://eternalstorms.at/yoink/mac/'),
              ('Yoink trên Mac App Store', 'https://apps.apple.com/app/id457622435')],
  'related': [],
  'more': [('Gom file từ nhiều nơi về một kệ nổi', '{HOME}mintdrop-ke-tha-file-mac/', 'Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ.'),
           ('Kéo thả không được trên Mac', '{HOME}keo-tha-khong-duoc-mac/', 'Kiểm gì khi file không kéo được.'),
           ('So sánh app xếp cửa sổ Mac', '{HOME}app-xep-cua-so-mac/', 'Rectangle, Magnet, BetterSnapTool và Mintangle.'),
           ('So sánh app lịch sử clipboard', '{HOME}app-lich-su-clipboard-mac/', 'Maccy, CopyClip, Paste, Raycast và Mintclip.')],
  'alt': 'drop-shelf-apps-mac'}])

# Wave 3 guides (content plan research/2026-12-18_web-content-plan.md), layout A, 18/12/2026: uninstall Chrome, uninstall Zoom
GUIDES.extend([
dict(
  lang="en", slug="uninstall-chrome-mac", topic="apps", date="2026-12-18", read="6 min read", layout="A",
  title="How to Uninstall Google Chrome on Mac (2026) | Tidymint",
  desc="Uninstall Google Chrome on Mac: save your bookmarks, move the app to the Trash, delete the profile data it leaves and see what happens to Google's updater.",
  crumb="Uninstall Chrome",
  h1="How to Uninstall Google Chrome on Mac",
  dek="Remove Chrome from your Mac and keep what you want to keep. How to save your bookmarks, delete the app, clear the profile data it leaves behind and deal with Google's updater.",
  side="Clear Chrome's cache and remove apps. Everything goes to the Trash first.",
  tldr="", toc=[("bookmarks","Save your bookmarks first"),("finder","Delete Chrome in Finder"),("profile","Delete Chrome's profile data"),("tidymint","Uninstall Chrome with Tidymint"),("updater","What about Google's updater?"),("faq","FAQ")],
  howto=("Uninstall Google Chrome on Mac", ["Right-click Chrome in the Dock and choose Quit.", "Open Finder and click Applications in the sidebar.", "Drag Google Chrome to the Trash.", "Choose Finder, Empty Trash."]),
  body="""
<p>You moved to Safari or Firefox, but Chrome still sits in Applications and its cache still fills your Library. Or Chrome keeps acting up and you want a clean reinstall.</p>
<p class="answer"><b>The short answer:</b> quit Chrome with <kbd>⌘</kbd><kbd>Q</kbd>, then drag <b>Google Chrome</b> from <b>Applications</b> to the Trash. Your bookmarks and history stay in <code>~/Library/Application Support/Google/Chrome</code>. To remove them too, open that folder with <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> and move its folders to the Trash. Export your bookmarks first if you want to keep them.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>What it removes</th><th>Note</th></tr>
<tr><td>Finder</td><td>The Chrome app</td><td>Google's way; your profile stays</td></tr>
<tr><td>Profile folder</td><td>Bookmarks, history, settings on this Mac</td><td>Data in your Google Account stays</td></tr>
<tr><td>Tidymint</td><td>Chrome, its cache and files named after it</td><td>Logins and history stay locked</td></tr>
<tr><td>Google's updater</td><td>Nothing to do by hand</td><td>Removes itself after the last Google app</td></tr></table></div>

<h2 id="bookmarks">Save your bookmarks first</h2>
<p>Deleting the profile folder removes your bookmarks from this Mac. Export them to a file first, so another browser or a new Chrome can import them.</p>
<ol>
<li>Open Chrome. At the top right, click <b>More</b> (⋮) <b>→ Bookmarks and lists → Bookmark Manager</b>.</li>
<li>At the top of the Bookmark Manager, click <b>More</b> (⋮) <b>→ Export bookmarks</b>.</li>
<li>Choose where to save the file.</li>
</ol>
<p>Chrome saves your bookmarks as an HTML file. Keep it somewhere outside Chrome's folders, such as Documents.</p>
<div class="ptip"><p><b>Pro tip:</b> if you sign in to Chrome, the bookmarks, passwords and settings you save go to your Google Account. Sign in again after a reinstall, or on another computer, and they come back.</p></div>

<h2 id="finder">Delete Chrome in Finder</h2>
<p>This is the way Google describes. It removes the app and leaves your profile data in place.</p>
<ol>
<li>In the Dock, right-click Chrome and choose <b>Quit</b>.</li>
<li>Open <b>Finder</b> and click <b>Applications</b> in the sidebar.</li>
<li>Drag <b>Google Chrome</b> to the Trash. Enter an administrator password if your Mac asks.</li>
<li>Choose <b>Finder → Empty Trash</b> when you're sure.</li>
</ol>
<p>Chrome is gone, but your bookmarks, history and settings are still on your Mac until you delete them.</p>
<h3>Remove sites you installed as apps</h3>
<p>Installed a website as an app, such as Google Docs? Remove it from Chrome before you delete Chrome: open the app, click <b>More</b> (⋮) and choose <b>Uninstall</b>. Their shortcuts live in <code>~/Applications/Chrome Apps</code>.</p>

<h2 id="profile">Delete Chrome's profile data</h2>
<p>Chrome keeps your bookmarks, history and settings in one folder. Google lists deleting it as an optional step.</p>
<ol>
<li>In Finder, choose <b>Go → Go to Folder</b>, or press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>.</li>
<li>Type <code>~/Library/Application Support/Google/Chrome</code> and press <kbd>Return</kbd>.</li>
<li>Select all the folders inside and drag them to the Trash.</li>
</ol>
<p>Your Chrome data is now off this Mac. If you were signed in, what you saved to your Google Account is still there. Leave the <code>Google</code> folder itself: other Google apps may use it.</p>

<h2 id="tidymint">Uninstall Chrome with Tidymint</h2>
<p>Chrome keeps most of its web cache apart from the profile, in <code>~/Library/Caches/Google/Chrome</code>. On our test Mac it held 3 GB. Tidymint clears it first, then removes the app.</p>
<ol>
<li>Quit Chrome. In Tidymint, click <b>Clean by App</b>, then <b>Google Chrome</b>. <b>Browser cache</b> is ticked, <b>On-device AI models</b> wait for you, and <b>Logins, history, passwords</b> are locked.</li>
<li>Click <b>Move to Trash</b>.</li>
<li>Click <b>Uninstaller</b>, select <b>Google Chrome</b> and check the files listed with it, such as its settings file.</li>
<li>Click <b>Uninstall</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Clean by App in Tidymint: Google Chrome with its browser cache, on-device AI models and logins listed apart" width="1600" height="1079" loading="lazy"><figcaption>Clean by App in Tidymint: Google Chrome with its browser cache, on-device AI models and logins listed apart.</figcaption></figure>
<p>Everything goes to the Trash, and Undo puts it back while it's still there. The Uninstaller doesn't list the profile folder, so your bookmarks stay unless you delete it yourself. AppCleaner and Pearcleaner are free alternatives that list an app's related files.</p>

<h2 id="updater">What about Google's updater?</h2>
<p>Chrome is kept up to date by Google Software Update, which also updates other Google apps. It has its own folders, such as <code>~/Library/Google/GoogleSoftwareUpdate</code>, so deleting Chrome doesn't delete it.</p>
<p>You don't need to remove it by hand. Chromium's updater documentation says it checks every hour for apps that are gone. When the last app it updates is uninstalled, it uninstalls itself and leaves only a small log file. While you use another Google app, it stays to keep that app updated.</p>
""",
  faq=[("Does deleting Chrome delete my bookmarks?", "No. Dragging Chrome to the Trash removes only the app. Bookmarks, history and settings stay in ~/Library/Application Support/Google/Chrome until you delete that folder. If you were signed in, bookmarks saved to your Google Account stay there too."),
       ("How do I keep my bookmarks before uninstalling Chrome?", "Export them. In Chrome, click More, Bookmarks and lists, Bookmark Manager, then More and Export bookmarks. Chrome saves an HTML file that another browser can import. Signing in to Chrome also saves them to your Google Account."),
       ("Does Google's updater stay after I uninstall Chrome?", "For a while. Chromium's updater documentation says it checks every hour for removed apps and uninstalls itself once the last app it updates is gone. If you still use another Google app, it stays to keep that app updated."),
       ("Can I clear Chrome's cache instead of uninstalling it?", "Yes. Clean by App in Tidymint lists Chrome's browser cache and on-device AI models apart from logins, history and passwords, which stay locked. Pages and images load from the network again, and Chrome downloads the models again when a feature needs them.")],
  sources=[("Google Chrome Help: Uninstall Google Chrome", "https://support.google.com/chrome/answer/95319?co=GENIE.Platform%3DDesktop"),
           ("Google Chrome Help: Import Chrome bookmarks &amp; settings (export bookmarks)", "https://support.google.com/chrome/answer/96816"),
           ("Google Chrome Help: Get your bookmarks, passwords and more on all your devices", "https://support.google.com/chrome/answer/165139"),
           ("Google Chrome Help: Use web apps", "https://support.google.com/chrome/answer/9658361"),
           ("Chrome Enterprise Help: Manage Chrome updates (Mac)", "https://support.google.com/chrome/a/answer/7591084"),
           ("Chromium: Updater functional specification (Uninstallation)", "https://chromium.googlesource.com/chromium/src/+/main/docs/updater/functional_spec.md"),
           ("Apple: Delete or uninstall apps on Mac", "https://support.apple.com/en-us/102610"),
           ("Apple: Mac keyboard shortcuts", "https://support.apple.com/en-us/102650")],
  related=[],
  more=[("How to uninstall apps on Mac completely", "{HOME}uninstall-apps-mac/", "Delete an app and the settings and caches it leaves behind."),
        ("How to clear cache on Mac", "{HOME}clear-cache-mac/", "What is safe to delete in your caches, and what to leave alone."),
        ("Why your Mac keeps filling up on its own", "{HOME}mac-storage-keeps-filling-up/", "Six things that quietly eat space, and how to stop each one."),
        ("How to stop apps opening at startup on Mac", "{HOME}stop-apps-opening-at-startup-mac/", "Remove login items, background activity and launch agents.")],
  alt="go-chrome-tren-mac",
),

dict(
  lang="vi", slug="go-chrome-tren-mac", topic="apps", date="2026-12-18", read="6 phút đọc", layout="A",
  title="Cách gỡ Google Chrome trên Mac sạch sẽ (2026) | Tidymint",
  desc="Gỡ Google Chrome trên Mac: lưu dấu trang trước, chuyển app vào Thùng rác, xoá dữ liệu hồ sơ Chrome để lại và biết trình cập nhật của Google sẽ ra sao.",
  crumb="Gỡ Chrome",
  h1="Cách gỡ Google Chrome trên Mac",
  dek="Gỡ Chrome khỏi Mac mà vẫn giữ được thứ bạn cần. Cách lưu dấu trang, xoá app, dọn dữ liệu hồ sơ Chrome để lại và xử lý trình cập nhật của Google.",
  side="Dọn bộ nhớ đệm Chrome và gỡ app. Mọi thứ luôn vào Thùng rác trước.",
  tldr="", toc=[("dau-trang","Lưu dấu trang trước"),("finder","Xoá Chrome bằng Finder"),("ho-so","Xoá dữ liệu hồ sơ Chrome"),("tidymint","Gỡ Chrome bằng Tidymint"),("cap-nhat","Trình cập nhật của Google thì sao?"),("faq","Câu hỏi thường gặp")],
  howto=("Gỡ Google Chrome trên Mac", ["Nhấp chuột phải vào Chrome trong Dock, chọn Thoát.", "Mở Finder, bấm Ứng dụng ở thanh bên.", "Kéo Google Chrome vào Thùng rác.", "Chọn Finder, Dọn sạch Thùng rác."]),
  body="""
<p>Bạn đã chuyển sang Safari hay Firefox, nhưng Chrome vẫn nằm trong Ứng dụng và bộ nhớ đệm của nó vẫn chiếm chỗ trong Thư viện. Hoặc Chrome hay lỗi và bạn muốn cài lại từ đầu.</p>
<p class="answer"><b>Trả lời ngắn:</b> thoát Chrome bằng <kbd>⌘</kbd><kbd>Q</kbd>, rồi kéo <b>Google Chrome</b> từ <b>Ứng dụng</b> vào Thùng rác. Dấu trang và lịch sử vẫn nằm trong <code>~/Library/Application Support/Google/Chrome</code>. Muốn xoá luôn, mở thư mục đó bằng <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> rồi chuyển các thư mục bên trong vào Thùng rác. Cần giữ dấu trang thì xuất ra file trước.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Xoá được gì</th><th>Ghi chú</th></tr>
<tr><td>Finder</td><td>App Chrome</td><td>Cách của Google; hồ sơ vẫn còn</td></tr>
<tr><td>Thư mục hồ sơ</td><td>Dấu trang, lịch sử, cài đặt trên máy này</td><td>Dữ liệu trong Tài khoản Google vẫn còn</td></tr>
<tr><td>Tidymint</td><td>Chrome, bộ nhớ đệm và file mang tên Chrome</td><td>Đăng nhập, lịch sử luôn được khoá</td></tr>
<tr><td>Trình cập nhật của Google</td><td>Không cần xoá tay</td><td>Tự gỡ khi app Google cuối cùng không còn</td></tr></table></div>

<h2 id="dau-trang">Lưu dấu trang trước</h2>
<p>Xoá thư mục hồ sơ là mất dấu trang trên máy này. Xuất dấu trang ra file trước, để trình duyệt khác hay Chrome cài lại nhập vào được.</p>
<ol>
<li>Mở Chrome. Ở trên cùng bên phải, bấm <b>Tuỳ chọn khác</b> (⋮) <b>→ Dấu trang và danh sách → Trình quản lý dấu trang</b>.</li>
<li>Ở trên cùng của Trình quản lý dấu trang, bấm <b>Tuỳ chọn khác</b> (⋮) <b>→ Xuất dấu trang</b>.</li>
<li>Chọn nơi lưu file.</li>
</ol>
<p>Chrome lưu dấu trang thành một file HTML. Để file này ngoài thư mục của Chrome, ví dụ trong Tài liệu.</p>
<div class="ptip"><p><b>Mẹo:</b> nếu bạn đăng nhập Chrome, dấu trang, mật khẩu và cài đặt sẽ được lưu vào Tài khoản Google. Cài lại Chrome hay dùng máy khác, đăng nhập lại là có lại đủ.</p></div>

<h2 id="finder">Xoá Chrome bằng Finder</h2>
<p>Đây là cách Google hướng dẫn. Cách này xoá app, còn dữ liệu hồ sơ vẫn giữ nguyên.</p>
<ol>
<li>Trong Dock, nhấp chuột phải vào Chrome, chọn <b>Thoát</b>.</li>
<li>Mở <b>Finder</b>, bấm <b>Ứng dụng</b> ở thanh bên.</li>
<li>Kéo <b>Google Chrome</b> vào Thùng rác. Nhập mật khẩu quản trị nếu máy hỏi.</li>
<li>Chọn <b>Finder → Dọn sạch Thùng rác</b> khi đã chắc chắn.</li>
</ol>
<p>Chrome đã gỡ, nhưng dấu trang, lịch sử và cài đặt vẫn còn trên máy cho tới khi bạn tự xoá.</p>
<h3>Gỡ các trang web đã cài thành app</h3>
<p>Bạn từng cài một trang web thành app, như Google Docs? Gỡ trong Chrome trước khi xoá Chrome: mở app đó, bấm <b>Tuỳ chọn khác</b> (⋮) rồi chọn <b>Gỡ cài đặt</b>. Lối tắt của các app này nằm trong <code>~/Applications/Chrome Apps</code>.</p>

<h2 id="ho-so">Xoá dữ liệu hồ sơ Chrome</h2>
<p>Chrome giữ dấu trang, lịch sử và cài đặt trong một thư mục. Google ghi bước xoá thư mục này là không bắt buộc.</p>
<ol>
<li>Trong Finder, chọn <b>Đi → Đi tới thư mục</b>, hoặc nhấn <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>.</li>
<li>Gõ <code>~/Library/Application Support/Google/Chrome</code> rồi nhấn <kbd>Return</kbd>.</li>
<li>Chọn mọi thư mục bên trong, kéo vào Thùng rác.</li>
</ol>
<p>Dữ liệu Chrome đã rời khỏi máy này. Nếu bạn từng đăng nhập, những gì đã lưu vào Tài khoản Google vẫn còn ở đó. Giữ nguyên thư mục <code>Google</code> bên ngoài: app Google khác có thể đang dùng.</p>

<h2 id="tidymint">Gỡ Chrome bằng Tidymint</h2>
<p>Phần lớn bộ nhớ đệm của Chrome nằm riêng, ngoài thư mục hồ sơ, ở <code>~/Library/Caches/Google/Chrome</code>. Trên máy thử của chúng tôi, thư mục này chiếm 3 GB. Tidymint dọn phần này trước, rồi mới gỡ app.</p>
<ol>
<li>Thoát Chrome. Trong Tidymint, bấm <b>Dọn theo ứng dụng</b>, rồi <b>Google Chrome</b>. <b>Bộ nhớ đệm trình duyệt</b> được chọn sẵn, <b>Mô hình AI chạy tại máy</b> để bạn tự quyết, còn <b>Đăng nhập, lịch sử, mật khẩu</b> luôn được khoá.</li>
<li>Bấm <b>Chuyển vào Thùng rác</b>.</li>
<li>Bấm <b>Gỡ app</b>, chọn <b>Google Chrome</b> và xem các file đi kèm, như file cài đặt của Chrome.</li>
<li>Bấm nút <b>Gỡ app</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Trang Dọn theo ứng dụng của Tidymint: Google Chrome với bộ nhớ đệm trình duyệt, mô hình AI chạy tại máy và mục đăng nhập tách riêng" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: Google Chrome với bộ nhớ đệm trình duyệt, mô hình AI chạy tại máy và mục đăng nhập tách riêng.</figcaption></figure>
<p>Mọi thứ luôn vào Thùng rác trước, còn trong Thùng rác thì bấm Hoàn tác là về chỗ cũ. Gỡ app không liệt kê thư mục hồ sơ, nên dấu trang vẫn còn trừ khi bạn tự xoá. AppCleaner và Pearcleaner là hai lựa chọn miễn phí khác, cũng liệt kê file đi kèm của app.</p>

<h2 id="cap-nhat">Trình cập nhật của Google thì sao?</h2>
<p>Chrome được cập nhật nhờ Google Software Update, trình này cũng cập nhật các app Google khác. Nó có thư mục riêng, như <code>~/Library/Google/GoogleSoftwareUpdate</code>, nên xoá Chrome không xoá theo trình cập nhật.</p>
<p>Bạn không cần tự xoá. Tài liệu trình cập nhật của Chromium ghi: mỗi giờ nó kiểm tra app nào đã bị gỡ. Khi app cuối cùng nó cập nhật không còn, nó tự gỡ và chỉ để lại một file nhật ký nhỏ. Bạn còn dùng app Google khác thì nó ở lại để cập nhật app đó.</p>
""",
  faq=[("Xoá Chrome có mất dấu trang không?", "Không. Kéo Chrome vào Thùng rác chỉ xoá app. Dấu trang, lịch sử và cài đặt vẫn nằm trong ~/Library/Application Support/Google/Chrome cho tới khi bạn xoá thư mục đó. Dấu trang đã lưu vào Tài khoản Google cũng vẫn còn."),
       ("Làm sao giữ dấu trang trước khi gỡ Chrome?", "Xuất ra file: trong Chrome, bấm Tuỳ chọn khác, Dấu trang và danh sách, Trình quản lý dấu trang, rồi Tuỳ chọn khác, Xuất dấu trang. Chrome lưu một file HTML mà trình duyệt khác nhập được."),
       ("Gỡ Chrome rồi trình cập nhật của Google có còn không?", "Còn một thời gian. Theo tài liệu của Chromium, mỗi giờ nó kiểm tra app đã bị gỡ và tự gỡ khi app cuối cùng nó cập nhật không còn. Còn app Google khác thì nó ở lại."),
       ("Chỉ dọn bộ nhớ đệm Chrome thay vì gỡ được không?", "Được. Dọn theo ứng dụng trong Tidymint tách bộ nhớ đệm trình duyệt và mô hình AI chạy tại máy khỏi đăng nhập, lịch sử, mật khẩu, phần này luôn được khoá. Trang web sẽ tải lại từ mạng khi bạn mở.")],
  sources=[("Google Chrome Help: Gỡ cài đặt Google Chrome", "https://support.google.com/chrome/answer/95319?co=GENIE.Platform%3DDesktop&amp;hl=vi"),
           ("Google Chrome Help: Nhập chế độ cài đặt và dấu trang trên Chrome (xuất dấu trang)", "https://support.google.com/chrome/answer/96816?hl=vi"),
           ("Google Chrome Help: Sử dụng dấu trang, mật khẩu và nhiều nội dung khác trên mọi thiết bị", "https://support.google.com/chrome/answer/165139?hl=vi"),
           ("Google Chrome Help: Sử dụng ứng dụng web", "https://support.google.com/chrome/answer/9658361?hl=vi"),
           ("Chrome Enterprise Help: Manage Chrome updates (Mac) (tiếng Anh)", "https://support.google.com/chrome/a/answer/7591084"),
           ("Chromium: Updater functional specification, mục Uninstallation (tiếng Anh)", "https://chromium.googlesource.com/chromium/src/+/main/docs/updater/functional_spec.md"),
           ("Apple: Xóa hoặc gỡ cài đặt ứng dụng trên máy Mac", "https://support.apple.com/vi-vn/102610"),
           ("Apple: Phím tắt trên máy Mac", "https://support.apple.com/vi-vn/102650")],
  related=[],
  more=[("Cách gỡ app trên MacBook sạch sẽ", "{HOME}xoa-ung-dung-macbook/", "Xoá app cùng cài đặt và bộ nhớ đệm nó để lại."),
        ("Xoá bộ nhớ đệm MacBook", "{HOME}xoa-bo-nho-dem-macbook/", "Bộ nhớ đệm nào xoá được, nào nên để yên."),
        ("Vì sao Mac tự đầy ổ", "{HOME}mac-tu-day-o/", "Sáu thứ âm thầm chiếm chỗ, và cách chặn từng thứ."),
        ("Cách tắt app tự mở khi khởi động MacBook", "{HOME}tat-app-tu-mo-khi-khoi-dong-mac/", "Xoá mục đăng nhập, tắt chạy nền, kiểm tra launch agent.")],
  alt="uninstall-chrome-mac",
),

dict(
  lang="en", slug="uninstall-zoom-mac", topic="apps", date="2026-12-18", read="5 min read", layout="A",
  title="How to Uninstall Zoom on Mac Completely (2026) | Tidymint",
  desc="Uninstall Zoom on Mac with its built-in uninstaller, fix it when the menu won't work, check for files left in Library and decide on the Zoom Safe keys.",
  crumb="Uninstall Zoom",
  h1="How to Uninstall Zoom on Mac",
  dek="Remove Zoom Workplace from your Mac the way Zoom recommends. How to use its built-in uninstaller, what to do when the menu won't work, and how to check for files left behind.",
  side="See what an app leaves in Library before it goes to the Trash.",
  tldr="", toc=[("zoom-menu","Use Zoom's built-in uninstaller"),("zoom-uninstaller","When the menu doesn't work"),("finder","Delete Zoom in Finder"),("tidymint","Uninstall Zoom with Tidymint"),("keychain","Remove the Zoom Safe keys"),("faq","FAQ")],
  howto=("Uninstall Zoom on Mac", ["Open the Zoom Workplace app.", "In the menu bar, click Zoom Workplace.", "Choose Uninstall Zoom Workplace.", "Click OK to confirm."]),
  body="""
<p>Your last Zoom call was months ago, or Zoom won't update and support asks you to reinstall it. Either way, you want it off your Mac, not just out of the Dock.</p>
<p class="answer"><b>The short answer:</b> open Zoom, click <b>Zoom Workplace</b> in the menu bar, choose <b>Uninstall Zoom Workplace</b> and click <b>OK</b>. Zoom removes the app and its components. Older versions call the menu <b>zoom.us</b>. Dragging Zoom to the Trash, or selecting it and pressing <kbd>⌘</kbd><kbd>Delete</kbd>, removes only the app.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>What it removes</th><th>Note</th></tr>
<tr><td>Zoom's built-in uninstaller</td><td>The app and its components</td><td>Zoom's own way</td></tr>
<tr><td>ZoomUninstaller</td><td>The same, when the menu fails</td><td>Inside the app's package</td></tr>
<tr><td>Finder</td><td>The app only</td><td>Its files stay in Library</td></tr>
<tr><td>Tidymint Uninstaller</td><td>The app and files that match it</td><td>Everything goes to the Trash first</td></tr></table></div>

<h2 id="zoom-menu">Use Zoom's built-in uninstaller</h2>
<p>Zoom has its own uninstaller in the app menu. Apple recommends an app's own uninstaller when it has one, because it also removes the parts stored elsewhere.</p>
<ol>
<li>Open the <b>Zoom Workplace</b> app.</li>
<li>In the menu bar, click <b>Zoom Workplace</b>.</li>
<li>Choose <b>Uninstall Zoom Workplace</b>.</li>
<li>Click <b>OK</b> to confirm.</li>
</ol>
<p>Zoom removes the desktop app and all its components. On older versions, click <b>zoom.us</b> in the menu bar and choose <b>Uninstall Zoom</b>.</p>
<div class="ptip"><p><b>Pro tip:</b> fixing Zoom rather than leaving it? Uninstall this way, then download the latest version from Zoom's Download Center. Skip the Zoom Safe step below, so you keep access to encrypted Zoom Mail and voicemails.</p></div>

<h2 id="zoom-uninstaller">When the menu doesn't work</h2>
<p>If Zoom won't open, or the uninstall fails, run the uninstaller that ships inside the app. Zoom gives these steps in its own troubleshooting guide.</p>
<ol>
<li>In Finder, open <b>Applications</b> and right-click <b>Zoom</b>.</li>
<li>Choose <b>Show Package Contents</b>.</li>
<li>Open <b>Contents → Frameworks</b> and double-click <b>ZoomUninstaller</b>.</li>
<li>Restart your Mac from the <b>Apple menu</b>.</li>
</ol>
<p>After the restart, download Zoom again from its Download Center if you still need it.</p>

<h2 id="finder">Delete Zoom in Finder</h2>
<p>This works for any app, but it removes only Zoom itself.</p>
<ol>
<li>Quit Zoom.</li>
<li>In Finder, click <b>Applications</b> and drag Zoom to the Trash, or select it and press <kbd>⌘</kbd><kbd>Delete</kbd>.</li>
<li>Enter an administrator password if your Mac asks.</li>
<li>Choose <b>Finder → Empty Trash</b> when you're sure.</li>
</ol>
<p>The app is gone, but files Zoom created stay in your Library folder until you remove them. Apple also notes that deleting an app doesn't cancel a subscription you bought through it.</p>

<h2 id="tidymint">Uninstall Zoom with Tidymint</h2>
<p>Tidymint shows Zoom together with the files it left in Library, so you see everything before it moves.</p>
<ol>
<li>Quit Zoom. In Tidymint, click <b>Uninstaller</b> and select Zoom.</li>
<li>Check the list. Files that match Zoom's app id are ticked; folders that only share its name are listed for you to decide.</li>
<li>Click <b>Uninstall</b>. If Zoom was installed for every user, macOS asks for an administrator password in its own window. Tidymint never sees it.</li>
</ol>
<figure class="fig-app wide"><img src="../apps.jpg" alt="The Uninstaller in Tidymint: Slack selected, with its files in Library listed before anything moves to the Trash" width="1600" height="1079" loading="lazy"><figcaption>The Uninstaller in Tidymint: Slack selected, with its files in Library listed before anything moves to the Trash.</figcaption></figure>
<p>The app and the ticked files go to the Trash, and Undo puts them back while they're still there. Already deleted Zoom? The <b>Leftovers</b> tab lists files from apps that are no longer installed; only what an app rebuilds, such as caches, is ticked. AppCleaner and Pearcleaner are free alternatives.</p>

<h2 id="keychain">Remove the Zoom Safe keys</h2>
<p>Zoom stores keys in your keychain under names that start with <b>Zoom Safe</b>. The uninstaller leaves them. Zoom warns that deleting them can stop you from decrypting end-to-end encrypted Zoom Mail emails and Zoom Phone voicemails, likely for good, unless you have a backup key. If you plan to reinstall Zoom on this Mac, Zoom suggests the standard uninstall only.</p>
<p>Only remove them if you won't use Zoom on this Mac again.</p>
<ol>
<li>Press <kbd>⌘</kbd><kbd>Space</kbd> and open <b>Keychain Access</b>.</li>
<li>Type <b>Zoom Safe</b> in the search field.</li>
<li>Select every entry that starts with Zoom Safe and delete it.</li>
</ol>
""",
  faq=[("Does dragging Zoom to the Trash uninstall it?", "It removes the app, but files Zoom created stay in your Library folder. Zoom's built-in uninstaller also removes its components, and Apple recommends an app's own uninstaller when it has one."),
       ("Why can't I find Uninstall Zoom in the menu?", "Check the menu name. Newer versions call it Zoom Workplace, with Uninstall Zoom Workplace inside. Older versions call it zoom.us, with Uninstall Zoom. If Zoom won't open, run ZoomUninstaller from inside the app's package."),
       ("Should I delete the Zoom Safe entries in Keychain Access?", "Only if you won't use Zoom on this Mac again. Zoom warns that removing them can stop you from decrypting end-to-end encrypted Zoom Mail emails and Zoom Phone voicemails, likely for good, unless you have a backup key."),
       ("Will I lose my files if I uninstall Zoom?", "No. Apple says deleting or uninstalling an app doesn't remove documents or files you created with it. Recordings and files you saved stay where they are, though you may need an app to open some of them.")],
  sources=[("Zoom Support: Uninstalling and reinstalling the Zoom application", "https://support.zoom.com/hc/en/article?id=zm_kb&amp;sysparm_article=KB0065146"),
           ("Zoom Support: Zoom error code 10004 (ZoomUninstaller on macOS)", "https://support.zoom.com/hc/en/article?id=zm_kb&amp;sysparm_article=KB0069590"),
           ("Apple: Delete or uninstall apps on Mac", "https://support.apple.com/en-us/102610"),
           ("Apple: Mac keyboard shortcuts", "https://support.apple.com/en-us/102650"),
           ("Apple: What is Keychain Access on Mac?", "https://support.apple.com/guide/keychain-access/kyca1083/mac")],
  related=[],
  more=[("How to uninstall apps on Mac completely", "{HOME}uninstall-apps-mac/", "Delete an app and the settings and caches it leaves behind."),
        ("How to stop apps opening at startup on Mac", "{HOME}stop-apps-opening-at-startup-mac/", "Remove login items, background activity and launch agents."),
        ("How to clear cache on Mac", "{HOME}clear-cache-mac/", "What is safe to delete in your caches, and what to leave alone."),
        ("How to free up space on Mac", "{HOME}free-up-space-mac/", "Ten safe ways to get space back, biggest wins first.")],
  alt="go-zoom-tren-mac",
),

dict(
  lang="vi", slug="go-zoom-tren-mac", topic="apps", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách gỡ Zoom trên Mac, không sót file (2026) | Tidymint",
  desc="Gỡ Zoom trên Mac bằng trình gỡ có sẵn trong app, cách xử lý khi menu không chạy, kiểm tra file còn sót trong Thư viện và có nên xoá khoá Zoom Safe.",
  crumb="Gỡ Zoom",
  h1="Cách gỡ Zoom trên Mac",
  dek="Gỡ Zoom Workplace khỏi Mac theo đúng cách Zoom hướng dẫn. Cách dùng trình gỡ có sẵn trong app, xử lý khi menu không chạy, và kiểm tra file còn sót lại.",
  side="Xem app để lại gì trong Thư viện trước khi chuyển vào Thùng rác.",
  tldr="", toc=[("menu-zoom","Dùng trình gỡ có sẵn của Zoom"),("zoomuninstaller","Khi menu không chạy"),("finder","Xoá Zoom bằng Finder"),("tidymint","Gỡ Zoom bằng Tidymint"),("chuoi-khoa","Xoá khoá Zoom Safe"),("faq","Câu hỏi thường gặp")],
  howto=("Gỡ Zoom trên Mac", ["Mở app Zoom Workplace.", "Trên menu bar, bấm Zoom Workplace.", "Chọn Uninstall Zoom Workplace.", "Bấm OK để xác nhận."]),
  body="""
<p>Cuộc gọi Zoom cuối cùng đã cách đây mấy tháng, hoặc Zoom không cập nhật được và bộ phận hỗ trợ bảo bạn cài lại. Dù vì lý do nào, bạn muốn gỡ hẳn Zoom khỏi máy, không chỉ bỏ khỏi Dock.</p>
<p class="answer"><b>Trả lời ngắn:</b> mở Zoom, bấm <b>Zoom Workplace</b> trên menu bar, chọn <b>Uninstall Zoom Workplace</b> rồi bấm <b>OK</b>. Zoom gỡ app cùng các thành phần đi kèm. Bản cũ đặt tên menu là <b>zoom.us</b>. Kéo Zoom vào Thùng rác, hay chọn app rồi nhấn <kbd>⌘</kbd><kbd>Delete</kbd>, chỉ xoá mỗi app.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Xoá được gì</th><th>Ghi chú</th></tr>
<tr><td>Trình gỡ có sẵn của Zoom</td><td>App và các thành phần đi kèm</td><td>Cách của Zoom</td></tr>
<tr><td>ZoomUninstaller</td><td>Như trên, khi menu không chạy</td><td>Nằm trong gói app</td></tr>
<tr><td>Finder</td><td>Chỉ app</td><td>File của app còn lại trong Thư viện</td></tr>
<tr><td>Gỡ app của Tidymint</td><td>App và file khớp với app</td><td>Mọi thứ luôn vào Thùng rác trước</td></tr></table></div>

<h2 id="menu-zoom">Dùng trình gỡ có sẵn của Zoom</h2>
<p>Zoom có sẵn trình gỡ ngay trong menu của app. Apple khuyên dùng trình gỡ riêng của app nếu có, vì nó gỡ cả những phần nằm ở nơi khác. Tên mục dưới đây theo giao diện tiếng Anh của Zoom.</p>
<ol>
<li>Mở app <b>Zoom Workplace</b>.</li>
<li>Trên menu bar, bấm <b>Zoom Workplace</b>.</li>
<li>Chọn <b>Uninstall Zoom Workplace</b>.</li>
<li>Bấm <b>OK</b> để xác nhận.</li>
</ol>
<p>Zoom gỡ app và mọi thành phần đi kèm. Với bản cũ, bấm <b>zoom.us</b> trên menu bar rồi chọn <b>Uninstall Zoom</b>.</p>
<div class="ptip"><p><b>Mẹo:</b> gỡ để sửa lỗi chứ không bỏ hẳn Zoom? Gỡ theo cách này, rồi tải bản mới nhất từ Trung tâm tải xuống của Zoom. Bỏ qua bước xoá khoá Zoom Safe bên dưới, để vẫn đọc được thư Zoom Mail và thư thoại đã mã hoá.</p></div>

<h2 id="zoomuninstaller">Khi menu không chạy</h2>
<p>Zoom không mở được, hoặc gỡ không thành công, thì chạy trình gỡ nằm sẵn trong app. Zoom ghi các bước này trong bài hướng dẫn xử lý lỗi của hãng.</p>
<ol>
<li>Trong Finder, mở <b>Ứng dụng</b>, nhấp chuột phải vào <b>Zoom</b>.</li>
<li>Chọn <b>Hiển thị nội dung gói</b> (Show Package Contents).</li>
<li>Mở <b>Contents → Frameworks</b>, bấm đúp vào <b>ZoomUninstaller</b>.</li>
<li>Khởi động lại máy từ <b>menu Apple</b>.</li>
</ol>
<p>Khởi động lại xong, nếu vẫn cần Zoom thì tải lại từ Trung tâm tải xuống của Zoom.</p>

<h2 id="finder">Xoá Zoom bằng Finder</h2>
<p>Cách này dùng được cho mọi app, nhưng chỉ xoá mỗi app Zoom.</p>
<ol>
<li>Thoát Zoom.</li>
<li>Trong Finder, bấm <b>Ứng dụng</b>, kéo Zoom vào Thùng rác, hoặc chọn app rồi nhấn <kbd>⌘</kbd><kbd>Delete</kbd>.</li>
<li>Nhập mật khẩu quản trị nếu máy hỏi.</li>
<li>Chọn <b>Finder → Dọn sạch Thùng rác</b> khi đã chắc chắn.</li>
</ol>
<p>App đã xoá, nhưng file Zoom tạo ra vẫn nằm trong thư mục Thư viện cho tới khi bạn tự dọn. Apple cũng lưu ý: xoá app không huỷ gói thuê bao bạn đã mua qua app.</p>

<h2 id="tidymint">Gỡ Zoom bằng Tidymint</h2>
<p>Tidymint hiện Zoom cùng các file app để lại trong Thư viện, nên bạn thấy hết trước khi chuyển đi.</p>
<ol>
<li>Thoát Zoom. Trong Tidymint, bấm <b>Gỡ app</b> rồi chọn Zoom.</li>
<li>Xem danh sách. File khớp đúng mã app của Zoom được chọn sẵn; thư mục chỉ trùng tên thì để bạn tự quyết.</li>
<li>Bấm nút <b>Gỡ app</b>. Nếu Zoom được cài cho mọi tài khoản, macOS hỏi mật khẩu quản trị trong hộp thoại của macOS. Tidymint không thấy mật khẩu của bạn.</li>
</ol>
<figure class="fig-app wide"><img src="../apps.jpg" alt="Trang Gỡ app của Tidymint: Zalo đang được chọn, các file của app trong Thư viện hiện ra trước khi chuyển vào Thùng rác" width="1600" height="1079" loading="lazy"><figcaption>Trang Gỡ app của Tidymint: Zalo đang được chọn, các file của app trong Thư viện hiện ra trước khi chuyển vào Thùng rác.</figcaption></figure>
<p>App và các file đã chọn luôn vào Thùng rác trước, còn trong Thùng rác thì bấm Hoàn tác là về chỗ cũ. Đã xoá Zoom từ trước? Tab <b>File sót</b> liệt kê file của các app không còn trên máy; chỉ những thứ app tự tạo lại được, như bộ nhớ đệm, mới được chọn sẵn. AppCleaner và Pearcleaner là hai lựa chọn miễn phí khác.</p>

<h2 id="chuoi-khoa">Xoá khoá Zoom Safe</h2>
<p>Zoom lưu khoá trong chuỗi khoá của bạn, tên bắt đầu bằng <b>Zoom Safe</b>. Trình gỡ không xoá các khoá này. Zoom cảnh báo: xoá đi thì có thể không giải mã được thư Zoom Mail và thư thoại Zoom Phone mã hoá đầu cuối, nhiều khả năng không lấy lại được, trừ khi bạn có khoá dự phòng. Nếu định cài lại Zoom trên máy này, Zoom khuyên chỉ gỡ theo cách thường.</p>
<p>Chỉ xoá khi bạn sẽ không dùng Zoom trên máy này nữa.</p>
<ol>
<li>Nhấn <kbd>⌘</kbd><kbd>Space</kbd>, mở <b>Truy cập chuỗi khóa</b>.</li>
<li>Gõ <b>Zoom Safe</b> vào ô tìm kiếm.</li>
<li>Chọn mọi mục bắt đầu bằng Zoom Safe rồi xoá.</li>
</ol>
""",
  faq=[("Kéo Zoom vào Thùng rác đã gỡ hết chưa?", "Chưa. Cách này chỉ xoá app, file Zoom tạo ra vẫn nằm trong thư mục Thư viện. Trình gỡ có sẵn của Zoom gỡ cả các thành phần đi kèm, và Apple cũng khuyên dùng trình gỡ riêng của app nếu có."),
       ("Sao không thấy mục Uninstall Zoom trong menu?", "Xem lại tên menu. Bản mới gọi là Zoom Workplace, bên trong có Uninstall Zoom Workplace. Bản cũ gọi là zoom.us, bên trong có Uninstall Zoom. Zoom không mở được thì chạy ZoomUninstaller nằm trong gói app."),
       ("Có nên xoá các mục Zoom Safe trong Truy cập chuỗi khóa?", "Chỉ khi không dùng Zoom trên máy này nữa. Zoom cảnh báo xoá đi có thể không giải mã được thư Zoom Mail và thư thoại Zoom Phone mã hoá đầu cuối, nhiều khả năng không lấy lại được, trừ khi có khoá dự phòng."),
       ("Gỡ Zoom có mất file của tôi không?", "Không. Apple cho biết xoá hay gỡ app không xoá tài liệu và file bạn tạo bằng app đó. Bản ghi và file bạn đã lưu vẫn nằm nguyên chỗ cũ, dù một số file có thể cần app để mở.")],
  sources=[("Zoom Support: Uninstalling and reinstalling the Zoom application (tiếng Anh)", "https://support.zoom.com/hc/en/article?id=zm_kb&amp;sysparm_article=KB0065146"),
           ("Zoom Support: Zoom error code 10004, ZoomUninstaller trên macOS (tiếng Anh)", "https://support.zoom.com/hc/en/article?id=zm_kb&amp;sysparm_article=KB0069590"),
           ("Apple: Xóa hoặc gỡ cài đặt ứng dụng trên máy Mac", "https://support.apple.com/vi-vn/102610"),
           ("Apple: Phím tắt trên máy Mac", "https://support.apple.com/vi-vn/102650"),
           ("Apple: Truy cập chuỗi khóa trên máy Mac là gì?", "https://support.apple.com/vi-vn/guide/keychain-access/kyca1083/mac")],
  related=[],
  more=[("Cách gỡ app trên MacBook sạch sẽ", "{HOME}xoa-ung-dung-macbook/", "Xoá app cùng cài đặt và bộ nhớ đệm nó để lại."),
        ("Cách tắt app tự mở khi khởi động MacBook", "{HOME}tat-app-tu-mo-khi-khoi-dong-mac/", "Xoá mục đăng nhập, tắt chạy nền, kiểm tra launch agent."),
        ("Xoá bộ nhớ đệm MacBook", "{HOME}xoa-bo-nho-dem-macbook/", "Bộ nhớ đệm nào xoá được, nào nên để yên."),
        ("10 cách giải phóng dung lượng MacBook an toàn", "{HOME}giai-phong-dung-luong-macbook/", "Mười cách lấy lại dung lượng, việc lớn làm trước.")],
  alt="uninstall-zoom-mac",
),
])

# Wave 3 (drafted in a parallel session): optimize storage, purgeable space (EN, VI), 18/12/2026
GUIDES.extend([{'lang': 'en',
  'slug': 'optimize-storage-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '6 min read',
  'layout': 'A',
  'title': 'How to Optimize Storage on Mac: What to Turn On | Tidymint',
  'desc': 'Optimize storage on Mac: what Store in iCloud, Optimize Storage and Empty Trash automatically do, what each one costs you, and which ones to turn on.',
  'crumb': 'Optimize storage',
  'h1': 'How to Optimize Storage on Mac',
  'dek': 'Storage settings offer three recommendations: Store in iCloud, Optimize Storage and Empty Trash automatically. Here is what each one moves or deletes, what you give up, and which to turn '
         'on.',
  'side': 'Clean caches and logs. Everything goes to the Trash first.',
  'tldr': '',
  'toc': [('open', 'Find the recommendations'),
          ('icloud', 'Store in iCloud'),
          ('optimize', 'Optimize Storage'),
          ('trash', 'Empty Trash automatically'),
          ('choose', 'Which ones to turn on'),
          ('tidymint', 'Clean what they skip with Tidymint'),
          ('faq', 'FAQ')],
  'howto': ('Optimize storage on Mac',
            ['Choose Apple menu, System Settings, then click General.',
             'Click Storage.',
             'Read each recommendation: Store in iCloud, Optimize Storage, Empty Trash automatically.',
             'Turn on the ones that fit how you use your Mac.']),
  'body': '\n'
          '<p>Your Mac says the disk is almost full, and Storage settings shows a few recommendations with buttons next to them. Before you click one, it helps to know what it moves, what it '
          'deletes, and what stays.</p>\n'
          '<p class="answer"><b>The short answer:</b> open <b>System Settings → General → Storage</b>. <b>Store in iCloud</b> keeps older files in iCloud and downloads them when you open them. '
          "<b>Optimize Storage</b> removes Apple TV movies and shows you've watched. <b>Empty Trash automatically</b> erases Trash items after 30 days, for good. To change that later, press "
          '<kbd>⌘</kbd> <kbd>,</kbd> in Finder.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Recommendation</th><th>What it does</th><th>What you give up</th></tr>\n'
          '<tr><td>Store in iCloud</td><td>Older files live in iCloud, recent ones stay on your Mac</td><td>Uses your iCloud storage plan</td></tr>\n'
          '<tr><td>Optimize Storage</td><td>Removes watched Apple TV titles, keeps only recent email attachments</td><td>Download them again to watch or open</td></tr>\n'
          '<tr><td>Empty Trash automatically</td><td>Erases items in the Trash after 30 days</td><td>No way back once they are erased</td></tr>\n'
          '<tr><td>Clean Now in Tidymint</td><td>Caches, logs, old downloads you choose</td><td>Little: undo works while items are in the Trash</td></tr></table></div>\n'
          '\n'
          '<h2 id="open">Find the recommendations</h2>\n'
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings</b>, then click <b>General</b> in the sidebar. You may need to scroll down.</li>\n'
          '<li>Click <b>Storage</b>.</li>\n'
          '<li>Read the list of recommendations under the storage bar chart.</li>\n'
          '</ol>\n'
          '<p>The bar chart shows used and available storage by app and file type. If your disk is partitioned, the recommendations apply only to the partition with your home folder.</p>\n'
          '\n'
          '<h2 id="icloud">Store in iCloud: older files live in iCloud</h2>\n'
          "<p>Good for you if your iCloud plan has room and you're usually online. It moves your Desktop and Documents folders to iCloud Drive, photos and videos to iCloud Photos, and messages to "
          'iCloud.</p>\n'
          '<p>When space is needed, your Mac keeps only recently opened files on disk. Older files stay in iCloud, and you download the original when you need it. The cost: everything counts against '
          'your iCloud storage plan, so a full plan means buying more.</p>\n'
          '<h3>Keep a folder on your Mac anyway</h3>\n'
          '<ol>\n'
          '<li>In Finder, click <b>iCloud Drive</b> in the sidebar.</li>\n'
          '<li>Control-click the file or folder, then choose <b>Keep Downloaded</b>.</li>\n'
          '</ol>\n'
          '<p>To get a file back right away, Control-click it and choose <b>Download Now</b>. To turn the whole thing off later, Apple points to the iCloud pane of Apple Account settings, Photos '
          'settings and Messages settings.</p>\n'
          '<h3>Photos only</h3>\n'
          '<p>In Photos, choose <b>Photos → Settings</b>, click <b>iCloud</b>, then select <b>Optimize Mac Storage</b>. Your Mac keeps smaller versions, and the full-size originals stay in iCloud. '
          'To bring them back, select <b>Download Originals to this Mac</b>.</p>\n'
          '\n'
          '<h2 id="optimize">Optimize Storage: watched movies and old attachments</h2>\n'
          "<p>Good for you if you buy movies and shows in the Apple TV app, or keep years of email in Mail. It removes Apple TV movies and TV shows you've already watched. When space is needed, it "
          'also keeps only recent email attachments on this Mac.</p>\n'
          "<p>Purchases from the TV app can be downloaded again. You change these choices later in the Apple TV app's Files settings and in Mail's Account Information settings.</p>\n"
          '\n'
          '<h2 id="trash">Empty Trash automatically: 30 days, then gone</h2>\n'
          '<p>Good for you if you rarely pull anything back out of the Trash. Items that have been in the Trash for more than 30 days are erased on their own.</p>\n'
          '<p>Apple is clear that items removed this way are permanently deleted. To check or turn it off:</p>\n'
          '<ol>\n'
          '<li>In Finder, choose <b>Finder → Settings</b>, or press <kbd>⌘</kbd> <kbd>,</kbd>.</li>\n'
          '<li>Click <b>Advanced</b>.</li>\n'
          '<li>Select or deselect <b>Remove items from the Trash after 30 days</b>.</li>\n'
          '</ol>\n'
          '<p>Items you move to the Trash from iCloud Drive are emptied after 30 days whatever this setting says.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> turn this on only if you have a Time Machine backup or another copy of your files. That is how Apple suggests getting back something that was erased '
          'from the Trash.</p></div>\n'
          '\n'
          '<h2 id="choose">Which ones to turn on</h2>\n'
          '<ul>\n'
          '<li><b>Store in iCloud:</b> yes if your iCloud plan has spare room and you work online. Skip it if you often work offline with older files.</li>\n'
          '<li><b>Optimize Storage:</b> yes if you watch in the Apple TV app or get large attachments in Mail. If you use neither app, it has little to remove.</li>\n'
          '<li><b>Empty Trash automatically:</b> yes if you keep backups. Leave it off if the Trash is your safety net.</li>\n'
          '</ul>\n'
          '<p>Even with all three off, macOS clears caches and logs that are safe to delete when space is needed: temporary database files, interrupted downloads, staged macOS and app updates, '
          'Safari website data and more.</p>\n'
          '\n'
          '<h2 id="tidymint">Clean what they skip with Tidymint</h2>\n'
          "<p>Clean Now in Tidymint shows caches, logs and old downloads in one place, with a line on what each one is. It's free to clean.</p>\n"
          '<ol>\n'
          '<li>In Tidymint, click <b>Clean Now</b>.</li>\n'
          '<li>Check the cards. Items marked <b>Safe</b> are ticked; <b>Old Downloads (14+ days)</b> and <b>Project Drafts</b> wait for you to choose.</li>\n'
          '<li>Click <b>Review</b> on any card to see each item, then click <b>Clean</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../smart.jpg" alt="Clean Now in Tidymint: safe items are ticked, old downloads wait for you to choose." width="1600" height="1079" '
          'loading="lazy"><figcaption>Clean Now in Tidymint: safe items are ticked, old downloads wait for you to choose.</figcaption></figure>\n'
          '<p>Everything goes to the Trash first, and Undo puts the last clean back while the items are still there. Using iCloud Drive? <b>Advanced → Cloud</b> shows how much of it is stored on '
          'this Mac, and <b>Remove Download</b> frees the local copy while the file stays in iCloud. For more ideas, see <a href="{HOME}free-up-space-mac/">10 safe ways to free up space</a>.</p>\n',
  'faq': [('Should I turn on Optimize Storage on Mac?',
           "Turn it on if you watch movies in the Apple TV app or get large attachments in Mail. It removes titles you've watched and keeps only recent attachments when space is needed. You can "
           'download both again.'),
          ('What happens when I click Store in iCloud?',
           'Your Desktop and Documents folders move to iCloud Drive, and photos and messages go to iCloud. When space is needed, only recently opened files stay on your Mac. It uses your iCloud '
           'storage plan.'),
          ('Does Empty Trash automatically delete files for good?',
           "Yes. Items in the Trash for more than 30 days are erased and can't be brought back from the Trash. Turn it off in Finder, Settings, Advanced, by deselecting Remove items from the Trash "
           'after 30 days.'),
          ('Where is Optimize Storage on a Mac?',
           'Choose Apple menu, System Settings, then General and Storage. The recommendations sit under the storage bar chart. On macOS versions before Ventura, open About This Mac and click Storage '
           'instead.')],
  'sources': [('Apple: Optimize storage space on your Mac', 'https://support.apple.com/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Change Storage settings on Mac', 'https://support.apple.com/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Store files in iCloud Drive on Mac', 'https://support.apple.com/guide/mac-help/mchl1a02d711/mac'),
              ('Apple: Optimize storage in Photos on Mac', 'https://support.apple.com/guide/photos/phta9b4673b4/mac'),
              ('Apple: Delete files and folders on Mac', 'https://support.apple.com/guide/mac-help/mchlp1093/mac'),
              ('Apple: Free up storage space on your Mac', 'https://support.apple.com/102624'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/102650')],
  'related': [],
  'more': [('How to free up space on Mac: 10 safe ways', '{HOME}free-up-space-mac/', 'Caches, downloads, large and duplicate files, old apps.'),
           ('How to find large files on Mac', '{HOME}find-large-files-mac/', 'See which files and folders take the most space.'),
           ('What is purgeable space on Mac?', '{HOME}purgeable-space-mac/', 'Space macOS can free on its own, and why numbers differ.'),
           ('How to clear System Data on Mac, safely', '{HOME}clear-system-data-mac/', 'What it contains, and 7 safe ways to shrink it.')],
  'alt': 'toi-uu-dung-luong-mac'},
 {'lang': 'vi',
  'slug': 'toi-uu-dung-luong-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '6 phút đọc',
  'layout': 'A',
  'title': 'Tối ưu hóa dung lượng Mac: nên bật mục nào (2026) | Tidymint',
  'desc': 'Tối ưu hóa dung lượng trên Mac: Lưu trữ vào iCloud, Tối ưu hóa Dung lượng, Tự động dọn sạch Thùng rác làm gì, mất gì khi bật, và nên bật mục nào.',
  'crumb': 'Tối ưu hóa dung lượng',
  'h1': 'Tối ưu hóa dung lượng trên Mac: nên bật mục nào',
  'dek': 'Cài đặt Dung lượng có ba đề xuất: Lưu trữ vào iCloud, Tối ưu hóa Dung lượng, Tự động dọn sạch Thùng rác. Mỗi mục chuyển hay xoá gì, bạn mất gì, nên bật mục nào.',
  'side': 'Dọn bộ nhớ đệm, nhật ký. Mọi thứ luôn vào Thùng rác trước.',
  'tldr': '',
  'toc': [('mo', 'Tìm các đề xuất'),
          ('icloud', 'Lưu trữ vào iCloud'),
          ('toi-uu', 'Tối ưu hóa Dung lượng'),
          ('thung-rac', 'Tự động dọn sạch Thùng rác'),
          ('chon', 'Nên bật mục nào'),
          ('tidymint', 'Dọn phần còn lại bằng Tidymint'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Tối ưu hóa dung lượng trên Mac',
            ['Chọn menu Apple, Cài đặt hệ thống, rồi bấm Cài đặt chung.',
             'Bấm Dung lượng.',
             'Đọc từng đề xuất: Lưu trữ vào iCloud, Tối ưu hóa Dung lượng, Tự động dọn sạch Thùng rác.',
             'Bật mục hợp với cách bạn dùng máy.']),
  'body': '\n'
          '<p>Mac báo ổ gần đầy, và cài đặt Dung lượng hiện vài đề xuất kèm nút bấm. Trước khi bấm, nên biết mỗi mục sẽ chuyển gì đi, xoá gì, và giữ lại gì.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> mở <b>Cài đặt hệ thống → Cài đặt chung → Dung lượng</b>. <b>Lưu trữ vào iCloud</b> để tệp cũ trên iCloud, mở tới đâu tải về tới đó. <b>Tối ưu hóa '
          'Dung lượng</b> xoá phim Apple TV đã xem. <b>Tự động dọn sạch Thùng rác</b> xoá hẳn mục trong Thùng rác sau 30 ngày; đổi lại bằng <kbd>⌘</kbd> <kbd>,</kbd> trong Finder.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Đề xuất</th><th>Làm gì</th><th>Bạn mất gì</th></tr>\n'
          '<tr><td>Lưu trữ vào iCloud</td><td>Tệp cũ nằm trên iCloud, tệp mới mở vẫn ở trên máy</td><td>Tốn dung lượng gói iCloud</td></tr>\n'
          '<tr><td>Tối ưu hóa Dung lượng</td><td>Xoá phim Apple TV đã xem, chỉ giữ tệp đính kèm email gần đây</td><td>Muốn xem, mở lại thì tải về</td></tr>\n'
          '<tr><td>Tự động dọn sạch Thùng rác</td><td>Xoá mục nằm trong Thùng rác quá 30 ngày</td><td>Đã xoá là không lấy lại được</td></tr>\n'
          '<tr><td>Dọn ngay trong Tidymint</td><td>Bộ nhớ đệm, nhật ký, Downloads cũ do bạn chọn</td><td>Lấy lại được khi còn trong Thùng rác</td></tr></table></div>\n'
          '\n'
          '<h2 id="mo">Tìm các đề xuất</h2>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, bấm <b>Cài đặt chung</b> ở thanh bên. Có thể bạn phải cuộn xuống.</li>\n'
          '<li>Bấm <b>Dung lượng</b>.</li>\n'
          '<li>Đọc danh sách đề xuất bên dưới biểu đồ thanh Dung lượng.</li>\n'
          '</ol>\n'
          '<p>Biểu đồ cho thấy dung lượng đã dùng và còn khả dụng, chia theo app và loại tệp. Nếu ổ đĩa có phân vùng, các đề xuất chỉ áp cho phân vùng chứa thư mục chính của bạn.</p>\n'
          '\n'
          '<h2 id="icloud">Lưu trữ vào iCloud: tệp cũ nằm trên iCloud</h2>\n'
          '<p>Hợp với bạn nếu gói iCloud còn chỗ và máy thường có mạng. Mục này chuyển thư mục Màn hình nền và Tài liệu lên iCloud Drive, ảnh và video lên Ảnh iCloud, tin nhắn lên iCloud.</p>\n'
          '<p>Khi cần dung lượng, máy chỉ giữ những tệp mới mở gần đây. Tệp cũ nằm trên iCloud, cần thì tải bản gốc về. Cái giá: mọi thứ tính vào gói dung lượng iCloud, gói đầy thì phải mua '
          'thêm.</p>\n'
          '<h3>Giữ một thư mục luôn ở trên máy</h3>\n'
          '<ol>\n'
          '<li>Trong Finder, bấm <b>iCloud Drive</b> ở thanh bên.</li>\n'
          '<li>Giữ Control khi bấm vào tệp hay thư mục, chọn <b>Giữ các mục đã tải về</b>.</li>\n'
          '</ol>\n'
          '<p>Cần tệp ngay, giữ Control khi bấm rồi chọn <b>Tải về bây giờ</b>. Muốn tắt hẳn, Apple chỉ tới khung iCloud của cài đặt Tài khoản Apple, cài đặt Ảnh và cài đặt Tin nhắn.</p>\n'
          '<h3>Chỉ riêng Ảnh</h3>\n'
          '<p>Trong app Ảnh, chọn <b>Ảnh → Cài đặt</b>, bấm <b>iCloud</b>, rồi chọn <b>Tối ưu hóa dung lượng máy Mac</b>. Máy giữ bản nhỏ hơn, ảnh gốc kích cỡ đầy đủ nằm trên iCloud. Muốn lấy lại '
          'bản gốc, chọn <b>Tải bản gốc về máy Mac này</b>.</p>\n'
          '\n'
          '<h2 id="toi-uu">Tối ưu hóa Dung lượng: phim đã xem và tệp đính kèm cũ</h2>\n'
          '<p>Hợp với bạn nếu hay mua phim, chương trình trong app Apple TV, hoặc giữ email nhiều năm trong Mail. Mục này xoá phim và chương trình TV bạn đã xem. Khi cần dung lượng, máy cũng chỉ giữ '
          'tệp đính kèm email gần đây.</p>\n'
          '<p>Phim đã mua trong app TV tải về lại được. Muốn đổi lựa chọn, vào cài đặt Tệp trong app Apple TV và cài đặt Thông tin tài khoản trong Mail.</p>\n'
          '\n'
          '<h2 id="thung-rac">Tự động dọn sạch Thùng rác: 30 ngày rồi mất hẳn</h2>\n'
          '<p>Hợp với bạn nếu hiếm khi lấy gì ra khỏi Thùng rác. Mục nằm trong Thùng rác quá 30 ngày sẽ tự bị xoá.</p>\n'
          '<p>Apple ghi rõ: mục bị xoá tự động khỏi Thùng rác là xoá vĩnh viễn. Muốn xem lại hay tắt:</p>\n'
          '<ol>\n'
          '<li>Trong Finder, chọn <b>Finder → Cài đặt</b>, hoặc nhấn <kbd>⌘</kbd> <kbd>,</kbd>.</li>\n'
          '<li>Bấm <b>Nâng cao</b>.</li>\n'
          '<li>Chọn hoặc bỏ chọn <b>Xóa các mục khỏi Thùng rác sau 30 ngày</b>.</li>\n'
          '</ol>\n'
          '<p>Mục bạn chuyển vào Thùng rác từ iCloud Drive luôn bị dọn sau 30 ngày, dù cài đặt này bật hay tắt.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> chỉ bật mục này khi đã có bản sao lưu Time Machine hoặc một bản sao khác. Đó là cách Apple gợi ý để lấy lại thứ đã bị xoá khỏi Thùng rác.</p></div>\n'
          '\n'
          '<h2 id="chon">Nên bật mục nào</h2>\n'
          '<ul>\n'
          '<li><b>Lưu trữ vào iCloud:</b> bật nếu gói iCloud còn dư và bạn hay làm việc có mạng. Bỏ qua nếu bạn hay mở tệp cũ lúc không có mạng.</li>\n'
          '<li><b>Tối ưu hóa Dung lượng:</b> bật nếu bạn xem phim trong app Apple TV hoặc nhận tệp đính kèm lớn qua Mail. Không dùng hai app này thì mục này gần như không có gì để xoá.</li>\n'
          '<li><b>Tự động dọn sạch Thùng rác:</b> bật nếu bạn có sao lưu. Để tắt nếu Thùng rác là chỗ bạn dựa vào khi lỡ tay.</li>\n'
          '</ul>\n'
          '<p>Kể cả khi tắt cả ba, macOS vẫn tự xoá bộ nhớ đệm và nhật ký xoá được khi cần dung lượng: tệp cơ sở dữ liệu tạm, bản tải về bị gián đoạn, bản cập nhật macOS và app đã tải sẵn, dữ liệu '
          'trang web Safari.</p>\n'
          '\n'
          '<h2 id="tidymint">Dọn phần còn lại bằng Tidymint</h2>\n'
          '<p>Trang Dọn ngay của Tidymint gom bộ nhớ đệm, nhật ký và Downloads cũ vào một chỗ, mỗi mục có một dòng nói rõ là gì. Dọn dẹp miễn phí.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, bấm <b>Dọn ngay</b>.</li>\n'
          '<li>Xem các thẻ. Mục gắn nhãn <b>An toàn</b> đã được tick sẵn; <b>Downloads cũ hơn 14 ngày</b> và <b>Nháp trong thư mục dự án</b> thì bạn tự chọn.</li>\n'
          '<li>Bấm <b>Xem</b> ở thẻ bất kỳ để xem từng mục, rồi bấm <b>Dọn</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../smart.jpg" alt="Dọn ngay trong Tidymint: mục an toàn được tick sẵn, Downloads cũ chờ bạn tự chọn." width="1600" height="1079" '
          'loading="lazy"><figcaption>Dọn ngay trong Tidymint: mục an toàn được tick sẵn, Downloads cũ chờ bạn tự chọn.</figcaption></figure>\n'
          '<p>Mọi thứ luôn vào Thùng rác trước, và Hoàn tác trả lần dọn gần nhất về chỗ cũ khi các mục còn trong Thùng rác. Dùng iCloud Drive? <b>Nâng cao → Đám mây</b> cho biết iCloud đang chiếm '
          'bao nhiêu trên máy, và <b>Xoá bản trên máy</b> trả lại chỗ trống mà tệp vẫn còn trên iCloud. Muốn dọn cả máy theo thứ tự, xem <a href="{HOME}giai-phong-dung-luong-macbook/">10 cách giải '
          'phóng dung lượng MacBook</a>.</p>\n',
  'faq': [('Có nên bật Tối ưu hóa Dung lượng trên Mac không?',
           'Nên bật nếu bạn xem phim trong app Apple TV hoặc nhận tệp đính kèm lớn qua Mail. Mục này xoá phim đã xem và chỉ giữ tệp đính kèm gần đây khi cần dung lượng. Cả hai đều tải về lại được.'),
          ('Bấm Lưu trữ vào iCloud thì chuyện gì xảy ra?',
           'Thư mục Màn hình nền và Tài liệu chuyển lên iCloud Drive, ảnh và tin nhắn lên iCloud. Khi cần dung lượng, máy chỉ giữ tệp mới mở gần đây. Mọi thứ tính vào gói dung lượng iCloud của bạn.'),
          ('Tự động dọn sạch Thùng rác có xoá hẳn file không?',
           'Có. Mục nằm trong Thùng rác quá 30 ngày bị xoá vĩnh viễn, không lấy lại từ Thùng rác được. Muốn tắt, mở Finder, Cài đặt, Nâng cao, bỏ chọn Xóa các mục khỏi Thùng rác sau 30 ngày.'),
          ('Tối ưu hóa dung lượng trên Mac nằm ở đâu?',
           'Chọn menu Apple, Cài đặt hệ thống, rồi Cài đặt chung và Dung lượng. Các đề xuất nằm dưới biểu đồ thanh Dung lượng. Với macOS trước Ventura, mở Giới thiệu về máy Mac này rồi bấm Dung '
           'lượng.')],
  'sources': [('Apple: Tối ưu hóa dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Thay đổi cài đặt Dung lượng trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Lưu trữ tệp trong iCloud Drive trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl1a02d711/mac'),
              ('Apple: Tối ưu hóa dung lượng trong Ảnh trên máy Mac', 'https://support.apple.com/vi-vn/guide/photos/phta9b4673b4/mac'),
              ('Apple: Xóa tệp và thư mục trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp1093/mac'),
              ('Apple: Giải phóng dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/102624'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650')],
  'related': [],
  'more': [('10 cách giải phóng dung lượng MacBook', '{HOME}giai-phong-dung-luong-macbook/', 'Bộ nhớ đệm, file tải về, file lớn, file trùng, app cũ.'),
           ('Cách tìm file lớn trên Mac', '{HOME}tim-file-lon-tren-mac/', 'Xem file và thư mục nào chiếm nhiều chỗ nhất.'),
           ('Dung lượng có thể thanh lọc trên Mac là gì?', '{HOME}dung-luong-co-the-xoa-mac/', 'Phần macOS tự giải phóng được, và vì sao số liệu lệch nhau.'),
           ('Dữ liệu hệ thống trên Mac là gì', '{HOME}du-lieu-he-thong-mac/', 'Bên trong có gì, và 7 cách dọn an toàn.')],
  'alt': 'optimize-storage-mac'},
 {'lang': 'en',
  'slug': 'purgeable-space-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'What Is Purgeable Space on Mac and How to See It | Tidymint',
  'desc': 'Purgeable space on Mac is room macOS frees when needed. See it in Disk Utility, learn why free and available differ, and when you need to do anything.',
  'crumb': 'Purgeable space',
  'h1': 'What Is Purgeable Space on Mac?',
  'dek': "Purgeable space is storage macOS can free up on its own when it needs room. See where to find it, why your Mac shows two different free numbers, and when it's worth doing anything.",
  'side': 'See how much macOS can free on its own, before you clean.',
  'tldr': '',
  'toc': [('what', 'What Apple counts as purgeable'),
          ('see', 'See it in Disk Utility'),
          ('numbers', 'Why the free space numbers differ'),
          ('when', 'When to do something'),
          ('tidymint', 'See it in Tidymint'),
          ('faq', 'FAQ')],
  'howto': ('See purgeable space on Mac',
            ['Press Command-Space, type Disk Utility and open it.', 'Select your startup volume in the sidebar.', 'Click the Info button in the toolbar.', 'Compare Available, Purgeable and Free.']),
  'body': '\n'
          '<p>Your Mac lists part of its available space as purgeable, and you\'re not sure whether that space is really yours. A full disk warning while "available" looks fine makes it more '
          'confusing.</p>\n'
          '<p class="answer"><b>The short answer:</b> purgeable space is space macOS can free up when needed by removing files. Apple counts it as available, and you can\'t remove those files by '
          'hand: macOS removes them as space is required. To see it, press <kbd>⌘</kbd> <kbd>Space</kbd>, open <b>Disk Utility</b>, select your volume and click the <b>Info</b> button.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Where to look</th><th>What it shows</th><th>Note</th></tr>\n'
          '<tr><td>Disk Utility → Info</td><td>Used, Purgeable and Free for a volume</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Storage settings</td><td>Used and available space by category</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Time Machine settings</td><td>Local snapshots, counted as available</td><td>Built into macOS</td></tr>\n'
          '<tr><td>System Data in Tidymint</td><td>How much macOS can free on its own</td><td>Free, shown from 1 GB</td></tr></table></div>\n'
          '\n'
          '<h2 id="what">What Apple counts as purgeable</h2>\n'
          "<p>Apple defines purgeable space in its Disk Utility guide: space macOS can free up by removing files when needed. Apple doesn't publish a full list of what those files are.</p>\n"
          '<p>Apple does name a few things macOS removes on its own when space runs short:</p>\n'
          '<ul>\n'
          '<li><b>Caches and logs that are safe to delete,</b> such as temporary database files, interrupted downloads, staged macOS and app updates, and Safari website data.</li>\n'
          '<li><b>Time Machine local snapshots.</b> Your Mac counts their space as available, and Time Machine deletes them as they age or as space is needed. It stores them only on disks with '
          'plenty of free space.</li>\n'
          '<li><b>Older iCloud Drive files,</b> if you turned on Optimize Mac Storage. They are stored in iCloud when space is needed.</li>\n'
          '</ul>\n'
          "<p>Apple doesn't say which of these appear under the Purgeable label, so treat the list as examples, not a breakdown.</p>\n"
          '\n'
          '<h2 id="see">See it in Disk Utility</h2>\n'
          '<ol>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>Space</kbd>, type <b>Disk Utility</b> and open it.</li>\n'
          '<li>Select your startup volume in the sidebar. Details show on the right.</li>\n'
          '<li>Click the <b>Info</b> button in the toolbar for more.</li>\n'
          '<li>Read <b>Available</b>, <b>Purgeable</b> and <b>Free</b>.</li>\n'
          '</ol>\n'
          '<p>Available can include both free space and purgeable space, so it is often the larger number.</p>\n'
          '\n'
          '<h2 id="numbers">Why the free space numbers differ</h2>\n'
          "<p>Two screens can show different amounts because they count different things. A number labeled available can include purgeable space; a number labeled free doesn't. The gap between them "
          'is roughly what macOS is holding but can release. For example, 120 GB available with 20 GB purgeable means about 100 GB is free right now.</p>\n'
          '<p>Time Machine adds to the gap. Your Mac counts the space used by local snapshots as available storage, so after a few hours of backups, available can sit well above free.</p>\n'
          '<p>Storage settings adds a third view: a bar chart of used and available space by category. Its System Data category changes size with the current state of your Mac, so it can move from '
          "one day to the next. Apple doesn't say exactly which number each screen uses, so compare them in Disk Utility, where they sit side by side.</p>\n"
          '\n'
          '<h2 id="when">When to do something</h2>\n'
          "<p>Usually never. Apple says local snapshots don't use the space needed for downloading files, copying files or installing software, and macOS removes purgeable files as space is "
          'required.</p>\n'
          "<p>If you still want local snapshots gone, Apple's way is to pause automatic backups for a few minutes:</p>\n"
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings → General → Time Machine</b>.</li>\n'
          '<li>Click <b>Options</b>, choose <b>Manually</b> from <b>Backup Frequency</b>, then click <b>Done</b>.</li>\n'
          '<li>Wait a few minutes, then set your backup frequency back.</li>\n'
          '</ol>\n'
          '<div class="ptip"><p><b>Pro tip:</b> if the disk is really full, check the Trash first. Files you move there still take space until you empty it, and emptying the Trash is '
          'permanent.</p></div>\n'
          '<p>If a task such as a macOS update needs more room than you have, Apple suggests starting up in safe mode. Your Mac clears certain system caches, which are created again as needed, then '
          'you restart normally.</p>\n'
          '<p>To make lasting room, use the recommendations in Storage settings or remove files you no longer need. Purgeable space looks after itself.</p>\n'
          '\n'
          '<h2 id="tidymint">See it in Tidymint</h2>\n'
          '<p>Tidymint shows the purgeable amount next to the rest of System Data, so you know what is waiting for macOS and what is yours to clean.</p>\n'
          '<ol>\n'
          '<li>In Tidymint, click <b>Clean Now</b>, then <b>Disk still full of "System Data"? See what is in it</b>.</li>\n'
          '<li>Read the line at the top: it shows about how much macOS can free on its own, once that is 1 GB or more. The number comes from macOS, so it drops as macOS frees space.</li>\n'
          '<li>On the <b>Time Machine snapshots on this Mac</b> card, click <b>Time Machine Settings</b> if you want to change backups.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../sysdata.jpg" alt="What is in System Data, in Tidymint: the top line shows how much macOS can free on its own." width="1600" height="1079" '
          'loading="lazy"><figcaption>What is in System Data, in Tidymint: the top line shows how much macOS can free on its own.</figcaption></figure>\n'
          "<p>Each card below the top line says what to do with it: clean it here, handle it elsewhere, or leave it to macOS. Tidymint doesn't remove purgeable data or snapshots: that stays with "
          'macOS. Items you can clean on this page go to the Trash first. More on the rest of this category: <a href="{HOME}clear-system-data-mac/">how to clear System Data on Mac</a>.</p>\n',
  'faq': [('What is purgeable space on a Mac?',
           'It is space macOS can free up when needed by removing files. Apple counts it as available space. Caches and logs that are safe to delete, and Time Machine local snapshots, are things '
           'macOS removes when space runs short.'),
          ('Can I delete purgeable space manually?',
           "Not directly. Apple says you can't manually remove files marked purgeable; macOS removes them as space is required. For Time Machine local snapshots, Apple's way is to turn off automatic "
           'backups for a few minutes.'),
          ('Why does my Mac show more available space than free space?',
           'Available can include purgeable space, and free does not. The difference is purgeable space: files macOS can remove when space is required, without you doing anything. Disk Utility shows '
           'Available, Purgeable and Free side by side, so you can see the split.'),
          ('Is purgeable space the same as System Data?',
           "No. System Data is a category in Storage settings: logs, caches, VM files and other files the system uses. Purgeable describes space macOS can free. Apple doesn't say how much the two "
           'overlap.')],
  'sources': [('Apple: Get detailed information about a disk in Disk Utility', 'https://support.apple.com/guide/disk-utility/dskutl1005/mac'),
              ('Apple: About Time Machine local snapshots', 'https://support.apple.com/102154'),
              ('Apple: Optimize storage space on your Mac', 'https://support.apple.com/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Change Storage settings on Mac', 'https://support.apple.com/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Store files in iCloud Drive on Mac', 'https://support.apple.com/guide/mac-help/mchl1a02d711/mac'),
              ('Apple: Free up storage space on your Mac', 'https://support.apple.com/102624'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/102650')],
  'related': [],
  'more': [('How to clear System Data on Mac, safely', '{HOME}clear-system-data-mac/', 'What it contains, and 7 safe ways to shrink it.'),
           ('Time Machine local snapshots: are they eating your storage?', '{HOME}time-machine-local-snapshots-mac/', 'How snapshots use space, and how to remove them.'),
           ('Optimize Storage on Mac, explained', '{HOME}optimize-storage-mac/', 'What each storage recommendation does, and what you give up.'),
           ('Why your Mac keeps filling up on its own', '{HOME}mac-storage-keeps-filling-up/', 'Six things that quietly eat space.')],
  'alt': 'dung-luong-co-the-xoa-mac'},
 {'lang': 'vi',
  'slug': 'dung-luong-co-the-xoa-mac',
  'topic': 'disk',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Purgeable trên Mac là gì, có cần dọn không (2026) | Tidymint',
  'desc': 'Dung lượng có thể thanh lọc (purgeable) là phần macOS tự giải phóng khi cần. Xem trong Tiện ích ổ đĩa, vì sao số trống lệch nhau, khi nào cần làm gì.',
  'crumb': 'Dung lượng có thể thanh lọc',
  'h1': 'Dung lượng có thể thanh lọc (purgeable) trên Mac là gì',
  'dek': 'Đây là phần dung lượng macOS tự giải phóng được khi cần chỗ. Xem nó ở đâu, vì sao Mac báo hai con số trống khác nhau, và khi nào bạn mới cần làm gì.',
  'side': 'Xem phần macOS tự giải phóng được, trước khi dọn.',
  'tldr': '',
  'toc': [('la-gi', 'Apple tính gì là có thể thanh lọc'),
          ('xem', 'Xem trong Tiện ích ổ đĩa'),
          ('so-lieu', 'Vì sao số trống lệch nhau'),
          ('khi-nao', 'Khi nào cần làm gì'),
          ('tidymint', 'Xem trong Tidymint'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Xem dung lượng có thể thanh lọc trên Mac',
            ['Nhấn Command-Thanh dấu cách, gõ Tiện ích ổ đĩa rồi mở.', 'Chọn ổ khởi động ở thanh bên.', 'Bấm nút Thông tin.', 'So các số Khả dụng, Có thể thanh lọc và Trống.']),
  'body': '\n'
          '<p>Mac ghi một phần dung lượng khả dụng là "có thể thanh lọc" (purgeable, nhiều người gọi là dung lượng có thể xoá), và bạn không chắc phần đó có thật sự trống không. Máy báo ổ đầy trong '
          'khi số khả dụng vẫn nhiều thì càng khó hiểu.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> đây là dung lượng macOS giải phóng được khi cần bằng cách xoá tệp. Apple tính nó vào phần khả dụng, và bạn không tự xoá các tệp đó được: macOS xoá '
          'khi cần dung lượng. Muốn xem, nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, mở <b>Tiện ích ổ đĩa</b>, chọn ổ rồi bấm nút <b>Thông tin</b>.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Xem ở đâu</th><th>Cho thấy</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Tiện ích ổ đĩa → Thông tin</td><td>Đã sử dụng, Có thể thanh lọc, Trống của một ổ</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Cài đặt Dung lượng</td><td>Dung lượng đã dùng và khả dụng theo nhóm</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Cài đặt Time Machine</td><td>Ảnh chụp nhanh cục bộ, được tính là khả dụng</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>System Data trong Tidymint</td><td>Phần macOS tự giải phóng được</td><td>Miễn phí, hiện khi từ 1 GB</td></tr></table></div>\n'
          '\n'
          '<h2 id="la-gi">Apple tính gì là có thể thanh lọc</h2>\n'
          '<p>Apple định nghĩa trong hướng dẫn Tiện ích ổ đĩa: đây là dung lượng macOS giải phóng được khi cần bằng cách xoá tệp. Apple không công bố danh sách đầy đủ các tệp đó.</p>\n'
          '<p>Apple có nêu vài thứ macOS tự xoá khi thiếu chỗ:</p>\n'
          '<ul>\n'
          '<li><b>Bộ nhớ đệm và nhật ký xoá được an toàn,</b> như tệp cơ sở dữ liệu tạm, bản tải về bị gián đoạn, bản cập nhật macOS và app đã tải sẵn, dữ liệu trang web Safari.</li>\n'
          '<li><b>Ảnh chụp nhanh cục bộ của Time Machine.</b> Mac tính phần chúng chiếm là dung lượng khả dụng, và Time Machine tự xoá khi ảnh cũ đi hoặc khi cần chỗ. Time Machine chỉ lưu chúng trên '
          'ổ còn nhiều chỗ trống.</li>\n'
          '<li><b>Tệp iCloud Drive cũ,</b> nếu bạn bật Tối ưu hóa dung lượng máy Mac. Khi cần dung lượng, các tệp này chỉ còn trên iCloud.</li>\n'
          '</ul>\n'
          '<p>Apple không nói thứ nào trong số này nằm dưới nhãn "Có thể thanh lọc", nên hãy coi đây là ví dụ, không phải bảng chia chi tiết.</p>\n'
          '\n'
          '<h2 id="xem">Xem trong Tiện ích ổ đĩa</h2>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, gõ <b>Tiện ích ổ đĩa</b> rồi mở.</li>\n'
          '<li>Chọn ổ khởi động ở thanh bên. Thông tin hiện ở bên phải.</li>\n'
          '<li>Bấm nút <b>Thông tin</b> để xem chi tiết hơn.</li>\n'
          '<li>Đọc các số <b>Khả dụng</b>, <b>Có thể thanh lọc</b> và <b>Trống</b>.</li>\n'
          '</ol>\n'
          '<p>Khả dụng có thể gồm cả dung lượng trống và dung lượng có thể thanh lọc, nên số này thường lớn hơn.</p>\n'
          '\n'
          '<h2 id="so-lieu">Vì sao số trống lệch nhau</h2>\n'
          '<p>Hai màn hình có thể báo hai con số vì chúng đếm khác nhau. Số ghi là khả dụng có thể gồm phần có thể thanh lọc; số ghi là trống thì không. Khoảng chênh gần bằng phần macOS đang giữ '
          'nhưng nhả ra được. Ví dụ: khả dụng 120 GB, có thể thanh lọc 20 GB, thì lúc này trống khoảng 100 GB.</p>\n'
          '<p>Time Machine làm khoảng chênh rộng thêm. Mac tính phần ảnh chụp nhanh cục bộ chiếm là dung lượng khả dụng, nên sau vài giờ sao lưu, số khả dụng có thể cao hơn hẳn số trống.</p>\n'
          '<p>Cài đặt Dung lượng còn một cách xem nữa: biểu đồ thanh dung lượng đã dùng và khả dụng theo nhóm. Nhóm Dữ liệu hệ thống to nhỏ theo trạng thái hiện tại của máy, nên có thể đổi từ ngày '
          'này qua ngày khác. Apple không nói rõ mỗi màn hình dùng con số nào, nên muốn so thì mở Tiện ích ổ đĩa, nơi các số nằm cạnh nhau.</p>\n'
          '\n'
          '<h2 id="khi-nao">Khi nào cần làm gì</h2>\n'
          '<p>Thường là không bao giờ. Apple nói ảnh chụp nhanh cục bộ không dùng tới phần dung lượng cần cho tải về, sao chép tệp hay cài phần mềm, và macOS xoá tệp có thể thanh lọc khi cần '
          'chỗ.</p>\n'
          '<p>Nếu vẫn muốn bỏ ảnh chụp nhanh cục bộ, cách của Apple là tạm dừng sao lưu tự động vài phút:</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống → Cài đặt chung → Time Machine</b>.</li>\n'
          '<li>Bấm <b>Tùy chọn</b>, chọn <b>Thủ công</b> ở <b>Tần suất sao lưu</b>, rồi bấm <b>Xong</b>.</li>\n'
          '<li>Đợi vài phút, rồi đặt lại tần suất sao lưu như cũ.</li>\n'
          '</ol>\n'
          '<div class="ptip"><p><b>Mẹo:</b> ổ đầy thật thì xem Thùng rác trước. File chuyển vào đó vẫn chiếm chỗ cho tới khi bạn dọn sạch Thùng rác, và dọn sạch là xoá hẳn.</p></div>\n'
          '<p>Nếu một việc như cài bản cập nhật macOS cần nhiều chỗ hơn phần đang trống, Apple gợi ý khởi động máy ở chế độ an toàn. Máy xoá một số bộ nhớ đệm hệ thống, các bộ nhớ đệm này tự tạo lại '
          'khi cần; xong việc thì khởi động lại như bình thường.</p>\n'
          '<p>Muốn có thêm chỗ lâu dài, dùng các đề xuất trong cài đặt Dung lượng hoặc bỏ file không còn cần. Phần có thể thanh lọc thì để macOS lo.</p>\n'
          '\n'
          '<h2 id="tidymint">Xem trong Tidymint</h2>\n'
          '<p>Tidymint hiện phần macOS tự giải phóng được ngay cạnh phần còn lại của System Data, để bạn biết phần nào chờ macOS lo, phần nào bạn tự dọn được.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, bấm <b>Dọn ngay</b>, rồi bấm <b>Ổ vẫn đầy vì "System Data"? Xem nó gồm những gì</b>.</li>\n'
          '<li>Đọc dòng trên cùng: dòng này cho biết khoảng bao nhiêu macOS tự giải phóng được, khi từ 1 GB trở lên. Con số lấy từ macOS, nên giảm dần khi macOS nhả chỗ.</li>\n'
          '<li>Ở thẻ <b>Bản sao lưu Time Machine nằm trên máy</b>, bấm <b>Mở cài đặt Time Machine</b> nếu muốn đổi cách sao lưu.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../sysdata.jpg" alt="Trang System Data gồm những gì trong Tidymint: dòng trên cùng cho biết phần macOS tự giải phóng được." width="1600" '
          'height="1079" loading="lazy"><figcaption>Trang System Data gồm những gì trong Tidymint: dòng trên cùng cho biết phần macOS tự giải phóng được.</figcaption></figure>\n'
          '<p>Mỗi thẻ bên dưới ghi rõ nên làm gì: dọn ngay ở đây, dọn ở chỗ khác, hay để macOS lo. Tidymint không xoá dữ liệu có thể thanh lọc hay ảnh chụp nhanh: phần đó để macOS lo. Mục dọn được ở '
          'trang này luôn vào Thùng rác trước. Phần còn lại của nhóm này: <a href="{HOME}du-lieu-he-thong-mac/">dữ liệu hệ thống trên Mac là gì</a>.</p>\n',
  'faq': [('Dung lượng có thể thanh lọc trên Mac là gì?',
           'Là dung lượng macOS giải phóng được khi cần bằng cách xoá tệp. Apple tính phần này vào dung lượng khả dụng. Bộ nhớ đệm, nhật ký xoá được an toàn và ảnh chụp nhanh Time Machine là thứ '
           'macOS tự xoá khi thiếu chỗ.'),
          ('Tự xoá dung lượng có thể thanh lọc được không?',
           'Không trực tiếp. Apple nói bạn không thể tự xoá các tệp được đánh dấu có thể thanh lọc; macOS xoá khi cần dung lượng. Với ảnh chụp nhanh Time Machine, cách của Apple là tạm tắt sao lưu '
           'tự động vài phút.'),
          ('Vì sao Mac báo khả dụng nhiều hơn trống?',
           'Số khả dụng có thể gồm phần có thể thanh lọc, số trống thì không. Khoảng chênh chính là phần có thể thanh lọc: tệp macOS tự xoá khi cần dung lượng, bạn không phải làm gì.'),
          ('Dung lượng có thể thanh lọc có phải Dữ liệu hệ thống không?',
           'Không. Dữ liệu hệ thống là một nhóm trong cài đặt Dung lượng: tệp bản ghi, bộ nhớ đệm, tệp VM. Có thể thanh lọc là phần macOS giải phóng được. Apple không nói hai phần trùng nhau bao '
           'nhiêu.')],
  'sources': [('Apple: Nhận thông tin chi tiết về ổ đĩa trong Tiện ích ổ đĩa', 'https://support.apple.com/vi-vn/guide/disk-utility/dskutl1005/mac'),
              ('Apple: Giới thiệu về ảnh chụp nhanh cục bộ của Time Machine', 'https://support.apple.com/vi-vn/102154'),
              ('Apple: Tối ưu hóa dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Thay đổi cài đặt Dung lượng trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl3d437fbc/mac'),
              ('Apple: Lưu trữ tệp trong iCloud Drive trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl1a02d711/mac'),
              ('Apple: Giải phóng dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/102624'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650')],
  'related': [],
  'more': [('Dữ liệu hệ thống trên Mac là gì', '{HOME}du-lieu-he-thong-mac/', 'Bên trong có gì, và 7 cách dọn an toàn.'),
           ('Tối ưu hóa dung lượng trên Mac', '{HOME}toi-uu-dung-luong-mac/', 'Mỗi đề xuất trong cài đặt Dung lượng làm gì, đổi lại mất gì.'),
           ('Vì sao Mac tự đầy ổ', '{HOME}mac-tu-day-o/', 'Sáu thứ âm thầm chiếm chỗ.'),
           ('Cách tìm file lớn trên Mac', '{HOME}tim-file-lon-tren-mac/', 'Xem file và thư mục nào chiếm nhiều chỗ nhất.')],
  'alt': 'purgeable-space-mac'}])

# Wave 3 (drafted in a parallel session): Mac running slow, CPU and memory in the menu bar, move a window to another monitor (EN, VI), 18/12/2026
GUIDES.extend([{'lang': 'en',
  'slug': 'mac-running-slow',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '6 min read',
  'layout': 'A',
  'title': 'Mac Running Slow? 6 Things to Check (2026) | Tidymint',
  'desc': 'Mac running slow? Find the busy app in Activity Monitor, check memory pressure and free disk space, cut login items, update macOS, then restart.',
  'crumb': 'Mac running slow',
  'h1': 'Mac Running Slow? What to Check, in Order',
  'dek': 'Find out why your Mac feels slow with six checks you can do yourself: busy apps, memory, disk space, apps that open at login, updates and a restart.',
  'side': 'See what fills your disk, and clear it safely.',
  'tldr': '',
  'toc': [('cpu', 'Find the app that keeps your Mac busy'),
          ('memory', 'Check memory pressure'),
          ('disk', 'Make room on the startup disk'),
          ('login', 'Stop apps opening at login'),
          ('update', 'Update macOS'),
          ('restart', 'Restart your Mac'),
          ('faq', 'FAQ')],
  'howto': ('Check why a Mac is running slow',
            ['Open Activity Monitor, click CPU and quit apps you are not using.',
             'Click Memory and check the Memory Pressure graph.',
             'Open System Settings, General, Storage and free up space.',
             "Remove apps you don't need from Open at Login, install macOS updates, then restart."]),
  'body': '\n'
          '<p>The pointer spins when you switch apps, typing lags behind your fingers, and a simple tab takes seconds to load. Apple lists a few causes you can check yourself, without installing '
          'anything.</p>\n'
          '<p class="answer"><b>The short answer:</b> open Activity Monitor (press <kbd>⌘</kbd> <kbd>Space</kbd> and type its name) and quit apps you aren\'t using. Then check memory pressure, keep '
          'free space on the startup disk, remove apps that open at login, install macOS updates and restart your Mac.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Check</th><th>What it tells you</th><th>Note</th></tr>\n'
          '<tr><td>Activity Monitor, CPU</td><td>Which app keeps the processor busy</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Memory pressure</td><td>Whether apps need more memory than your Mac has</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Storage settings</td><td>How much free space the startup disk has</td><td>Built into macOS; Tidymint finds more to clear</td></tr>\n'
          '<tr><td>Login Items</td><td>Which apps open on their own</td><td>Built into macOS</td></tr></table></div>\n'
          '\n'
          '<h2 id="cpu">Find the app that keeps your Mac busy</h2>\n'
          '<p>Apple notes that the processor usually uses only a small part of its power. Apps that do heavy work use more of it.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>Space</kbd>, type <b>Activity Monitor</b> and press <kbd>Return</kbd>.</li>\n'
          '<li>Click <b>CPU</b> at the top of the window.</li>\n'
          '<li>Click the heading of the CPU percentage column to put the busiest app at the top.</li>\n'
          "<li>Select an app you aren't using, click the stop button at the top left, then choose <b>Quit</b>.</li>\n"
          '</ol>\n'
          "<p><b>Quit</b> closes the app only when it's safe to do so. <b>Force Quit</b> closes it at once, and you may lose unsaved work.</p>\n"
          '<p>With a second screen, you can keep Activity Monitor open there while you work: see <a href="{HOME}move-window-to-another-monitor-mac/">how to move a window to another monitor on '
          'Mac</a>.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> an app shown in red with <b>(Not Responding)</b> is stuck. Press <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, select it and click <b>Force Quit</b>. You '
          "may lose changes you haven't saved.</p></div>\n"
          '\n'
          '<h2 id="memory">Check memory pressure</h2>\n'
          "<p>Apple says an app you're using may need more memory than your Mac has easily available. Activity Monitor shows whether that's the case.</p>\n"
          '<ol>\n'
          '<li>In Activity Monitor, click <b>Memory</b>.</li>\n'
          '<li>Look at the <b>Memory Pressure</b> graph at the bottom of the window.</li>\n'
          '</ol>\n'
          '<p>Green means your Mac is using its memory efficiently. Yellow means it might eventually need more. Red means it needs more: quit the apps at the top of the Memory list, or close browser '
          "tabs you don't need.</p>\n"
          '<p>A high "Memory Used" number on its own is normal, and a cleaner that empties memory doesn\'t help. More on that in <a href="{HOME}free-up-ram-mac/">do RAM cleaners help a Mac</a>.</p>\n'
          '<p>To keep an eye on both while you work, see <a href="{HOME}show-cpu-memory-menu-bar-mac/">how to check CPU and memory usage on Mac</a>, including in the menu bar.</p>\n'
          '<h3>Check what the app needs</h3>\n'
          "<p>If one app is slow every time, check its system requirements in its documentation. Apple suggests quitting any app that isn't compatible with your Mac, for example one that needs a "
          'different processor or graphics card. To see your processor, open <b>System Settings → General → About</b>.</p>\n'
          '\n'
          '<h2 id="disk">Make room on the startup disk</h2>\n'
          "<p>The first cause on Apple's list is a startup disk without enough free space. Apple suggests moving files to another disk, then deleting files you no longer need.</p>\n"
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings</b>, then click <b>General</b>. You may need to scroll down.</li>\n'
          '<li>Click <b>Storage</b> to see how much space is free.</li>\n'
          '<li>Click the recommendations you want to use, such as <b>Store in iCloud</b> or <b>Empty Trash automatically</b>.</li>\n'
          '</ol>\n'
          '<h3>Let Tidymint find what to clear</h3>\n'
          "<p>Storage settings show the big groups. Tidymint looks for caches, logs, developer files and old downloads, and tells you what's safe to remove.</p>\n"
          '<ol>\n'
          '<li>Open Tidymint and click <b>Clean Now</b> in the sidebar.</li>\n'
          '<li>Check each group. Click <b>Review</b> on a card, or <b>Review every item</b>, to see the files.</li>\n'
          '<li>Click <b>Clean</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../smart.jpg" alt="Clean Now in Tidymint: what is safe to clean in six groups, with old downloads and project drafts left for you to choose" '
          'width="1600" height="1079" loading="lazy"><figcaption>Clean Now in Tidymint: what is safe to clean in six groups, with old downloads and project drafts left for you to '
          'choose.</figcaption></figure>\n'
          '<p>Everything goes to the Trash first, so you can put a file back while it\'s still there. Cleaning is free. To find big files by hand, see <a href="{HOME}find-large-files-mac/">how to '
          'find large files on Mac</a>.</p>\n'
          '<h3>Check the disk itself</h3>\n'
          '<p>If your disk has problems, Apple suggests <b>Disk Utility</b> to check it and try to fix them.</p>\n'
          '\n'
          '<h2 id="login">Stop apps opening at login</h2>\n'
          "<p>Apple's advice for a slow Mac includes quitting apps you aren't using. Apps that open at login come back every time you start your Mac.</p>\n"
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings → General → Login Items &amp; Extensions</b>.</li>\n'
          "<li>Under <b>Open at Login</b>, select an app you don't need right away, then click <kbd>−</kbd>.</li>\n"
          '</ol>\n'
          '<p>The app stays installed and opens when you click it. For background activity and launch agents too, see <a href="{HOME}stop-apps-opening-at-startup-mac/">how to stop apps opening at '
          'startup</a>.</p>\n'
          '\n'
          '<h2 id="update">Update macOS</h2>\n'
          '<p>Apple recommends the latest macOS your Mac supports, for security, stability and compatibility. Back up your Mac before you install.</p>\n'
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings → General → Software Update</b>.</li>\n'
          '<li>If an update is listed, click the button to update, upgrade or restart now.</li>\n'
          '<li>If not, click <b>Check for Updates</b> to look again.</li>\n'
          '</ol>\n'
          "<p>Update your apps too. Apple's list for an app that misbehaves includes checking for software updates.</p>\n"
          '\n'
          '<h2 id="restart">Restart your Mac</h2>\n'
          "<p>When an app has stopped working, Apple's suggestions include restarting.</p>\n"
          '<ol>\n'
          '<li>Save your work.</li>\n'
          '<li>Choose <b>Apple menu → Restart</b>.</li>\n'
          '</ol>\n'
          '<p>To start with no apps reopening, untick <b>Reopen windows when logging back in</b> in the dialog.</p>\n',
  'faq': [('Why is my Mac running so slow?',
           "Common causes Apple lists are a startup disk without enough free space, an app that needs more memory than your Mac has, and apps running that you aren't using. Activity Monitor and "
           'Storage settings show which one applies.'),
          ('Does a full disk slow down a Mac?',
           'Apple puts low free space on the startup disk first among the causes of a slow Mac. Check System Settings, General, Storage, move files to another disk and delete what you no longer '
           'need.'),
          ('Do I need a RAM cleaner app?',
           "No. Apple says free or unused memory doesn't necessarily improve performance. Check memory pressure in Activity Monitor instead, and quit the apps using the most memory when it's yellow "
           'or red.'),
          ('Will restarting fix a slow Mac?',
           "It can when an app has stopped working: Apple's suggestions for a frozen app include restarting. If the Mac is slow again soon after, go through the other checks: busy apps, memory "
           'pressure and free space.')],
  'sources': [('Apple: If your Mac runs slowly', 'https://support.apple.com/guide/mac-help/mchlp1731/mac'),
              ('Apple: View CPU activity in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr43452/mac'),
              ('Apple: Quit an app or process in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr1002/mac'),
              ('Apple: Check if your Mac needs more RAM in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr34865/mac'),
              ('Apple: Optimize storage space on Mac', 'https://support.apple.com/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Open items automatically when you log in on Mac', 'https://support.apple.com/guide/mac-help/mh15189/mac'),
              ('Apple: Update macOS on Mac', 'https://support.apple.com/en-us/108382'),
              ('Apple: If an app freezes or quits unexpectedly on Mac', 'https://support.apple.com/guide/mac-help/mchlp2579/mac'),
              ('Apple: Prevent apps and windows from reopening on Mac', 'https://support.apple.com/en-us/102318'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/en-us/102650')],
  'related': [],
  'more': [('Do RAM cleaners help a Mac?', '{HOME}free-up-ram-mac/', 'What memory pressure tells you, and what actually helps.'),
           ('How to stop apps opening at startup', '{HOME}stop-apps-opening-at-startup-mac/', 'Login items, background activity and launch agents.'),
           ('How to free up space on Mac', '{HOME}free-up-space-mac/', 'Ten safe ways to get disk space back.'),
           ('How to find large files on Mac', '{HOME}find-large-files-mac/', 'Spot the files taking the most room.')],
  'alt': 'mac-chay-cham'},
 {'lang': 'vi',
  'slug': 'mac-chay-cham',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '6 phút đọc',
  'layout': 'A',
  'title': 'Mac chạy chậm? 6 việc cần kiểm tra (2026) | Tidymint',
  'desc': 'Mac chạy chậm: tìm app đang bận trong Giám sát hoạt động, xem áp lực bộ nhớ và dung lượng trống, bớt app tự mở, cập nhật macOS rồi khởi động lại máy.',
  'crumb': 'Mac chạy chậm',
  'h1': 'Mac chạy chậm? Kiểm tra theo thứ tự này',
  'dek': 'Tìm lý do máy Mac chạy chậm qua sáu bước tự kiểm tra: app đang bận, bộ nhớ, dung lượng ổ, app tự mở khi đăng nhập, bản cập nhật và khởi động lại.',
  'side': 'Xem thứ gì chiếm ổ đĩa, dọn mà không lo xoá nhầm.',
  'tldr': '',
  'toc': [('cpu', 'Tìm app đang làm máy bận'),
          ('bo-nho', 'Xem áp lực bộ nhớ'),
          ('o-dia', 'Dọn chỗ trên ổ khởi động'),
          ('dang-nhap', 'Bớt app tự mở khi đăng nhập'),
          ('cap-nhat', 'Cập nhật macOS'),
          ('khoi-dong-lai', 'Khởi động lại máy'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Kiểm tra vì sao Mac chạy chậm',
            ['Mở Giám sát hoạt động, bấm CPU và thoát app bạn không dùng.',
             'Bấm Bộ nhớ và xem đồ thị Áp lực Bộ nhớ.',
             'Mở Cài đặt hệ thống, Cài đặt chung, Dung lượng và dọn bớt.',
             'Xoá app không cần khỏi Mở khi đăng nhập, cài bản cập nhật macOS rồi khởi động lại.']),
  'body': '\n'
          '<p>Con trỏ quay vòng mỗi lần chuyển app, gõ chữ hiện chậm hơn tay, mở một tab cũng mất vài giây. Apple có liệt kê vài nguyên nhân bạn tự kiểm tra được, không cần cài thêm gì.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> mở Giám sát hoạt động (nhấn <kbd>⌘</kbd> <kbd>Space</kbd> rồi gõ tên) và thoát các app bạn không dùng. Sau đó xem áp lực bộ nhớ, giữ chỗ trống trên '
          'ổ khởi động, bớt app tự mở khi đăng nhập, cài bản cập nhật macOS và khởi động lại máy.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Kiểm tra</th><th>Cho bạn biết gì</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Giám sát hoạt động, CPU</td><td>App nào làm bộ xử lý bận</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Áp lực bộ nhớ</td><td>App có cần nhiều bộ nhớ hơn máy đang có không</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Cài đặt Dung lượng</td><td>Ổ khởi động còn trống bao nhiêu</td><td>Có sẵn trong macOS; Tidymint tìm thêm thứ dọn được</td></tr>\n'
          '<tr><td>Mục đăng nhập</td><td>App nào tự mở</td><td>Có sẵn trong macOS</td></tr></table></div>\n'
          '\n'
          '<h2 id="cpu">Tìm app đang làm máy bận</h2>\n'
          '<p>Theo Apple, phần lớn thời gian bộ xử lý chỉ dùng một phần nhỏ công suất. App làm việc nặng sẽ dùng nhiều hơn.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, gõ <b>Giám sát hoạt động</b> rồi nhấn <kbd>Return</kbd>.</li>\n'
          '<li>Bấm <b>CPU</b> ở đầu cửa sổ.</li>\n'
          '<li>Bấm vào tiêu đề cột phần trăm CPU để app bận nhất lên đầu.</li>\n'
          '<li>Chọn app bạn không dùng, bấm nút <b>Dừng</b> ở góc trên bên trái, rồi chọn <b>Thoát</b>.</li>\n'
          '</ol>\n'
          '<p><b>Thoát</b> chỉ đóng app khi việc đó an toàn. <b>Bắt buộc Thoát</b> đóng ngay, và bạn có thể mất phần chưa lưu.</p>\n'
          '<p>Có màn hình thứ hai thì để Giám sát hoạt động mở bên đó trong lúc làm việc: xem <a href="{HOME}doi-cua-so-sang-man-hinh-khac-mac/">cách đổi cửa sổ sang màn hình khác trên Mac</a>.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> app hiện màu đỏ kèm chữ <b>(Không phản hồi)</b> là đang bị treo. Nhấn <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>Esc</kbd>, chọn app đó rồi bấm <b>Bắt buộc thoát</b>. '
          'Phần chưa lưu có thể bị mất.</p></div>\n'
          '\n'
          '<h2 id="bo-nho">Xem áp lực bộ nhớ</h2>\n'
          '<p>Apple nói app bạn đang dùng có thể cần nhiều bộ nhớ hơn mức máy Mac có sẵn. Giám sát hoạt động cho bạn biết có phải vậy không.</p>\n'
          '<ol>\n'
          '<li>Trong Giám sát hoạt động, bấm <b>Bộ nhớ</b>.</li>\n'
          '<li>Nhìn đồ thị <b>Áp lực Bộ nhớ</b> ở cuối cửa sổ.</li>\n'
          '</ol>\n'
          '<p>Màu xanh lục: máy đang dùng RAM hiệu quả. Màu vàng: về sau máy có thể cần thêm RAM. Màu đỏ: máy cần thêm RAM, hãy thoát các app đứng đầu danh sách Bộ nhớ hoặc đóng bớt tab trình '
          'duyệt.</p>\n'
          '<p>Số "Bộ nhớ đã dùng" cao không có nghĩa là có lỗi, và app xả RAM không giúp gì. Đọc thêm ở bài <a href="{HOME}giai-phong-ram-mac/">app giải phóng RAM có giúp Mac không</a>.</p>\n'
          '<p>Muốn theo dõi cả hai trong lúc làm việc, xem <a href="{HOME}xem-cpu-ram-tren-thanh-menu-mac/">cách xem CPU, RAM trên Mac</a>, kể cả ngay trên menu bar.</p>\n'
          '<h3>Xem app cần gì</h3>\n'
          '<p>App nào lần nào cũng chậm, hãy xem yêu cầu hệ thống trong tài liệu của app. Apple gợi ý thoát app không tương thích với máy Mac, ví dụ app cần bộ xử lý hay thẻ đồ hoạ khác. Muốn biết '
          'máy dùng bộ xử lý gì, mở <b>Cài đặt hệ thống → Cài đặt chung → Giới thiệu</b>.</p>\n'
          '\n'
          '<h2 id="o-dia">Dọn chỗ trên ổ khởi động</h2>\n'
          '<p>Nguyên nhân đầu tiên trong danh sách của Apple là ổ khởi động không đủ dung lượng trống. Apple gợi ý chuyển file sang ổ khác, rồi xoá những file không còn cần.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, rồi bấm <b>Cài đặt chung</b>. Có thể phải cuộn xuống.</li>\n'
          '<li>Bấm <b>Dung lượng</b> để xem còn trống bao nhiêu.</li>\n'
          '<li>Bấm các đề xuất bạn muốn dùng, như <b>Lưu trữ vào iCloud</b> hay <b>Tự động dọn sạch Thùng rác</b>.</li>\n'
          '</ol>\n'
          '<h3>Để Tidymint tìm thứ dọn được</h3>\n'
          '<p>Cài đặt Dung lượng chỉ cho thấy các nhóm lớn. Tidymint tìm bộ nhớ đệm, nhật ký, file lập trình và bản tải về cũ, rồi nói rõ thứ nào dọn an toàn.</p>\n'
          '<ol>\n'
          '<li>Mở Tidymint, bấm <b>Dọn ngay</b> ở thanh bên.</li>\n'
          '<li>Xem từng nhóm. Bấm <b>Xem</b> trên một thẻ, hoặc <b>Xem từng mục</b>, để thấy từng file.</li>\n'
          '<li>Bấm <b>Dọn</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../smart.jpg" alt="Trang Dọn ngay của Tidymint: thứ an toàn để dọn chia sáu nhóm, bản tải về cũ và nháp dự án để bạn tự chọn" width="1600" '
          'height="1079" loading="lazy"><figcaption>Dọn ngay trong Tidymint: thứ an toàn để dọn chia sáu nhóm, bản tải về cũ và nháp dự án để bạn tự chọn.</figcaption></figure>\n'
          '<p>Mọi thứ luôn vào Thùng rác trước, file còn trong Thùng rác thì lấy lại được. Dọn dẹp miễn phí. Muốn tự tìm file lớn, xem <a href="{HOME}tim-file-lon-tren-mac/">cách tìm file lớn trên '
          'Mac</a>.</p>\n'
          '<h3>Kiểm tra chính ổ đĩa</h3>\n'
          '<p>Nếu ổ đĩa có vấn đề, Apple gợi ý dùng <b>Tiện ích ổ đĩa</b> để kiểm tra và thử sửa.</p>\n'
          '\n'
          '<h2 id="dang-nhap">Bớt app tự mở khi đăng nhập</h2>\n'
          '<p>Lời khuyên của Apple cho máy chậm có thoát các app bạn không dùng. App tự mở khi đăng nhập thì mỗi lần bật máy lại quay về.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống → Cài đặt chung → Mục đăng nhập &amp; Phần mở rộng</b>.</li>\n'
          '<li>Trong <b>Mở khi đăng nhập</b>, chọn app chưa cần dùng ngay, rồi bấm <kbd>−</kbd>.</li>\n'
          '</ol>\n'
          '<p>App vẫn còn trên máy, bấm là mở. Muốn tắt cả hoạt động trong nền và launch agent, xem <a href="{HOME}tat-app-tu-mo-khi-khoi-dong-mac/">cách tắt app tự mở khi khởi động '
          'MacBook</a>.</p>\n'
          '\n'
          '<h2 id="cap-nhat">Cập nhật macOS</h2>\n'
          '<p>Apple khuyên dùng bản macOS mới nhất máy bạn hỗ trợ, để giữ bảo mật, ổn định và tương thích. Sao lưu máy trước khi cài.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống → Cài đặt chung → Cập nhật phần mềm</b>.</li>\n'
          '<li>Có bản cập nhật thì bấm nút cập nhật, nâng cấp hoặc khởi động lại ngay.</li>\n'
          '<li>Chưa thấy thì bấm <b>Kiểm tra bản cập nhật</b> để tìm lại.</li>\n'
          '</ol>\n'
          '<p>Cập nhật cả các app. Danh sách của Apple cho app gặp sự cố có bước tìm bản cập nhật phần mềm.</p>\n'
          '\n'
          '<h2 id="khoi-dong-lai">Khởi động lại máy</h2>\n'
          '<p>Khi một app ngừng hoạt động, các gợi ý của Apple có khởi động lại máy.</p>\n'
          '<ol>\n'
          '<li>Lưu công việc đang làm.</li>\n'
          '<li>Chọn <b>menu Apple → Khởi động lại</b>.</li>\n'
          '</ol>\n'
          '<p>Muốn máy lên mà không app nào mở lại, bỏ chọn <b>Mở lại các cửa sổ khi đăng nhập trở lại</b> trong hộp thoại.</p>\n',
  'faq': [('Vì sao Mac chạy chậm?',
           'Apple liệt kê: ổ khởi động thiếu dung lượng trống, app cần nhiều bộ nhớ hơn máy đang có, và app đang chạy mà bạn không dùng. Giám sát hoạt động và cài đặt Dung lượng cho biết là nguyên '
           'nhân nào.'),
          ('Ổ đầy có làm Mac chậm không?',
           'Apple đặt ổ khởi động thiếu chỗ trống lên đầu danh sách nguyên nhân làm máy Mac chậm. Mở Cài đặt hệ thống, Cài đặt chung, Dung lượng, chuyển file sang ổ khác và xoá những gì không còn '
           'cần.'),
          ('Có cần app xả RAM không?',
           'Không. Apple nói bộ nhớ trống hay chưa dùng không nhất thiết làm máy chạy tốt hơn. Hãy xem áp lực bộ nhớ trong Giám sát hoạt động, và thoát app dùng nhiều bộ nhớ nhất khi đồ thị vàng '
           'hoặc đỏ.'),
          ('Khởi động lại có hết chậm không?',
           'Có thể, khi một app đã ngừng hoạt động: gợi ý của Apple cho app bị treo có khởi động lại máy. Nếu máy lại chậm sau đó, hãy đi qua các bước khác: app đang bận, áp lực bộ nhớ và dung lượng '
           'trống.')],
  'sources': [('Apple: Nếu máy Mac của bạn chạy chậm', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp1731/mac'),
              ('Apple: Xem hoạt động của CPU trong Giám sát hoạt động', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr43452/mac'),
              ('Apple: Thoát khỏi ứng dụng hoặc quá trình trong Giám sát hoạt động', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr1002/mac'),
              ('Apple: Kiểm tra xem máy Mac có cần thêm RAM không', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr34865/mac'),
              ('Apple: Tối ưu hóa dung lượng lưu trữ trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/sysp4ee93ca4/mac'),
              ('Apple: Tự động mở các mục khi bạn đăng nhập trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mh15189/mac'),
              ('Apple: Cập nhật macOS trên máy Mac', 'https://support.apple.com/vi-vn/108382'),
              ('Apple: Nếu một ứng dụng đứng yên hoặc thoát bất ngờ trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp2579/mac'),
              ('Apple: Ngăn ứng dụng và cửa sổ mở lại trên máy Mac', 'https://support.apple.com/vi-vn/102318'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650')],
  'related': [],
  'more': [('App giải phóng RAM có giúp Mac không?', '{HOME}giai-phong-ram-mac/', 'Áp lực bộ nhớ nói gì, và cách nào giúp thật.'),
           ('Cách tắt app tự mở khi khởi động MacBook', '{HOME}tat-app-tu-mo-khi-khoi-dong-mac/', 'Mục đăng nhập, hoạt động trong nền và launch agent.'),
           ('10 cách giải phóng dung lượng MacBook an toàn', '{HOME}giai-phong-dung-luong-macbook/', 'Lấy lại chỗ trống mà không lo xoá nhầm.'),
           ('Cách tìm file lớn trên Mac', '{HOME}tim-file-lon-tren-mac/', 'Tìm ra file nào chiếm chỗ nhiều nhất.')],
  'alt': 'mac-running-slow'},
 {'lang': 'en',
  'slug': 'show-cpu-memory-menu-bar-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 min read',
  'layout': 'A',
  'title': 'How to Check CPU and Memory Usage on Mac (2026) | Tidymint',
  'desc': 'Check CPU usage on Mac in Activity Monitor, a CPU History window or the Dock icon, and keep CPU, memory and network numbers in the menu bar with Mintbar.',
  'crumb': 'Check CPU and memory usage',
  'h1': 'How to Check CPU and Memory Usage on Mac',
  'dek': 'See how hard your Mac is working: in Activity Monitor, in a small CPU window, in the Dock icon, or as a live number in the menu bar. Four ways, built in to always visible.',
  'side': 'CPU, memory and network, right in the menu bar.',
  'tldr': '',
  'toc': [('activity', 'Check CPU in Activity Monitor'),
          ('glance', 'Keep CPU in view: window or Dock'),
          ('memory', 'Check memory usage'),
          ('menubar', 'Show CPU and memory in the menu bar'),
          ('faq', 'FAQ')],
  'howto': ('Show CPU usage in the Mac menu bar with Mintbar',
            ['In Tidymint, choose Tools, Mintbar and click Turn on.',
             'On macOS 27, allow Accessibility and Screen &amp; System Audio Recording when asked.',
             'Open Widgets and click + CPU, + Memory or + Network.',
             'Pick an icon or the word, and how often the number updates.']),
  'body': '\n'
          '<p>The fan spins up and the Mac feels sluggish, but nothing on screen says why. Checking CPU and memory usage tells you whether one app is busy, or the whole Mac is short of memory.</p>\n'
          '<p class="answer"><b>The short answer:</b> press <kbd>⌘</kbd> <kbd>Space</kbd>, open <b>Activity Monitor</b> and click <b>CPU</b>: the System, User and Idle figures at the bottom show the '
          'load. For a glance, choose <b>Window → CPU History</b>, or <b>View → Dock Icon</b> and a Show CPU option. To keep the numbers in the menu bar, add Mintbar widgets.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>Where you see it</th><th>Note</th></tr>\n'
          '<tr><td>Activity Monitor, CPU and Memory</td><td>A full window with every app</td><td>Built into macOS</td></tr>\n'
          '<tr><td>CPU Usage or CPU History window</td><td>A small window of its own</td><td>Built into macOS</td></tr>\n'
          "<tr><td>Dock icon</td><td>Activity Monitor's icon in the Dock</td><td>Built into macOS, Activity Monitor stays open</td></tr>\n"
          '<tr><td>Mintbar widgets</td><td>A live number in the menu bar</td><td>Tidymint, Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="activity">Check CPU in Activity Monitor</h2>\n'
          '<p>Activity Monitor is the place to start. It lists every app and background process with the share of the processor it uses.</p>\n'
          '<ol>\n'
          '<li>Press <kbd>⌘</kbd> <kbd>Space</kbd>, type <b>Activity Monitor</b> and press <kbd>Return</kbd>.</li>\n'
          '<li>Click <b>CPU</b> at the top of the window.</li>\n'
          '<li>Click the heading of the CPU percentage column to sort the list, busiest first.</li>\n'
          '<li>Read the figures at the bottom: <b>System</b>, <b>User</b> and <b>Idle</b>.</li>\n'
          '</ol>\n'
          "<p><b>System</b> is the share used by macOS, <b>User</b> the share used by apps you opened, and <b>Idle</b> what's left unused. Apple notes that most of the time the processor uses only a "
          'small part of its power.</p>\n'
          '<p>To close a busy app, select it, click the stop button at the top left and choose <b>Quit</b>. <b>Force Quit</b> closes it at once and can lose unsaved work.</p>\n'
          '<p>If the whole Mac feels slow, not just one app, go through <a href="{HOME}mac-running-slow/">what to check when your Mac is running slow</a>.</p>\n'
          '\n'
          '<h2 id="glance">Keep CPU in view: window or Dock</h2>\n'
          "<p>You don't need the full window open to keep an eye on the processor. Activity Monitor has two smaller views.</p>\n"
          '<ul>\n'
          '<li><b>Window → CPU Usage</b> shows current activity. <b>Window → CPU History</b> shows recent activity.</li>\n'
          '<li><b>View → Dock Icon</b>, then choose the Show CPU option you want: the Activity Monitor icon in the Dock becomes a live graph.</li>\n'
          '</ul>\n'
          '<p>Both only work while Activity Monitor is open. With a second screen, you can park the CPU History window there: see <a href="{HOME}move-window-to-another-monitor-mac/">how to move a '
          'window to another monitor on Mac</a>.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> choose <b>View → Update Frequency</b> to set how often Activity Monitor refreshes. Apple notes that updating more often can affect overall '
          'performance, so a short interval is for checking, not for all day.</p></div>\n'
          '\n'
          '<h2 id="memory">Check memory usage</h2>\n'
          '<ol>\n'
          '<li>In Activity Monitor, click <b>Memory</b>.</li>\n'
          '<li>Look at the <b>Memory Pressure</b> graph at the bottom.</li>\n'
          '</ol>\n'
          "<p>Green means memory is used efficiently. Yellow means your Mac might eventually need more RAM. Red means it needs more. Apple adds that free memory doesn't necessarily make a Mac "
          'faster, which is why <a href="{HOME}free-up-ram-mac/">RAM cleaners rarely help</a>.</p>\n'
          '<h3>Network too</h3>\n'
          "<p>Click <b>Network</b> to see data received and sent, with a per-second figure for each. It's a quick way to spot an app that keeps uploading or downloading.</p>\n"
          '\n'
          '<h2 id="menubar">Show CPU and memory in the menu bar</h2>\n'
          '<p>Apple\'s Menu Bar settings list Wi-Fi, Battery, Sound and more, but no CPU or memory item (see <a href="{HOME}customize-menu-bar-mac/">how to customize the menu bar on Mac</a>). '
          'Mintbar, the menu bar tool in Tidymint, adds them as widgets: a live number next to your other icons.</p>\n'
          '<ol>\n'
          '<li>In Tidymint, choose <b>Tools → Mintbar</b> and click <b>Turn on</b>.</li>\n'
          '<li>On macOS 27, allow Accessibility and Screen &amp; System Audio Recording for Tidymint when asked.</li>\n'
          '<li>Open <b>Widgets</b> and click <b>+ CPU</b>, <b>+ Memory</b> or <b>+ Network</b>.</li>\n'
          '<li>For each widget, pick an icon or the word, and how often it updates: every 1, 2, 5 or 10 seconds.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="The Mintbar page in Tidymint: apps with a menu bar icon, two groups, and Widgets at the bottom of the page" width="1600" '
          'height="1079" loading="lazy"><figcaption>The Mintbar page in Tidymint: apps with a menu bar icon, two groups, and Widgets at the bottom of the page.</figcaption></figure>\n'
          '<p>The CPU widget shows the share in use across all cores; memory shows how much is used; network shows download and upload speed. Click a widget for the breakdown, named as in Activity '
          'Monitor: System and User, or App Memory, Wired, Compressed, Cached Files, Swap Used and memory pressure. <b>Open Activity Monitor</b> sits at the bottom of that menu.</p>\n'
          '<p>The CPU number turns yellow from 60% and red from 80%, only after staying there for 10 seconds; memory turns yellow, then red, with memory pressure. Widgets pause while the screen '
          'sleeps or the Mac is locked. Drag one widget onto another to show them as one item.</p>\n'
          '<p>Widgets are part of Plus, a one-time purchase: $3.99 per tool or $10.99 for all five.</p>\n',
  'faq': [('How do I check CPU usage on Mac?',
           'Open Activity Monitor with Command-Space and click CPU. Sort by the CPU percentage column to see the busiest app, and read System, User and Idle at the bottom of the window for the whole '
           'Mac.'),
          ('Can I show CPU usage in the Mac menu bar?',
           'Not with macOS alone: Menu Bar settings have no CPU item. Activity Monitor can show CPU in its Dock icon instead. To put CPU, memory and network numbers in the menu bar, use Mintbar '
           'widgets in Tidymint.'),
          ('What do System, User and Idle mean?',
           'System is the share of the processor used by macOS processes. User is the share used by apps you opened and the processes they started. Idle is the share not being used at that moment.'),
          ('How do I check memory usage on Mac?',
           'In Activity Monitor, click Memory and look at the Memory Pressure graph. Green is fine, yellow means your Mac might eventually need more RAM, and red means it needs more right now.')],
  'sources': [('Apple: View CPU activity in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr43452/mac'),
              ('Apple: Quit an app or process in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr1002/mac'),
              ('Apple: Change how often information is updated in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr2224/mac'),
              ('Apple: Check if your Mac needs more RAM in Activity Monitor', 'https://support.apple.com/guide/activity-monitor/actmntr34865/mac'),
              ('Apple: Change Menu Bar settings on Mac', 'https://support.apple.com/guide/mac-help/mchlad96d366/mac'),
              ('Apple: Mac keyboard shortcuts', 'https://support.apple.com/en-us/102650')],
  'related': [],
  'more': [('Do RAM cleaners help a Mac?', '{HOME}free-up-ram-mac/', 'What memory pressure tells you, and what actually helps.'),
           ('How to customize the menu bar on Mac', '{HOME}customize-menu-bar-mac/', 'Choose, move and hide menu bar icons.'),
           ('Mintbar tips, with short clips', '{HOME}mintbar-tips/', 'Open a group, widgets, shortcuts, in short clips.'),            ('Tidy a crowded menu bar with Mintbar', '{HOME}mintbar-tidy-menu-bar-mac/', 'Gather icons into groups, each one click away.'),
           ('Bartender, Ice or Hidden Bar? Menu bar apps compared', '{HOME}menu-bar-apps-mac/', 'How the menu bar tidying apps compare.')],
  'alt': 'xem-cpu-ram-tren-thanh-menu-mac'},
 {'lang': 'vi',
  'slug': 'xem-cpu-ram-tren-thanh-menu-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '5 phút đọc',
  'layout': 'A',
  'title': 'Cách xem CPU, RAM trên Mac và thanh menu (2026) | Tidymint',
  'desc': 'Xem mức dùng CPU trên Mac bằng Giám sát hoạt động, cửa sổ Lịch sử CPU hay icon Dock, và để số CPU, RAM, mạng luôn hiện trên thanh menu bằng Mintbar.',
  'crumb': 'Xem CPU, RAM',
  'h1': 'Cách xem CPU, RAM trên Mac và trên menu bar (thanh menu)',
  'dek': 'Biết máy Mac đang làm việc nặng cỡ nào: trong Giám sát hoạt động, một cửa sổ CPU nhỏ, icon Dock, hoặc con số luôn hiện trên menu bar. Bốn cách, có sẵn tới luôn hiện.',
  'side': 'CPU, bộ nhớ, mạng hiện ngay trên menu bar.',
  'tldr': '',
  'toc': [('giam-sat', 'Xem CPU trong Giám sát hoạt động'),
          ('lien-tuc', 'Để CPU luôn trong tầm mắt: cửa sổ hoặc Dock'),
          ('bo-nho', 'Xem mức dùng bộ nhớ'),
          ('menu-bar', 'Hiện CPU, RAM trên menu bar'),
          ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Hiện CPU trên thanh menu Mac bằng Mintbar',
            ['Trong Tidymint, chọn Công cụ, Mintbar rồi bấm Bật Mintbar.',
             'Trên macOS 27, cho phép Trợ năng và Ghi màn hình khi được hỏi.',
             'Mở mục Tiện ích, bấm + CPU, + Bộ nhớ hoặc + Mạng.',
             'Chọn icon hay chữ, và bao lâu cập nhật số một lần.']),
  'body': '\n'
          '<p>Quạt kêu to, máy ì ạch, mà màn hình không cho biết vì sao. Xem mức dùng CPU và bộ nhớ sẽ cho bạn biết là một app đang bận, hay cả máy đang thiếu bộ nhớ.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, mở <b>Giám sát hoạt động</b>, bấm <b>CPU</b> rồi đọc Hệ thống, Người dùng, Nhàn rỗi ở cuối cửa sổ. Muốn liếc '
          'nhanh, chọn <b>Cửa sổ → Lịch sử CPU</b> hoặc <b>Xem → Biểu tượng Dock</b>. Muốn số luôn nằm trên menu bar, thêm tiện ích của Mintbar.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Thấy ở đâu</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Giám sát hoạt động, CPU và Bộ nhớ</td><td>Cửa sổ đầy đủ, có mọi app</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Cửa sổ Sử dụng CPU, Lịch sử CPU</td><td>Một cửa sổ nhỏ riêng</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Icon Dock</td><td>Icon Giám sát hoạt động trên Dock</td><td>Có sẵn, cần để Giám sát hoạt động mở</td></tr>\n'
          '<tr><td>Tiện ích của Mintbar</td><td>Con số luôn hiện trên menu bar</td><td>Tidymint, Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="giam-sat">Xem CPU trong Giám sát hoạt động</h2>\n'
          '<p>Giám sát hoạt động là chỗ bắt đầu. App liệt kê mọi ứng dụng và quá trình chạy nền, kèm phần bộ xử lý mỗi thứ đang dùng.</p>\n'
          '<ol>\n'
          '<li>Nhấn <kbd>⌘</kbd> <kbd>Space</kbd>, gõ <b>Giám sát hoạt động</b> rồi nhấn <kbd>Return</kbd>.</li>\n'
          '<li>Bấm <b>CPU</b> ở đầu cửa sổ.</li>\n'
          '<li>Bấm vào tiêu đề cột phần trăm CPU để xếp app bận nhất lên đầu.</li>\n'
          '<li>Đọc các số ở cuối cửa sổ: <b>Hệ thống</b>, <b>Người dùng</b>, <b>Nhàn rỗi</b>.</li>\n'
          '</ol>\n'
          '<p><b>Hệ thống</b> là phần macOS đang dùng, <b>Người dùng</b> là phần các app bạn mở đang dùng, <b>Nhàn rỗi</b> là phần còn trống. Theo Apple, phần lớn thời gian bộ xử lý chỉ dùng một '
          'phần nhỏ công suất.</p>\n'
          '<p>Muốn đóng app đang bận, chọn app, bấm nút <b>Dừng</b> ở góc trên bên trái rồi chọn <b>Thoát</b>. <b>Bắt buộc Thoát</b> đóng ngay và có thể làm mất phần chưa lưu.</p>\n'
          '<p>Nếu cả máy đều chậm chứ không riêng một app, xem <a href="{HOME}mac-chay-cham/">Mac chạy chậm thì kiểm tra những gì</a>.</p>\n'
          '\n'
          '<h2 id="lien-tuc">Để CPU luôn trong tầm mắt: cửa sổ hoặc Dock</h2>\n'
          '<p>Không cần mở cả cửa sổ lớn để theo dõi bộ xử lý. Giám sát hoạt động có hai cách xem gọn hơn.</p>\n'
          '<ul>\n'
          '<li><b>Cửa sổ → Sử dụng CPU</b> cho thấy hoạt động lúc này. <b>Cửa sổ → Lịch sử CPU</b> cho thấy hoạt động gần đây.</li>\n'
          '<li><b>Xem → Biểu tượng Dock</b>, rồi chọn tuỳ chọn Hiển thị CPU bạn muốn: icon Giám sát hoạt động trên Dock thành biểu đồ chạy liên tục.</li>\n'
          '</ul>\n'
          '<p>Cả hai cách chỉ chạy khi Giám sát hoạt động đang mở. Có màn hình thứ hai thì để cửa sổ Lịch sử CPU nằm bên đó: xem <a href="{HOME}doi-cua-so-sang-man-hinh-khac-mac/">cách đổi cửa sổ '
          'sang màn hình khác trên Mac</a>.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> chọn <b>Xem → Tần suất cập nhật</b> để đặt bao lâu Giám sát hoạt động làm mới số một lần. Apple lưu ý cập nhật dày hơn có thể ảnh hưởng hiệu suất chung, '
          'nên chỉ đặt ngắn lúc cần soi.</p></div>\n'
          '\n'
          '<h2 id="bo-nho">Xem mức dùng bộ nhớ</h2>\n'
          '<ol>\n'
          '<li>Trong Giám sát hoạt động, bấm <b>Bộ nhớ</b>.</li>\n'
          '<li>Nhìn đồ thị <b>Áp lực Bộ nhớ</b> ở cuối cửa sổ.</li>\n'
          '</ol>\n'
          '<p>Màu xanh lục: máy đang dùng RAM hiệu quả. Màu vàng: về sau máy có thể cần thêm RAM. Màu đỏ: máy cần thêm RAM. Apple cũng nói bộ nhớ trống không nhất thiết làm máy chạy tốt hơn, nên <a '
          'href="{HOME}giai-phong-ram-mac/">app xả RAM hiếm khi giúp được</a>.</p>\n'
          '<h3>Xem cả mạng</h3>\n'
          '<p>Bấm <b>Mạng</b> để xem dữ liệu đã nhận, đã gửi, kèm số mỗi giây. Đây là cách nhanh để tìm app cứ tải lên hay tải xuống liên tục.</p>\n'
          '\n'
          '<h2 id="menu-bar">Hiện CPU, RAM trên menu bar</h2>\n'
          '<p>Cài đặt Thanh menu của Apple có Wi-Fi, Pin, Âm thanh và nhiều mục khác, nhưng không có CPU hay bộ nhớ (xem <a href="{HOME}tuy-chinh-thanh-menu-mac/">cách tuỳ chỉnh menu bar trên '
          'Mac</a>). Mintbar, phần gom icon menu bar của Tidymint, thêm các số này thành tiện ích: con số chạy liên tục cạnh các icon khác.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, chọn <b>Công cụ → Mintbar</b>, bấm <b>Bật Mintbar</b>.</li>\n'
          '<li>Trên macOS 27, cho phép Trợ năng và Ghi màn hình cho Tidymint khi được hỏi.</li>\n'
          '<li>Mở mục <b>Tiện ích</b>, bấm <b>+ CPU</b>, <b>+ Bộ nhớ</b> hoặc <b>+ Mạng</b>.</li>\n'
          '<li>Với mỗi tiện ích, chọn icon hay chữ, và bao lâu cập nhật một lần: 1, 2, 5 hoặc 10 giây.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintbar.jpg" alt="Trang Mintbar của Tidymint: các app có icon trên menu bar, hai nhóm, và mục Tiện ích ở cuối trang" width="1600" height="1079" '
          'loading="lazy"><figcaption>Trang Mintbar của Tidymint: các app có icon trên menu bar, hai nhóm, và mục Tiện ích ở cuối trang.</figcaption></figure>\n'
          '<p>Tiện ích CPU hiện phần trăm đang dùng, tính chung mọi nhân; bộ nhớ hiện dung lượng đã dùng; mạng hiện tốc độ tải xuống và tải lên. Bấm vào tiện ích để xem chi tiết, gọi tên như Giám '
          'sát hoạt động: Hệ thống và Người dùng, hoặc Bộ nhớ app, Wired, Đã nén, File đệm, Swap đã dùng và áp lực bộ nhớ. Cuối menu có nút <b>Mở Giám sát hoạt động</b>.</p>\n'
          '<p>Số CPU chuyển vàng từ 60%, đỏ từ 80%, chỉ khi ở mức đó liền 10 giây; số bộ nhớ chuyển vàng rồi đỏ theo áp lực bộ nhớ. Tiện ích tạm dừng khi màn hình ngủ hoặc máy đang khoá. Kéo một '
          'tiện ích thả vào tiện ích khác để gộp thành một ô.</p>\n'
          '<p>Tiện ích nằm trong Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói.</p>\n',
  'faq': [('Xem mức dùng CPU trên Mac ở đâu?',
           'Mở Giám sát hoạt động bằng Command và phím Space, rồi bấm CPU. Xếp theo cột phần trăm CPU để thấy app bận nhất, và đọc Hệ thống, Người dùng, Nhàn rỗi ở cuối cửa sổ để biết cả máy.'),
          ('Có hiện CPU trên thanh menu Mac được không?',
           'Chỉ với macOS thì không: cài đặt Thanh menu không có mục CPU. Giám sát hoạt động có thể hiện CPU trên icon Dock thay vào đó. Muốn số CPU, bộ nhớ, mạng nằm trên menu bar, dùng tiện ích '
           'của Mintbar trong Tidymint.'),
          ('Hệ thống, Người dùng, Nhàn rỗi nghĩa là gì?',
           'Hệ thống là phần bộ xử lý các quá trình của macOS đang dùng. Người dùng là phần các app bạn mở và quá trình do chúng mở đang dùng. Nhàn rỗi là phần chưa được dùng tới lúc đó.'),
          ('Xem mức dùng RAM trên Mac thế nào?',
           'Trong Giám sát hoạt động, bấm Bộ nhớ và nhìn đồ thị Áp lực Bộ nhớ. Xanh lục là ổn, vàng là về sau máy có thể cần thêm RAM, đỏ là máy đang cần thêm RAM ngay lúc này.')],
  'sources': [('Apple: Xem hoạt động của CPU trong Giám sát hoạt động', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr43452/mac'),
              ('Apple: Thoát khỏi ứng dụng hoặc quá trình trong Giám sát hoạt động', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr1002/mac'),
              ('Apple: Thay đổi tần suất cập nhật thông tin trong Giám sát hoạt động', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr2224/mac'),
              ('Apple: Kiểm tra xem máy Mac có cần thêm RAM không', 'https://support.apple.com/vi-vn/guide/activity-monitor/actmntr34865/mac'),
              ('Apple: Thay đổi cài đặt Thanh menu trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlad96d366/mac'),
              ('Apple: Phím tắt trên máy Mac', 'https://support.apple.com/vi-vn/102650')],
  'related': [],
  'more': [('App giải phóng RAM có giúp Mac không?', '{HOME}giai-phong-ram-mac/', 'Áp lực bộ nhớ nói gì, và cách nào giúp thật.'),
           ('Cách tuỳ chỉnh thanh menu trên Mac', '{HOME}tuy-chinh-thanh-menu-mac/', 'Chọn, đổi chỗ và ẩn icon menu bar.'),
           ('Mẹo Mintbar, có clip ngắn', '{HOME}meo-mintbar/', 'Mở nhóm, tiện ích, phím tắt, trong clip ngắn.'),            ('Gom icon thanh menu Mac bằng Mintbar', '{HOME}mintbar-gon-thanh-menu-mac/', 'Gom icon theo nhóm, bấm là mở.'),
           ('So sánh app gọn menu bar: Bartender, Ice, Hidden Bar', '{HOME}app-gon-thanh-menu-mac/', 'Các app gọn menu bar đặt cạnh nhau.')],
  'alt': 'show-cpu-memory-menu-bar-mac'},
 {'lang': 'en',
  'slug': 'move-window-to-another-monitor-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '3 min read',
  'layout': 'A',
  'title': 'Move a Window to Another Monitor on Mac (2026) | Tidymint',
  'desc': 'Move a window to another monitor on Mac: drag it by the title bar across an extended desktop, or press one Mintangle shortcut to send it to the next display.',
  'crumb': 'Move a window to another monitor',
  'h1': 'How to Move a Window to Another Monitor on Mac',
  'dek': "Send a window from your Mac's screen to an external monitor and back. Drag it across with the mouse, or press one shortcut with Mintangle. Two ways, and how to set up your displays first.",
  'side': 'Send any window to the next display with one key.',
  'tldr': '',
  'toc': [('drag', 'Drag the window across'), ('mintangle', 'Send it with one key in Mintangle'), ('faq', 'FAQ')],
  'howto': ('Move a window to another monitor on Mac',
            ['Open System Settings, Displays, and set the external display to extend your desktop.',
             'Drag the window by its title bar toward the other display.',
             'Keep dragging across the edge of the screen, then let go.']),
  'body': '\n'
          '<p>You plug in a second monitor, and every window still opens on the laptop screen. Moving each one across is quick once the displays are set up the right way.</p>\n'
          '<p class="answer"><b>The short answer:</b> drag the window by its title bar across the edge of the screen onto the other display. Your displays need to extend the desktop, not mirror it: '
          'check <b>System Settings → Displays</b>. With Mintangle, press <kbd>⌃⌥⌘→</kbd> to send the front window to the next display.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Way</th><th>How</th><th>Note</th></tr>\n'
          '<tr><td>Drag by the title bar</td><td>Mouse or trackpad</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Displays settings, Arrange</td><td>Sets where each display sits</td><td>Built into macOS</td></tr>\n'
          '<tr><td>Mintangle, Next display</td><td><kbd>⌃⌥⌘→</kbd> and <kbd>⌃⌥⌘←</kbd></td><td>Tidymint, Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="drag">Drag the window across</h2>\n'
          "<p>This works with any window that can be moved, and needs nothing extra. Apple notes that some windows can't be moved.</p>\n"
          '<ol>\n'
          '<li>Choose <b>Apple menu → System Settings</b>, click <b>Displays</b>, click the external display and use the <b>Use as</b> menu to extend your desktop.</li>\n'
          '<li>Drag the window by its title bar toward the other display.</li>\n'
          '<li>Keep going past the edge of the screen, then let go.</li>\n'
          '</ol>\n'
          '<p>If your Mac feels slow while you move windows around, see <a href="{HOME}mac-running-slow/">what to check when your Mac is running slow</a>.</p>\n'
          '<h3>Line up the displays</h3>\n'
          '<p>In <b>System Settings → Displays</b>, <b>Arrange</b> sets the position of the displays and of the menu bar. Place the display icons the way the screens sit on your desk. Arrange only '
          'appears when an external display is connected. To choose what sits in the menu bar itself, see <a href="{HOME}customize-menu-bar-mac/">how to customize the menu bar on Mac</a>.</p>\n'
          '\n'
          '<h2 id="mintangle">Send it with one key in Mintangle</h2>\n'
          "<p>Apple's window tiling shortcuts move a window within its own display. Mintangle, the window tool in Tidymint, adds one key to send the front window to the next display.</p>\n"
          '<ol>\n'
          '<li>In Tidymint, choose <b>Tools → Mintangle</b> and click <b>Turn on and grant permission</b>, then allow Accessibility.</li>\n'
          '<li>Click the window you want to move.</li>\n'
          '<li>Press <kbd>⌃⌥⌘→</kbd> for <b>Next display</b>, or <kbd>⌃⌥⌘←</kbd> for <b>Previous display</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintangle.jpg" alt="The Mintangle page in Tidymint: every shortcut with its key, and the Displays group at the bottom" width="1600" height="1079" '
          'loading="lazy"><figcaption>The Mintangle page in Tidymint: every shortcut with its key, and the Displays group at the bottom.</figcaption></figure>\n'
          '<p>A window you snapped to a half or a corner lands in the same spot on the next display. Any other window keeps its size and place, made smaller if the next display is smaller. With one '
          'display connected, Mintangle tells you so and leaves the window where it is.</p>\n'
          '<div class="ptip"><p><b>Pro tip:</b> under <b>Pressing the same shortcut again</b>, choose <b>Jump to the next display</b>. Then pressing <kbd>⌃⌥←</kbd> twice moves the window to the '
          'display on the left.</p></div>\n'
          '<p>Moving windows between displays is part of Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. Halves, corners and drag to an edge stay free; see <a '
          'href="{HOME}mintangle-window-tiling-mac/">how to split screen on Mac</a>.</p>\n',
  'faq': [('How do I move a window to another monitor on Mac?',
           'Set your displays to extend the desktop in System Settings, Displays. Then drag the window by its title bar across the edge of the screen onto the other monitor, and let go.'),
          ('Is there a keyboard shortcut to move a window to another display?',
           "Apple's window tiling shortcuts arrange a window within its own display, and Apple lists none for another display. Mintangle adds Control-Option-Command-Right Arrow for the next display "
           'and Left Arrow for the previous one.'),
          ("Why can't I drag a window to my second monitor?",
           "Check System Settings, Displays: if the displays mirror each other, both show the same desktop, so set the external one to extend it instead. Apple also notes that some windows can't be "
           'moved at all.'),
          ('Does the window keep its size on the other display?',
           'When you drag it, yes. With Mintangle, a window snapped to a half or corner takes the same spot on the next display, and any other window keeps its size unless the next display is '
           'smaller.')],
  'sources': [('Apple: Move and arrange app windows on Mac', 'https://support.apple.com/guide/mac-help/mchlp2469/mac'),
              ('Apple: Extend or mirror your Mac desktop across multiple displays', 'https://support.apple.com/guide/mac-help/mchlb5f905a1/mac'),
              ('Apple: Displays settings on Mac', 'https://support.apple.com/guide/mac-help/mh40768/mac'),
              ('Apple: Window tiling icons and keyboard shortcuts', 'https://support.apple.com/guide/mac-help/mchl9674d0b0/mac'),
              ('Apple: Allow accessibility apps to access your Mac', 'https://support.apple.com/guide/mac-help/mh43185/mac')],
  'related': [],
  'more': [('How to split screen on Mac', '{HOME}mintangle-window-tiling-mac/', 'Two windows side by side, with one key.'),            ('Mintangle tips, with short clips', '{HOME}mintangle-tips/', 'Halves, corners, thirds, in short clips.'),
           ('Rectangle vs Magnet: window managers compared', '{HOME}window-manager-mac/', 'Window apps for Mac, side by side.'),
           ('How to customize the menu bar on Mac', '{HOME}customize-menu-bar-mac/', 'Choose, move and hide menu bar icons.'),
           ('Drag and drop not working on Mac', '{HOME}drag-and-drop-not-working-mac/', 'What to check when dragging stops working.')],
  'alt': 'doi-cua-so-sang-man-hinh-khac-mac'},
 {'lang': 'vi',
  'slug': 'doi-cua-so-sang-man-hinh-khac-mac',
  'topic': 'start',
  'date': '2026-12-18',
  'read': '3 phút đọc',
  'layout': 'A',
  'title': 'Đổi cửa sổ sang màn hình khác trên Mac (2026) | Tidymint',
  'desc': 'Đổi cửa sổ sang màn hình khác trên Mac: kéo thanh tiêu đề qua màn hình nền mở rộng, hoặc nhấn một phím tắt của Mintangle để đưa sang màn hình kế tiếp.',
  'crumb': 'Đổi cửa sổ sang màn hình khác',
  'h1': 'Cách đổi cửa sổ sang màn hình khác trên Mac',
  'dek': 'Đưa cửa sổ từ màn hình máy Mac sang màn hình rời và ngược lại. Kéo bằng chuột, hoặc nhấn một phím tắt với Mintangle. Hai cách, và cách cài đặt màn hình trước.',
  'side': 'Đưa cửa sổ sang màn hình kế tiếp bằng một phím.',
  'tldr': '',
  'toc': [('keo', 'Kéo cửa sổ sang'), ('mintangle', 'Đổi bằng một phím với Mintangle'), ('faq', 'Câu hỏi thường gặp')],
  'howto': ('Đổi cửa sổ sang màn hình khác trên Mac',
            ['Mở Cài đặt hệ thống, Màn hình, đặt màn hình rời ở chế độ mở rộng màn hình nền.', 'Kéo cửa sổ bằng thanh tiêu đề về phía màn hình kia.', 'Kéo tiếp qua mép màn hình rồi thả.']),
  'body': '\n'
          '<p>Bạn cắm thêm màn hình rời, mà cửa sổ nào cũng vẫn mở trên màn hình laptop. Cài đặt màn hình đúng một lần, việc đưa từng cửa sổ sang chỉ mất một giây.</p>\n'
          '<p class="answer"><b>Trả lời ngắn:</b> kéo cửa sổ bằng thanh tiêu đề qua mép màn hình sang màn hình kia. Hai màn hình cần mở rộng màn hình nền, không phản chiếu: kiểm tra ở <b>Cài đặt hệ '
          'thống → Màn hình</b>. Với Mintangle, nhấn <kbd>⌃⌥⌘→</kbd> để đưa cửa sổ phía trước sang màn hình kế tiếp.</p>\n'
          '<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Làm thế nào</th><th>Ghi chú</th></tr>\n'
          '<tr><td>Kéo thanh tiêu đề</td><td>Chuột hoặc bàn di chuột</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Cài đặt Màn hình, Sắp xếp</td><td>Đặt vị trí từng màn hình</td><td>Có sẵn trong macOS</td></tr>\n'
          '<tr><td>Mintangle, sang màn hình kế tiếp</td><td><kbd>⌃⌥⌘→</kbd> và <kbd>⌃⌥⌘←</kbd></td><td>Tidymint, Plus</td></tr></table></div>\n'
          '\n'
          '<h2 id="keo">Kéo cửa sổ sang</h2>\n'
          '<p>Cách này dùng được với mọi cửa sổ di chuyển được, không cần cài thêm gì. Apple lưu ý có một số cửa sổ không di chuyển được.</p>\n'
          '<ol>\n'
          '<li>Chọn <b>menu Apple → Cài đặt hệ thống</b>, bấm <b>Màn hình</b>, bấm tên màn hình rời rồi dùng menu <b>Sử dụng làm</b> để mở rộng màn hình nền.</li>\n'
          '<li>Kéo cửa sổ bằng thanh tiêu đề về phía màn hình kia.</li>\n'
          '<li>Kéo tiếp qua mép màn hình rồi thả.</li>\n'
          '</ol>\n'
          '<p>Nếu máy ì ạch khi bạn kéo cửa sổ qua lại, xem <a href="{HOME}mac-chay-cham/">Mac chạy chậm thì kiểm tra những gì</a>.</p>\n'
          '<h3>Xếp vị trí các màn hình</h3>\n'
          '<p>Trong <b>Cài đặt hệ thống → Màn hình</b>, mục <b>Sắp xếp</b> đặt vị trí của các màn hình và của menu bar. Đặt icon màn hình đúng như màn hình thật trên bàn. Mục Sắp xếp chỉ hiện khi có '
          'màn hình rời đang cắm. Muốn chọn thứ gì nằm trên menu bar, xem <a href="{HOME}tuy-chinh-thanh-menu-mac/">cách tuỳ chỉnh menu bar trên Mac</a>.</p>\n'
          '\n'
          '<h2 id="mintangle">Đổi bằng một phím với Mintangle</h2>\n'
          '<p>Phím tắt xếp cửa sổ của Apple chỉ dời cửa sổ trong màn hình của nó. Mintangle, phần xếp cửa sổ của Tidymint, thêm một phím để đưa cửa sổ phía trước sang màn hình kế tiếp.</p>\n'
          '<ol>\n'
          '<li>Trong Tidymint, chọn <b>Công cụ → Mintangle</b>, bấm <b>Bật và cấp quyền</b>, rồi cho phép Trợ năng.</li>\n'
          '<li>Bấm vào cửa sổ muốn đổi.</li>\n'
          '<li>Nhấn <kbd>⌃⌥⌘→</kbd> để <b>Sang màn hình thật kế tiếp</b>, hoặc <kbd>⌃⌥⌘←</kbd> để <b>Về màn hình thật trước</b>.</li>\n'
          '</ol>\n'
          '<figure class="fig-app wide"><img src="../mintangle.jpg" alt="Trang Mintangle của Tidymint: mọi phím tắt kèm phím, nhóm Màn hình thật ở cuối" width="1600" height="1079" '
          'loading="lazy"><figcaption>Trang Mintangle của Tidymint: mọi phím tắt kèm phím, nhóm Màn hình thật ở cuối.</figcaption></figure>\n'
          '<p>Cửa sổ bạn đã xếp vào một nửa hay một góc sẽ nằm đúng chỗ đó ở màn hình kế tiếp. Cửa sổ khác giữ nguyên cỡ và vị trí, chỉ thu nhỏ lại nếu màn hình kế tiếp nhỏ hơn. Khi máy chỉ nối một '
          'màn hình, Mintangle báo cho bạn và để cửa sổ yên chỗ cũ.</p>\n'
          '<div class="ptip"><p><b>Mẹo:</b> ở mục <b>Bấm một phím tắt nhiều lần liền</b>, chọn <b>Nhảy sang màn hình bên cạnh</b>. Khi đó nhấn <kbd>⌃⌥←</kbd> hai lần là cửa sổ sang màn hình bên '
          'trái.</p></div>\n'
          '<p>Đổi cửa sổ giữa các màn hình nằm trong Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. Nửa màn hình, góc và kéo vào mép vẫn miễn phí; xem <a '
          'href="{HOME}mintangle-xep-cua-so-mac/">cách chia đôi màn hình MacBook</a>.</p>\n',
  'faq': [('Làm sao đổi cửa sổ sang màn hình khác trên Mac?',
           'Đặt hai màn hình ở chế độ mở rộng màn hình nền trong Cài đặt hệ thống, Màn hình. Sau đó kéo cửa sổ bằng thanh tiêu đề qua mép màn hình sang màn hình kia rồi thả ra.'),
          ('Có phím tắt đổi cửa sổ sang màn hình khác không?',
           'Phím tắt xếp cửa sổ của Apple chỉ xếp trong màn hình hiện tại, không có phím sang màn hình khác. Mintangle thêm Control, Option, Command và mũi tên phải cho màn hình kế tiếp, mũi tên '
           'trái cho màn hình trước.'),
          ('Vì sao không kéo được cửa sổ sang màn hình thứ hai?',
           'Mở Cài đặt hệ thống, Màn hình: nếu hai màn hình đang phản chiếu thì cả hai hiện cùng màn hình nền, hãy chuyển màn hình rời sang mở rộng. Apple cũng lưu ý một số cửa sổ không di chuyển '
           'được.'),
          ('Cửa sổ có giữ nguyên cỡ ở màn hình kia không?',
           'Khi kéo bằng tay thì có. Với Mintangle, cửa sổ đã xếp vào một nửa hay một góc sẽ vào đúng chỗ đó ở màn hình kế tiếp, cửa sổ khác giữ nguyên cỡ trừ khi màn hình kế tiếp nhỏ hơn.')],
  'sources': [('Apple: Di chuyển và sắp xếp các cửa sổ ứng dụng trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchlp2469/mac'),
              ('Apple: Mở rộng hoặc phản chiếu màn hình nền máy Mac trên nhiều màn hình', 'https://support.apple.com/vi-vn/guide/mac-help/mchlb5f905a1/mac'),
              ('Apple: Cài đặt Màn hình trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mh40768/mac'),
              ('Apple: Biểu tượng và phím tắt xếp cửa sổ trên máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mchl9674d0b0/mac'),
              ('Apple: Cho phép ứng dụng trợ năng truy cập vào máy Mac', 'https://support.apple.com/vi-vn/guide/mac-help/mh43185/mac')],
  'related': [],
  'more': [('Cách chia đôi màn hình MacBook bằng một phím', '{HOME}mintangle-xep-cua-so-mac/', 'Hai cửa sổ cạnh nhau, chỉ một phím.'),            ('Mẹo Mintangle, có clip ngắn', '{HOME}meo-mintangle/', 'Nửa màn hình, góc, chia ba, trong clip ngắn.'),
           ('So sánh app xếp cửa sổ Mac: Rectangle, Magnet', '{HOME}app-xep-cua-so-mac/', 'Các app xếp cửa sổ đặt cạnh nhau.'),
           ('Cách tuỳ chỉnh thanh menu trên Mac', '{HOME}tuy-chinh-thanh-menu-mac/', 'Chọn, đổi chỗ và ẩn icon menu bar.'),
           ('Kéo thả không được trên Mac', '{HOME}keo-tha-khong-duoc-mac/', 'Kiểm tra gì khi kéo thả ngừng hoạt động.')],
  'alt': 'move-window-to-another-monitor-mac'}])

# --- Mintdrop tips, layout C (after Dropover Tips, context/61 §4). Clips recorded on the real app 18/12/2026 (EN UI).
GUIDES.append(dict(
  lang="en", slug="mintdrop-tips", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mintdrop Tips: Get More Out of the Drop Shelf | Tidymint",
  desc="Short clips of Mintdrop on a real Mac: shake to open the shelf, press ⌃⌥S, drag every file out at once, undo a wrong drop and convert HEIC to JPEG.",
  crumb="Mintdrop tips",
  h1="Get more out of Mintdrop.",
  dek="A closer look at the small details that make the shelf quicker to use every day. Each clip shows the real app.",
  groups=[
   ("opening", "Opening the shelf.", "Shake while dragging, or press a shortcut.", [
     ("Shake while dragging", "Drag files in Finder and shake the pointer. The shelf opens right under it, ready for the drop.",
      "<p>Keep holding the files: shake a few times, wait for the shelf, then let go over it.</p><p>Shaking counts only while files are being dragged, so ordinary mouse moves never open it. To turn it off, use <b>Shake while dragging</b> on the Mintdrop page.</p>",
      "mintdrop/shake-open-shelf-en.mp4", False),
     ("Keyboard shortcut", "Press <kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd> to show or hide the shelf without dragging anything.",
      "<p>To pick other keys, click the shortcut on the Mintdrop page and press the new keys. Esc cancels, Delete goes back to ⌃⌥S.</p><p>If another app already uses the keys, the Mintdrop page says so. Free them there, or open the shelf by shaking.</p>",
      "mintdrop/shortcut-open-en.mp4", False),
   ]),
   ("dragging-out", "Dragging files out.", "Take one file, a few, or the whole shelf where it belongs.", [
     ("Drag the whole shelf", "Drag the <b>Drag all</b> bar to a folder or an app to take every file in one move.",
      "<p>On the free shelf you drag files out one at a time. Plus drags the whole group at once, for example into a new email.</p><p>Move or copy works as in Finder: a folder on the same disk moves the files, another disk copies them, and holding Option copies.</p>",
      "mintdrop/drag-all-out-en.mp4", True),
     ("Undo a wrong drop", "Dropped files in the wrong folder? Click <b>Undo</b> at the bottom of the shelf.",
      "<p>The files go back where they were and back on the shelf. Click again to step further back.</p><p>The free version remembers until you quit Tidymint; Plus keeps it after that. Undo never overwrites a file that now has the same name.</p>",
      "mintdrop/undo-en.mp4", False),
     ("Select several files", "Select rows as in Finder: <kbd>⌘</kbd>-click adds one, <kbd>Shift</kbd>-click picks a range, <kbd>⌘</kbd><kbd>A</kbd> selects all.",
      "<p>Drag on the empty part of the list to draw a selection box. <kbd>Esc</kbd> clears the selection.</p><p>Press <kbd>⌘</kbd><kbd>⌫</kbd> to take the selected rows off the shelf. The files are not deleted.</p>",
      None, False),
   ]),
   ("quick-actions", "Quick actions.", "Fix files on the shelf before you send them.", [
     ("Convert images", "Turn HEIC photos into JPEG, PNG, WebP or AVIF right on the shelf.",
      "<p>Open <b>Quick actions › Convert image to</b> and pick a format. Tidymint writes the new files next to the originals and adds them to the shelf, with Undo.</p>",
      "mintdrop/convert-heic-jpeg-en.mp4", True),
     ("More quick actions", "Resize images, copy text from an image, remove location and camera details, merge into one PDF or compress into a .zip.",
      "<p>PDFs can be compressed, and videos compressed to MP4. <b>My actions</b> runs a shortcut or a script of your own on the files of the shelf.</p>",
      None, True),
   ]),
   ("tidying", "Tidying the shelf.", "Clear it, hide it, or look inside.", [
     ("Clear the shelf", "Click <b>✕</b> to empty the shelf and close it. The files stay where they are.",
      "<p>The shelf only remembers where files are, so clearing it never touches the files themselves.</p>",
      "mintdrop/clear-shelf-en.mp4", False),
     ("Take one file off", "Click the minus next to a row to take that file off the shelf. The file is not deleted.",
      "<p>To take several at once, select them and press <kbd>⌘</kbd><kbd>⌫</kbd>.</p>", None, False),
     ("Hide the shelf", "Press <kbd>⌘</kbd><kbd>W</kbd> to hide the shelf. Its files stay on it.",
      "<p>Bring it back with <kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd> or by shaking while you drag.</p>", None, False),
     ("Quick Look", "Select a file on the shelf and press <kbd>Space</kbd> to preview it. Double-click opens it.",
      "<p>Photos, videos and PDFs also show a thumbnail on the shelf.</p>", None, False),
   ]),
  ],
  box=("Mintdrop is part of Tidymint", "The shelf with up to 5 files is free. Plus removes the limit and adds dragging all at once and quick actions.", "See Mintdrop Plus", "{HOME}plus/"),
  more=[("How Mintdrop works", "{HOME}mintdrop-drop-shelf-mac/", "Turn it on, open the shelf, move or copy, privacy."),
        ("Mintclip tips", "{HOME}mintclip-tips/", "Short clips of the clipboard history: search, paste, pin."),
        ("Drop shelf apps compared", "{HOME}drop-shelf-apps-mac/", "Mintdrop, Dropover and Yoink side by side."),
        ("Drag and drop not working on Mac", "{HOME}drag-and-drop-not-working-mac/", "What to check when dragging files fails."),
        ("Convert HEIC to JPG on Mac", "{HOME}convert-heic-to-jpg-mac/", "Preview, Photos, or one drop on the shelf."),
        ("Combine PDF files on Mac", "{HOME}combine-pdf-mac/", "Preview, or one PDF from the shelf.")],
  alt="meo-mintdrop",
))

GUIDES.append(dict(
  lang="vi", slug="meo-mintdrop", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mẹo dùng Mintdrop, kệ thả file trên Mac | Tidymint",
  desc="Clip ngắn quay Mintdrop trên Mac thật: lắc chuột để mở kệ, nhấn ⌃⌥S, kéo cả kệ ra một lần, hoàn tác khi thả nhầm và đổi ảnh HEIC sang JPEG ngay trên kệ.",
  crumb="Mẹo Mintdrop",
  h1="Dùng Mintdrop thạo hơn.",
  dek="Xem kỹ những chi tiết nhỏ giúp chiếc kệ tiện hơn mỗi ngày. Mỗi clip quay trên app thật.",
  groups=[
   ("mo-ke", "Mở kệ.", "Lắc chuột khi kéo file, hoặc bấm phím tắt.", [
     ("Lắc chuột khi kéo", "Kéo file trong Finder rồi lắc chuột. Kệ mở ngay dưới con trỏ, sẵn sàng nhận file.",
      "<p>Giữ chuột suốt lúc kéo: lắc vài lần, chờ kệ hiện, rồi thả file lên kệ.</p><p>Chỉ tính là lắc khi đang kéo file, nên rê chuột bình thường không mở kệ. Muốn tắt, bỏ chọn <b>Lắc chuột khi kéo file</b> trên trang Mintdrop.</p>",
      "mintdrop/shake-open-shelf-vi.mp4", False),
     ("Phím tắt", "Nhấn <kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd> để hiện hoặc ẩn kệ, không cần kéo gì.",
      "<p>Muốn đổi phím, bấm vào phím tắt trên trang Mintdrop rồi nhấn phím mới. Esc để huỷ, Delete để về ⌃⌥S.</p><p>Nếu app khác đang dùng tổ hợp này, trang Mintdrop sẽ báo. Bỏ phím đó ở app kia, hoặc mở kệ bằng cách lắc chuột.</p>",
      "mintdrop/shortcut-open-vi.mp4", False),
   ]),
   ("keo-file-ra", "Kéo file ra.", "Một file, vài file hay cả kệ, kéo thẳng tới chỗ cần.", [
     ("Kéo cả kệ", "Kéo thanh <b>Kéo cả … mục đi</b> vào một thư mục hay một app để mang hết file đi trong một lần.",
      "<p>Kệ miễn phí kéo từng file một. Plus kéo cả nhóm một lần, ví dụ thả vào một email mới.</p><p>Chuyển hay sao chép giống hệt Finder: thả vào thư mục cùng ổ thì chuyển, sang ổ khác thì sao chép, giữ Option khi thả thì sao chép.</p>",
      "mintdrop/drag-all-out-vi.mp4", True),
     ("Hoàn tác khi thả nhầm", "Thả nhầm thư mục? Bấm <b>Hoàn tác</b> ở dòng cuối kệ.",
      "<p>File về lại chỗ cũ và trở lại kệ. Bấm tiếp để lùi thêm một bước.</p><p>Bản miễn phí nhớ tới khi bạn thoát Tidymint, Plus nhớ cả sau đó. Hoàn tác không ghi đè file đang có cùng tên.</p>",
      "mintdrop/undo-vi.mp4", False),
     ("Chọn nhiều file", "Chọn như trong Finder: <kbd>⌘</kbd> + bấm để thêm một file, <kbd>Shift</kbd> + bấm để chọn một dải, <kbd>⌘</kbd><kbd>A</kbd> để chọn hết.",
      "<p>Kéo trên phần trống của danh sách để khoanh vùng chọn. <kbd>Esc</kbd> bỏ chọn.</p><p>Nhấn <kbd>⌘</kbd><kbd>⌫</kbd> để bỏ các dòng đã chọn khỏi kệ. File không bị xoá.</p>",
      None, False),
   ]),
   ("lam-nhanh", "Làm nhanh.", "Sửa file ngay trên kệ trước khi gửi đi.", [
     ("Đổi định dạng ảnh", "Đổi ảnh HEIC sang JPEG, PNG, WebP hoặc AVIF ngay trên kệ.",
      "<p>Mở <b>Làm nhanh › Đổi định dạng ảnh</b> rồi chọn định dạng. Tidymint ghi file mới cạnh file gốc và thêm vào kệ, có Hoàn tác.</p>",
      "mintdrop/convert-heic-jpeg-vi.mp4", True),
     ("Các việc làm nhanh khác", "Đổi cỡ ảnh, lấy chữ từ ảnh, xoá vị trí và thông tin máy chụp, gộp thành một PDF hoặc nén thành một .zip.",
      "<p>Còn nén PDF và nén video sang MP4. <b>Hành động của tôi</b> chạy phím tắt hoặc script của riêng bạn với file trên kệ.</p>",
      None, True),
   ]),
   ("don-ke", "Dọn kệ.", "Xoá hết, ẩn đi, hoặc xem nhanh bên trong.", [
     ("Dọn sạch kệ", "Bấm <b>✕</b> để xoá hết khỏi kệ và đóng lại. File vẫn nằm nguyên chỗ cũ.",
      "<p>Kệ chỉ nhớ file nằm ở đâu, nên dọn kệ không đụng tới file.</p>",
      "mintdrop/clear-shelf-vi.mp4", False),
     ("Bỏ một file", "Bấm dấu trừ cạnh một dòng để bỏ file đó khỏi kệ. File không bị xoá.",
      "<p>Muốn bỏ nhiều file, chọn chúng rồi nhấn <kbd>⌘</kbd><kbd>⌫</kbd>.</p>", None, False),
     ("Ẩn kệ", "Nhấn <kbd>⌘</kbd><kbd>W</kbd> để ẩn kệ. File vẫn còn trên kệ.",
      "<p>Mở lại bằng <kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd> hoặc lắc chuột khi kéo file.</p>", None, False),
     ("Xem nhanh", "Chọn một file trên kệ rồi nhấn <kbd>Space</kbd> để xem nhanh. Bấm đúp để mở file.",
      "<p>Ảnh, video và PDF còn hiện ảnh thu nhỏ ngay trên kệ.</p>", None, False),
   ]),
  ],
  box=("Mintdrop là một phần của Tidymint", "Kệ giữ tối đa 5 file là miễn phí. Plus bỏ giới hạn, thêm kéo cả kệ một lần và Làm nhanh.", "Xem Mintdrop Plus", "{HOME}plus/"),
  more=[("Cách dùng Mintdrop", "{HOME}mintdrop-ke-tha-file-mac/", "Bật kệ, mở kệ, chuyển hay sao chép, quyền riêng tư."),
        ("Mẹo Mintclip", "{HOME}meo-mintclip/", "Clip ngắn về lịch sử copy: tìm, dán, ghim."),
        ("So sánh app kệ thả file", "{HOME}app-ke-tha-file-mac/", "Mintdrop, Dropover và Yoink đặt cạnh nhau."),
        ("Kéo thả không được trên Mac", "{HOME}keo-tha-khong-duoc-mac/", "Kiểm tra gì khi kéo thả file không ăn."),
        ("Đổi HEIC sang JPG trên Mac", "{HOME}doi-heic-sang-jpg-mac/", "Xem trước, Ảnh, hoặc một lần thả lên kệ."),
        ("Gộp file PDF trên Mac", "{HOME}gop-file-pdf-mac/", "Xem trước, hoặc gộp ngay trên kệ.")],
  alt="mintdrop-tips",
))

# --- Mintclip tips, layout C (same frame as Mintdrop tips). Clips recorded 18/12/2026 on a Dev copy with a sample list.
GUIDES.append(dict(
  lang="en", slug="mintclip-tips", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mintclip Tips: Get More Out of Clipboard History | Tidymint",
  desc="Short clips of Mintclip on a real Mac: open the list with ⌃⌥V, search text even inside images, paste with one click, paste plain, pin and use ⌘1 to ⌘9.",
  crumb="Mintclip tips",
  h1="Get more out of Mintclip.",
  dek="A closer look at the small details that make your copy history quicker to use every day. Each clip shows the real app.",
  groups=[
   ("opening", "Opening the list.", "Press a shortcut or click the paperclip.", [
     ("Keyboard shortcut", "Press <kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd> to open the list from any app. The newest item is at the top.",
      "<p>Want other keys? On the Mintclip page, under Shortcut, click the keycap and type new keys.</p><p>Click outside, press <kbd>Esc</kbd> or <kbd>⌘</kbd><kbd>W</kbd> to close it.</p>",
      "mintclip/open-shortcut-en.mp4", False),
     ("Menu bar icon", "Click the paperclip icon in the menu bar to open the same list.",
      "<p>The icon appears once you turn Mintclip on in Tidymint, under <b>TOOLS › Mintclip</b>.</p>", None, False),
     ("Keep it beside your work", "Click the pin button next to the search field and the list stays open while you work.",
      "<p>Handy for filling in a long form. Grab the small bar at the top edge to move the list.</p>", None, False),
   ]),
   ("finding", "Finding what you copied.", "Search everything, even the text inside pictures.", [
     ("Type to search", "Start typing as soon as the list opens. Only the matching items stay.",
      "<p>Use the up and down arrows to select. The preview below shows the full content, the app you copied from and when.</p>",
      "mintclip/search-en.mp4", False),
     ("Text inside images", "Type a word that appears in a screenshot and the picture shows up.",
      "<p>macOS reads the text in images right on your Mac, in English and Vietnamese. Nothing is sent anywhere.</p>",
      "mintclip/text-in-image-en.mp4", False),
     ("Filters", "Show only Text, Link, File or Image, or use the filter button for an app, Today or Last 7 days.",
      "<p>A colour code like #2FD39F shows a colour dot beside it.</p>", None, False),
   ]),
   ("pasting", "Pasting.", "One click pastes straight into the app you're using.", [
     ("Click to paste", "Click an item, or select it and press <kbd>Return</kbd>. It goes straight into the app you were in, formatting kept.",
      "<p>Pasting directly needs Accessibility permission for Tidymint. Without it the item goes on the clipboard and you press <kbd>⌘</kbd><kbd>V</kbd> as usual.</p>",
      "mintclip/click-to-paste-en.mp4", False),
     ("Paste without formatting", "Hold <kbd>⌥</kbd> and click to paste plain text, without bold, links or colours.",
      "<p>A normal click keeps the formatting. The clip shows both: plain first, then with its bold and colour.</p>",
      "mintclip/paste-plain-en.mp4", True),
     ("Quick paste with ⌘1 to ⌘9", "With the list open, press <kbd>⌘</kbd><kbd>3</kbd> to paste the third item, and so on up to ⌘9.",
      "<p>Each row shows its number on the right, so you can see which key pastes what.</p>",
      "mintclip/quick-paste-en.mp4", True),
     ("Drag it out", "Drag an item out of the list. An image becomes a PNG file; text drops into another app's field.",
      "<p>A file item can go on the <a href=\"{HOME}mintdrop-tips/\">Mintdrop shelf</a> to gather it with other files.</p>", None, False),
   ]),
   ("keeping", "Keeping and removing.", "Pin what you reuse, delete what you don't.", [
     ("Pin what you use often", "Click the pin beside an item. It moves to the top and stays when older items go.",
      "<p>Click the pin again to unpin it.</p>",
      "mintclip/pin-en.mp4", True),
     ("Delete", "The X beside an item deletes it. The Delete menu at the bottom removes the last 15 minutes, the last hour, or everything.",
      "<p>You can also let Mintclip remove items on its own after 1 hour, 24 hours or 7 days.</p>", None, False),
     ("Pause for 10 minutes", "About to copy something private? Click <b>Pause 10 min</b> at the bottom of the list.",
      "<p>Mintclip already skips password managers such as Passwords, 1Password and Bitwarden, and any app you add to Ignored apps.</p>", None, True),
   ]),
  ],
  box=("Mintclip is part of Tidymint", "Keeping your last 100 items is free. Plus keeps 500 and adds pins, ⌘1 to ⌘9 and pasting without formatting.", "See Mintclip Plus", "{HOME}plus/"),
  more=[("How Mintclip works", "{HOME}mintclip-clipboard-history-mac/", "Turn it on, open the list, what it keeps and skips, privacy."),
        ("Clipboard managers compared", "{HOME}clipboard-managers-mac/", "Mintclip, Maccy, Paste and CopyClip side by side."),
        ("Paste without formatting on Mac", "{HOME}paste-without-formatting-mac/", "The built-in ways, app by app.")],
  alt="meo-mintclip",
))

GUIDES.append(dict(
  lang="vi", slug="meo-mintclip", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mẹo dùng Mintclip, lịch sử copy trên Mac | Tidymint",
  desc="Clip ngắn quay Mintclip trên Mac thật: mở danh sách bằng ⌃⌥V, tìm cả chữ trong ảnh, bấm là dán, dán không định dạng, ghim mục hay dùng và dán bằng ⌘1–⌘9.",
  crumb="Mẹo Mintclip",
  h1="Dùng Mintclip thạo hơn.",
  dek="Xem kỹ những chi tiết nhỏ giúp lịch sử copy tiện hơn mỗi ngày. Mỗi clip quay trên app thật.",
  groups=[
   ("mo-danh-sach", "Mở danh sách.", "Nhấn phím tắt hoặc bấm icon kẹp giấy.", [
     ("Phím tắt", "Nhấn <kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd> để mở danh sách từ app nào cũng được. Mục mới nhất ở trên cùng.",
      "<p>Muốn phím khác: trang Mintclip, mục Phím tắt, bấm vào ô phím rồi gõ phím mới.</p><p>Bấm ra ngoài, nhấn <kbd>Esc</kbd> hay <kbd>⌘</kbd><kbd>W</kbd> là đóng.</p>",
      "mintclip/open-shortcut-vi.mp4", False),
     ("Icon trên menu bar", "Bấm icon kẹp giấy trên menu bar để mở cùng danh sách đó.",
      "<p>Icon hiện sau khi bạn bật Mintclip trong Tidymint, ở <b>CÔNG CỤ › Mintclip</b>.</p>", None, False),
     ("Ghim cạnh chỗ làm", "Bấm nút ghim cạnh ô tìm, danh sách ở yên trong lúc bạn làm việc.",
      "<p>Tiện khi điền form nhiều ô. Nắm gạch nhỏ ở mép trên để dời danh sách đi chỗ khác.</p>", None, False),
   ]),
   ("tim-lai", "Tìm lại thứ đã copy.", "Tìm hết, kể cả chữ nằm trong ảnh.", [
     ("Gõ để tìm", "Gõ ngay khi danh sách mở. Chỉ còn lại các mục khớp.",
      "<p>Mũi tên lên xuống để chọn. Khung xem trước bên dưới hiện đủ nội dung, app nguồn và giờ copy.</p>",
      "mintclip/search-vi.mp4", False),
     ("Chữ trong ảnh", "Gõ một chữ có trong ảnh chụp màn hình là ảnh đó hiện ra.",
      "<p>macOS đọc chữ trong ảnh ngay trên máy, cả tiếng Việt và tiếng Anh. Không gửi gì ra ngoài.</p>",
      "mintclip/text-in-image-vi.mp4", False),
     ("Lọc", "Chỉ hiện Chữ, Link, File hoặc Ảnh, hoặc dùng nút lọc để chọn theo app, Hôm nay, 7 ngày qua.",
      "<p>Mục là mã màu như #2FD39F có chấm màu bên cạnh để nhận ra nhanh.</p>", None, False),
   ]),
   ("dan", "Dán.", "Bấm một lần là dán thẳng vào app đang dùng.", [
     ("Bấm là dán", "Bấm một mục, hoặc chọn rồi nhấn <kbd>Return</kbd>. Mục được dán thẳng vào app bạn vừa dùng, giữ nguyên định dạng.",
      "<p>Dán thẳng cần quyền Trợ năng (Accessibility) cho Tidymint. Chưa cấp thì mục được đưa lên clipboard, bạn nhấn <kbd>⌘</kbd><kbd>V</kbd> như thường.</p>",
      "mintclip/click-to-paste-vi.mp4", False),
     ("Dán không định dạng", "Giữ <kbd>⌥</kbd> rồi bấm để dán chữ thường, bỏ chữ đậm, link và màu chữ.",
      "<p>Bấm thường thì giữ định dạng. Clip có cả hai: dán chữ thường trước, rồi dán kèm chữ đậm và màu.</p>",
      "mintclip/paste-plain-vi.mp4", True),
     ("Dán nhanh bằng ⌘1 đến ⌘9", "Khi danh sách đang mở, nhấn <kbd>⌘</kbd><kbd>3</kbd> để dán mục thứ ba, cứ thế tới ⌘9.",
      "<p>Mỗi dòng có số ở bên phải, nhìn là biết phím nào dán mục nào.</p>",
      "mintclip/quick-paste-vi.mp4", True),
     ("Kéo ra ngoài", "Kéo một mục ra khỏi danh sách. Ảnh thành một file PNG, chữ thả được vào ô soạn thảo của app khác.",
      "<p>Mục file có thể thả lên <a href=\"{HOME}meo-mintdrop/\">kệ Mintdrop</a> để gom cùng file khác.</p>", None, False),
   ]),
   ("giu-va-xoa", "Giữ lại và xoá.", "Ghim thứ hay dùng, xoá thứ không cần.", [
     ("Ghim mục hay dùng", "Bấm nút ghim cạnh một mục. Mục nhảy lên đầu và ở lại khi các mục cũ bị xoá.",
      "<p>Bấm ghim lần nữa để bỏ ghim.</p>",
      "mintclip/pin-vi.mp4", True),
     ("Xoá", "Dấu X cạnh mỗi mục là xoá mục đó. Menu Xoá ở dưới cùng xoá 15 phút, 1 giờ gần nhất, hoặc tất cả.",
      "<p>Bạn cũng có thể để Mintclip tự xoá sau 1 giờ, 24 giờ hoặc 7 ngày.</p>", None, False),
     ("Tạm dừng 10 phút", "Sắp copy thứ riêng tư? Bấm <b>Tạm dừng 10 phút</b> ở dưới danh sách.",
      "<p>Mintclip vốn đã bỏ qua trình quản lý mật khẩu như Passwords, 1Password, Bitwarden và app bạn thêm vào danh sách bỏ qua.</p>", None, True),
   ]),
  ],
  box=("Mintclip là một phần của Tidymint", "Giữ 100 mục gần nhất là miễn phí. Plus giữ 500 mục, thêm ghim, ⌘1 đến ⌘9 và dán không định dạng.", "Xem Mintclip Plus", "{HOME}plus/"),
  more=[("Cách dùng Mintclip", "{HOME}mintclip-lich-su-clipboard-mac/", "Bật Mintclip, mở danh sách, giữ gì và bỏ qua gì, quyền riêng tư."),
        ("So sánh app lịch sử clipboard", "{HOME}app-lich-su-clipboard-mac/", "Mintclip, Maccy, Paste và CopyClip đặt cạnh nhau."),
        ("Dán không định dạng trên Mac", "{HOME}dan-khong-dinh-dang-mac/", "Các cách có sẵn, theo từng app.")],
  alt="mintclip-tips",
))

# --- Mintbar tips, layout C. Clips recorded 18/12/2026 on the real menu bar over a plain #EDF3EF desktop (style guide §1f).
GUIDES.append(dict(
  lang="en", slug="mintbar-tips", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mintbar Tips: Get More Out of Your Menu Bar | Tidymint",
  desc="Short clips of Mintbar on a real Mac: open a group of menu bar icons, open an app from it, use a shortcut, and see CPU, memory and network in a group.",
  crumb="Mintbar tips",
  h1="Get more out of Mintbar.",
  dek="A closer look at the small details that keep a full menu bar tidy every day. Each clip shows the real app.",
  groups=[
   ("opening", "Opening a group.", "Click it, or press its shortcut.", [
     ("Click a group", "Click a group icon and its apps open right below. Click again, or press <kbd>Esc</kbd>, to close.",
      "<p>The row of small dots under a group icon shows one dot per app. Groups need macOS 27; on macOS 14 to 26 Mintbar hides icons behind an arrow instead.</p>",
      "mintbar/open-group-en.mp4", False),
     ("Open an app from a group", "Click one of those apps and its menu or panel opens. An app that is not running is started.",
      "<p>Mintbar quits nothing: each app keeps running, only its icon moves behind the group icon.</p>",
      "mintbar/open-app-in-group-en.mp4", False),
     ("Shortcut for a group", "Give a group its own keys, then press them to open it from anywhere. Here it is <kbd>⌃</kbd><kbd>⌥</kbd><kbd>9</kbd>.",
      "<p>Set the keys on the Mintbar page. Apps can have keys too, and you can pick an app in a group with the keyboard.</p>",
      "mintbar/group-shortcut-en.mp4", True),
     ("Open the Mintbar page", "Hold <kbd>⌥</kbd> and click a group icon to open the Mintbar page in Tidymint.",
      "<p>That is where you add apps, rename a group or change its icon.</p>", None, False),
   ]),
   ("making-groups", "Making groups.", "Gather icons by job.", [
     ("New group", "Under Groups, click New group, name it and pick an icon. Then click Add apps and tick the apps to gather.",
      "<p>Their icons leave the menu bar and the group icon takes their place. 12 icons are free; Plus has every icon set and your own colors.</p>", None, False),
     ("One app, several groups", "An app can sit in more than one group, for example in Work and in Connections.",
      "<p>Turn Mintbar off and every icon is back in the menu bar at once.</p>", None, False),
     ("Reorder apps in a group", "Drag apps to change their order in a group.",
      "<p>To move the group icons themselves, hold <kbd>⌘</kbd> and drag them in the menu bar, as with any icon.</p>", None, True),
   ]),
   ("more-in-a-group", "More in a group.", "Widgets, Wi-Fi, labels and profiles.", [
     ("CPU, memory and network", "Put the CPU, memory and network widgets in a group. Hover to see the numbers, click for the details.",
      "<p>The details show how busy the processor is, how memory is used, and the download and upload speed.</p>",
      "mintbar/widgets-en.mp4", True),
     ("Wi-Fi and Bluetooth in a group", "Gather the Wi-Fi and Bluetooth icons with your VPN in one Connections group.", "<p>Click one in the group to open it.</p>", None, True),
     ("Dividers and labels", "Add a divider, or a label with text or emoji, between groups.",
      "<p>The line \u201cKeep your Mac in mint condition\u201d at the left of these clips is one.</p>", None, True),
     ("Profiles", "Keep one set of groups for the laptop screen and another for a desk display, or for battery and power.",
      "<p>Mintbar switches profile on its own when the display or the power source changes.</p>", None, True),
   ]),
   ("good-to-know", "Good to know.", "What always stays in place.", [
     ("Clock and Control Center", "The clock and Control Center always stay in the menu bar. Mintbar never offers them for a group.",
      "<p>On macOS 27, while Mintbar hides any icon, macOS puts Focus, Now Playing, AirDrop and the user menu away by itself. Add them to a group to reach them.</p>", None, False),
   ]),
  ],
  box=("Mintbar is part of Tidymint", "Two groups of four apps are free. Plus has no limit and adds widgets, shortcuts, labels and profiles.", "See Mintbar Plus", "{HOME}plus/"),
  more=[("How Mintbar works", "{HOME}mintbar-tidy-menu-bar-mac/", "Turn it on, make a group, what the two permissions are for."),
        ("Menu bar apps compared", "{HOME}menu-bar-apps-mac/", "Mintbar, Bartender, Ice and Hidden Bar side by side."),
        ("Show CPU and memory in the menu bar", "{HOME}show-cpu-memory-menu-bar-mac/", "The built-in ways, then Mintbar's widgets.")],
  alt="meo-mintbar",
))

GUIDES.append(dict(
  lang="vi", slug="meo-mintbar", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mẹo dùng Mintbar, menu bar gọn trên Mac | Tidymint",
  desc="Clip ngắn quay Mintbar trên Mac thật: mở nhóm icon menu bar, mở app ngay trong nhóm, mở nhóm bằng phím tắt, xem CPU, bộ nhớ, mạng ngay trong một nhóm.",
  crumb="Mẹo Mintbar",
  h1="Dùng Mintbar thạo hơn.",
  dek="Xem kỹ những chi tiết nhỏ giúp menu bar đông icon vẫn gọn mỗi ngày. Mỗi clip quay trên app thật.",
  groups=[
   ("mo-nhom", "Mở nhóm.", "Bấm vào, hoặc nhấn phím tắt.", [
     ("Bấm icon nhóm", "Bấm icon nhóm, các app trong nhóm mở ra ngay bên dưới. Bấm lần nữa, hoặc nhấn <kbd>Esc</kbd>, để đóng.",
      "<p>Hàng chấm nhỏ dưới icon nhóm cho biết nhóm có mấy app, mỗi chấm một app. Nhóm cần macOS 27; trên macOS 14 đến 26, Mintbar ẩn icon sau một mũi tên.</p>",
      "mintbar/open-group-vi.mp4", False),
     ("Mở app trong nhóm", "Bấm một app vừa mở ra, menu hoặc cửa sổ nhỏ của app đó mở. App chưa chạy thì được mở lên.",
      "<p>Mintbar không tắt app nào: app vẫn chạy như cũ, chỉ icon dời vào sau icon nhóm.</p>",
      "mintbar/open-app-in-group-vi.mp4", False),
     ("Phím tắt cho nhóm", "Đặt phím riêng cho một nhóm, rồi nhấn để mở nhóm từ bất kỳ đâu. Trong clip là <kbd>⌃</kbd><kbd>⌥</kbd><kbd>9</kbd>.",
      "<p>Đặt phím ở trang Mintbar. App cũng có thể có phím riêng, và bạn chọn được app trong nhóm bằng bàn phím.</p>",
      "mintbar/group-shortcut-vi.mp4", True),
     ("Mở trang Mintbar", "Giữ <kbd>⌥</kbd> rồi bấm icon nhóm để mở trang Mintbar trong Tidymint.",
      "<p>Ở đó bạn thêm app, đổi tên nhóm hay đổi icon nhóm.</p>", None, False),
   ]),
   ("tao-nhom", "Tạo nhóm.", "Gom icon theo việc.", [
     ("Thêm nhóm", "Ở mục Nhóm, bấm Thêm nhóm, đặt tên và chọn icon. Rồi bấm Thêm app và tick các app muốn gom.",
      "<p>Icon các app đó rời menu bar, icon nhóm hiện ra thay chỗ. 12 icon miễn phí; Plus có mọi bộ icon và màu riêng.</p>", None, False),
     ("Một app, nhiều nhóm", "Một app có thể nằm trong nhiều nhóm, ví dụ vừa ở nhóm Công việc vừa ở nhóm Kết nối.",
      "<p>Tắt Mintbar là mọi icon trở lại menu bar ngay.</p>", None, False),
     ("Đổi thứ tự app trong nhóm", "Kéo app để đổi thứ tự trong nhóm.",
      "<p>Muốn dời chính các icon nhóm, giữ <kbd>⌘</kbd> rồi kéo trên menu bar như mọi icon khác.</p>", None, True),
   ]),
   ("them-trong-nhom", "Thêm vào nhóm.", "Tiện ích, Wi-Fi, nhãn và hồ sơ.", [
     ("CPU, bộ nhớ và mạng", "Cho tiện ích CPU, bộ nhớ và mạng vào một nhóm. Rê chuột để xem số, bấm để xem chi tiết.",
      "<p>Bảng chi tiết cho thấy bộ xử lý đang bận tới đâu, bộ nhớ dùng ra sao, và tốc độ tải xuống, tải lên.</p>",
      "mintbar/widgets-vi.mp4", True),
     ("Wi-Fi và Bluetooth trong nhóm", "Gom icon Wi-Fi, Bluetooth cùng VPN vào một nhóm Kết nối.", "<p>Bấm vào icon trong nhóm là mở.</p>", None, True),
     ("Vạch ngăn và nhãn", "Thêm vạch ngăn, hoặc nhãn bằng chữ hay emoji, giữa các nhóm.",
      "<p>Dòng \u201cKeep your Mac in mint condition\u201d ở bên trái các clip là một nhãn như vậy.</p>", None, True),
     ("Hồ sơ", "Giữ một bộ nhóm cho màn hình laptop và một bộ cho màn hình rời, hoặc cho lúc chạy pin và lúc cắm sạc.",
      "<p>Mintbar tự đổi hồ sơ khi bạn đổi màn hình hay nguồn điện.</p>", None, True),
   ]),
   ("can-biet", "Cần biết.", "Những gì luôn ở nguyên chỗ.", [
     ("Đồng hồ và Trung tâm điều khiển", "Đồng hồ và Trung tâm điều khiển luôn ở lại trên menu bar, Mintbar không đưa hai mục này vào nhóm.",
      "<p>Trên macOS 27, khi Mintbar đang giấu bất kỳ icon nào, macOS tự cất Tập trung, Đang phát, AirDrop và menu người dùng. Muốn bấm tới chúng, hãy cho vào một nhóm.</p>", None, False),
   ]),
  ],
  box=("Mintbar là một phần của Tidymint", "Hai nhóm, mỗi nhóm 4 app là miễn phí. Plus không giới hạn, thêm tiện ích, phím tắt, nhãn và hồ sơ.", "Xem Mintbar Plus", "{HOME}plus/"),
  more=[("Cách dùng Mintbar", "{HOME}mintbar-gon-thanh-menu-mac/", "Bật Mintbar, tạo nhóm, hai quyền dùng để làm gì."),
        ("So sánh app gọn menu bar", "{HOME}app-gon-thanh-menu-mac/", "Mintbar, Bartender, Ice và Hidden Bar đặt cạnh nhau."),
        ("Xem CPU, RAM trên thanh menu", "{HOME}xem-cpu-ram-tren-thanh-menu-mac/", "Cách có sẵn, rồi tiện ích của Mintbar.")],
  alt="mintbar-tips",
))

# --- Mintangle tips, layout C. Clips recorded 18/12/2026 with sample photos in Preview over a plain #EDF3EF desktop;
# no interface text in them, so both languages use the same files.
GUIDES.append(dict(
  lang="en", slug="mintangle-tips", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mintangle Tips: Get More Out of Window Tiling | Tidymint",
  desc="Short clips of Mintangle on a real Mac: split the screen with ⌃⌥ arrows, send windows to the four corners, drag to an edge, maximize and restore, use thirds.",
  crumb="Mintangle tips",
  h1="Get more out of Mintangle.",
  dek="A closer look at the small details that keep your windows in order every day. Each clip shows the real app.",
  groups=[
   ("keys", "Halves and corners.", "One key for each place.", [
     ("Split the screen", "Press <kbd>⌃</kbd><kbd>⌥</kbd><kbd>←</kbd> or <kbd>⌃</kbd><kbd>⌥</kbd><kbd>→</kbd> to send the front window to the left or right half.",
      "<p><kbd>⌃</kbd><kbd>⌥</kbd><kbd>↑</kbd> and <kbd>⌃</kbd><kbd>⌥</kbd><kbd>↓</kbd> give the top and bottom halves. Windows stay on your current desktop.</p>",
      "mintangle/split-halves.mp4", False),
     ("Four corners", "<kbd>⌃</kbd><kbd>⌥</kbd> with <kbd>U</kbd>, <kbd>I</kbd>, <kbd>J</kbd> or <kbd>K</kbd> puts the front window in the top left, top right, bottom left or bottom right quarter.",
      "<p>Apple's own window shortcuts have no keys for the four corners.</p>",
      "mintangle/corners.mp4", False),
     ("Maximize and restore", "<kbd>⌃</kbd><kbd>⌥</kbd><kbd>↩</kbd> fills the screen, <kbd>⌃</kbd><kbd>⌥</kbd><kbd>⌫</kbd> puts the window back as it was.",
      "<p><kbd>⌃</kbd><kbd>⌥</kbd><kbd>C</kbd> centers the window without changing its size.</p>",
      "mintangle/maximize-restore.mp4", False),
   ]),
   ("drag", "Drag instead of keys.", "Let go where the window should land.", [
     ("Drag to an edge", "Drag a window to the left or right edge for that half, to the top to maximize, to a corner for a quarter. A mint area shows where it will land.",
      "<p>The bottom edge gives the bottom half. macOS 15 and later also tile when you drag to an edge; to keep the two from overlapping, turn off <b>Drag windows to left or right edge of screen to tile</b> in System Settings › Desktop &amp; Dock.</p>",
      "mintangle/drag-to-edge.mp4", False),
     ("Drag away to get the size back", "Drag a tiled window away and it returns to the size it had before.", "<p>Handy when you only wanted the window on one side for a moment.</p>", None, True),
     ("A ring around the pointer", "Hold the keys and drag: a ring around the pointer lets you pick where the window goes.", "<p>Turn it on and choose the keys on the Mintangle page.</p>", None, True),
   ]),
   ("plus", "More places.", "Thirds, other displays and saved layouts.", [
     ("Thirds", "<kbd>⌃</kbd><kbd>⌥</kbd> with <kbd>D</kbd>, <kbd>F</kbd> or <kbd>G</kbd> gives the left, center or right third; <kbd>E</kbd> and <kbd>T</kbd> give two thirds.",
      "<p>On a wide display, three windows side by side often read better than two halves.</p>",
      "mintangle/thirds.mp4", True),
     ("Another display or desktop", "Send the front window to the next display, or to the next desktop (Space), with one key.",
      "<p>Each action has its own shortcut on the Mintangle page. More on this: <a href=\"{HOME}move-window-to-another-monitor-mac/\">move a window to another monitor</a>.</p>", None, True),
     ("Almost maximize, full height, larger, smaller", "Fill the screen but keep a margin, stretch to full height, or grow and shrink a step at a time.", "<p>Press the same key again to cycle through sizes.</p>", None, True),
     ("Save a window layout", "Save the windows as they are and put them all back later with one click.", "<p>Useful for a work setup you return to every morning.</p>", None, True),
   ]),
   ("setup", "Setting it up.", "Your keys, and the one permission it needs.", [
     ("Change a shortcut", "On the Mintangle page, click a row and press the new combination. It must include <kbd>⌃</kbd> or <kbd>⌘</kbd>.",
      "<p>Since macOS 15, Apple refuses system-wide shortcuts that use only Option or Shift. If a key matches a macOS shortcut, Mintangle warns you.</p>", None, False),
     ("Accessibility permission", "Mintangle needs Accessibility to move and resize windows. macOS asks only when you turn it on.",
      "<p>It reads the position and size of windows, never what is inside them, and does not record your keystrokes.</p>", None, False),
   ]),
  ],
  box=("Mintangle is part of Tidymint", "The 11 basic actions and dragging to an edge are free. Plus has 24 actions, with thirds, other displays and saved layouts.", "See Mintangle Plus", "{HOME}plus/"),
  more=[("How to split screen on Mac", "{HOME}mintangle-window-tiling-mac/", "The built-in ways, then every Mintangle shortcut."),
        ("Window managers compared", "{HOME}window-manager-mac/", "Mintangle, Rectangle, Magnet and BetterSnapTool side by side."),
        ("Move a window to another monitor", "{HOME}move-window-to-another-monitor-mac/", "Drag across, or send it with one key."),
        ("Switch between windows on Mac", "{HOME}switch-between-windows-mac/", "Command-Tab, Mission Control, or windows side by side."),
        ("Full screen on Mac", "{HOME}full-screen-mac/", "Full screen versus maximize, and the shortcuts.")],
  alt="meo-mintangle",
))

GUIDES.append(dict(
  lang="vi", slug="meo-mintangle", topic="start", date="2026-12-18", layout="C", read="", tldr="", toc=[], faq=[], sources=[], body="",
  title="Mẹo dùng Mintangle, xếp cửa sổ trên Mac | Tidymint",
  desc="Clip ngắn quay Mintangle trên Mac thật: chia đôi màn hình bằng ⌃⌥ và mũi tên, đưa cửa sổ vào bốn góc, kéo vào mép, phóng to rồi trả về, chia ba màn hình.",
  crumb="Mẹo Mintangle",
  h1="Dùng Mintangle thạo hơn.",
  dek="Xem kỹ những chi tiết nhỏ giúp cửa sổ luôn ngăn nắp mỗi ngày. Mỗi clip quay trên app thật.",
  groups=[
   ("phim", "Nửa màn hình và bốn góc.", "Mỗi chỗ một phím.", [
     ("Chia đôi màn hình", "Nhấn <kbd>⌃</kbd><kbd>⌥</kbd><kbd>←</kbd> hoặc <kbd>⌃</kbd><kbd>⌥</kbd><kbd>→</kbd> để đưa cửa sổ đang dùng sang nửa trái hay nửa phải.",
      "<p><kbd>⌃</kbd><kbd>⌥</kbd><kbd>↑</kbd> và <kbd>⌃</kbd><kbd>⌥</kbd><kbd>↓</kbd> cho nửa trên và nửa dưới. Cửa sổ vẫn ở màn hình nền đang dùng.</p>",
      "mintangle/split-halves.mp4", False),
     ("Bốn góc", "<kbd>⌃</kbd><kbd>⌥</kbd> kèm <kbd>U</kbd>, <kbd>I</kbd>, <kbd>J</kbd> hoặc <kbd>K</kbd> đưa cửa sổ vào góc trên trái, trên phải, dưới trái hay dưới phải.",
      "<p>Phím tắt xếp cửa sổ của Apple không có phím cho bốn góc.</p>",
      "mintangle/corners.mp4", False),
     ("Phóng to và trả về", "<kbd>⌃</kbd><kbd>⌥</kbd><kbd>↩</kbd> phóng to hết màn hình, <kbd>⌃</kbd><kbd>⌥</kbd><kbd>⌫</kbd> trả cửa sổ về như cũ.",
      "<p><kbd>⌃</kbd><kbd>⌥</kbd><kbd>C</kbd> đưa cửa sổ ra giữa, giữ nguyên cỡ.</p>",
      "mintangle/maximize-restore.mp4", False),
   ]),
   ("keo", "Kéo thay cho phím.", "Thả ra ở đâu, cửa sổ về đó.", [
     ("Kéo vào mép", "Kéo cửa sổ vào mép trái hay phải để thành nửa đó, lên mép trên để phóng to, vào góc để thành một phần tư. Khung màu bạc hà hiện trước chỗ cửa sổ sẽ nằm.",
      "<p>Mép dưới cho nửa dưới. Từ macOS 15, macOS cũng tự xếp khi kéo vào mép; để hai bên không chồng nhau, tắt mục <b>Drag windows to left or right edge of screen to tile</b> trong Cài đặt hệ thống › Màn hình nền &amp; Dock.</p>",
      "mintangle/drag-to-edge.mp4", False),
     ("Kéo ra là về cỡ cũ", "Kéo cửa sổ đã xếp ra khỏi chỗ, cửa sổ trở lại cỡ trước đó.", "<p>Tiện khi bạn chỉ cần cửa sổ nằm một bên trong chốc lát.</p>", None, True),
     ("Vòng chọn quanh con trỏ", "Giữ phím rồi kéo: một vòng quanh con trỏ cho bạn chọn chỗ đặt cửa sổ.", "<p>Bật và chọn phím ở trang Mintangle.</p>", None, True),
   ]),
   ("plus", "Thêm chỗ đặt.", "Chia ba, màn hình khác và bố cục đã lưu.", [
     ("Chia ba", "<kbd>⌃</kbd><kbd>⌥</kbd> kèm <kbd>D</kbd>, <kbd>F</kbd> hoặc <kbd>G</kbd> cho một phần ba trái, giữa hay phải; <kbd>E</kbd> và <kbd>T</kbd> cho hai phần ba.",
      "<p>Màn hình rộng thì ba cửa sổ cạnh nhau thường dễ đọc hơn hai nửa.</p>",
      "mintangle/thirds.mp4", True),
     ("Màn hình khác hoặc màn hình nền khác", "Đưa cửa sổ sang màn hình kế, hay sang màn hình nền (Space) kế, bằng một phím.",
      "<p>Mỗi thao tác có phím riêng trên trang Mintangle. Xem thêm: <a href=\"{HOME}doi-cua-so-sang-man-hinh-khac-mac/\">dời cửa sổ sang màn hình khác</a>.</p>", None, True),
     ("Gần đầy, cao hết, to hơn, nhỏ hơn", "Phóng gần kín màn hình nhưng chừa lề, kéo cao hết màn hình, hoặc to lên nhỏ đi từng nấc.", "<p>Nhấn lại cùng phím để đổi qua các cỡ.</p>", None, True),
     ("Lưu bố cục cửa sổ", "Lưu các cửa sổ như đang xếp, rồi bày lại tất cả chỉ bằng một cú bấm.", "<p>Tiện cho bàn làm việc bạn quay lại mỗi sáng.</p>", None, True),
   ]),
   ("cai-dat", "Cài đặt.", "Phím của bạn, và một quyền cần cấp.", [
     ("Đổi phím tắt", "Ở trang Mintangle, bấm vào một dòng rồi nhấn tổ hợp mới. Tổ hợp phải có <kbd>⌃</kbd> hoặc <kbd>⌘</kbd>.",
      "<p>Từ macOS 15, Apple không nhận phím tắt toàn máy chỉ dùng Option hay Shift. Nếu phím trùng phím tắt của macOS, Mintangle sẽ báo.</p>", None, False),
     ("Quyền Trợ năng", "Mintangle cần quyền Trợ năng để dời và đổi cỡ cửa sổ. macOS chỉ hỏi khi bạn bật Mintangle.",
      "<p>Mintangle đọc vị trí và cỡ cửa sổ, không đọc nội dung bên trong, không ghi phím bạn gõ.</p>", None, False),
   ]),
  ],
  box=("Mintangle là một phần của Tidymint", "11 thao tác cơ bản và kéo vào mép là miễn phí. Plus có 24 thao tác, thêm chia ba, màn hình khác và bố cục đã lưu.", "Xem Mintangle Plus", "{HOME}plus/"),
  more=[("Cách chia đôi màn hình MacBook", "{HOME}mintangle-xep-cua-so-mac/", "Cách có sẵn, rồi đủ phím tắt của Mintangle."),
        ("So sánh app xếp cửa sổ", "{HOME}app-xep-cua-so-mac/", "Mintangle, Rectangle, Magnet và BetterSnapTool đặt cạnh nhau."),
        ("Dời cửa sổ sang màn hình khác", "{HOME}doi-cua-so-sang-man-hinh-khac-mac/", "Kéo sang, hoặc dời bằng một phím."),
        ("Chuyển qua lại giữa các cửa sổ trên Mac", "{HOME}chuyen-cua-so-mac/", "Command-Tab, Mission Control, hoặc xếp cạnh nhau."),
        ("Toàn màn hình trên Mac", "{HOME}toan-man-hinh-mac/", "Toàn màn hình khác phóng to ra sao, và các phím tắt.")],
  alt="mintangle-tips",
))


# --- Wave 5, part B, Mintdrop quick actions (items 30 to 35), 18/12/2026, layout A.
GUIDES += [

# 30. convert-heic-to-jpg-mac (EN)
dict(
  lang="en", slug="convert-heic-to-jpg-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="How to Convert HEIC to JPG on Mac: 4 Ways (2026) | Tidymint",
  desc="Convert HEIC photos to JPG on Mac with Finder Quick Actions, Preview or Photos, all built in, or turn a whole batch into JPEG on the Mintdrop shelf.",
  crumb="Convert HEIC to JPG",
  h1="How to Convert HEIC to JPG on Mac",
  dek="iPhone photos arrive as HEIC, and some apps and websites won't take them. Three built-in ways turn them into JPG, and one more handles a whole batch at once.",
  side="Convert a batch of HEIC photos to JPEG right on the shelf.",
  tldr="",
  toc=[("finder", "Convert one photo in Finder"),
       ("preview", "Convert in Preview"),
       ("photos", "Export from Photos"),
       ("tidymint", "Convert a batch with Mintdrop"),
       ("faq", "FAQ")],
  howto=("Convert HEIC to JPG on Mac",
         ["In Finder, Control-click the HEIC photo, then choose Quick Actions.",
          "Click More, then choose Convert Image.",
          "Choose JPEG as the format, and a size."]),
  body='''
<p>You AirDrop a few iPhone photos to your Mac, try to upload them to a form, and the site turns the .heic files away. You need plain JPGs, and fast.</p>
<p class="answer"><b>The short answer:</b> in Finder, Control-click the photo, choose <b>Quick Actions</b>, click <b>More</b>, then <b>Convert Image</b> and pick JPEG. For several photos, open them in <b>Preview</b>, select them in the sidebar and choose <b>File → Export</b>, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> and convert them all on the Mintdrop shelf.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works on</th><th>Note</th></tr>
<tr><td>Finder: Quick Actions → Convert Image</td><td>A photo in Finder or on the desktop</td><td>Built into macOS, also picks a size</td></tr>
<tr><td>Preview: File → Export</td><td>One or several open images</td><td>Built into macOS, sets the JPEG quality</td></tr>
<tr><td>Photos: File → Export</td><td>Photos in your library</td><td>Built into macOS, sets size and quality</td></tr>
<tr><td>Mintdrop: Quick actions → Convert image to</td><td>Every photo on the shelf</td><td>Tidymint Plus, also PNG and WebP</td></tr></table></div>

<h2 id="finder">Convert one photo in Finder</h2>
<p>Good for a single photo you can see in a Finder window or on the desktop. Nothing to open first.</p>
<ol>
<li>Control-click the HEIC photo, then choose <b>Quick Actions</b>.</li>
<li>Click <b>More</b>, then choose <b>Convert Image</b>.</li>
<li>Choose <b>JPEG</b> as the format, then a size.</li>
</ol>
<p>This is Apple's own example for Convert Image: a .heic photo from your iPhone turned into a .jpeg or .png. The actions in the menu depend on the type of file you click.</p>

<h2 id="preview">Convert one or many in Preview</h2>
<p>Good when you want to choose the JPEG quality, or convert several photos in one go.</p>
<ol>
<li>Open the photo in <b>Preview</b>, then choose <b>File → Export</b>.</li>
<li>Click the <b>Format</b> pop-up menu and choose <b>JPEG</b>.</li>
<li>Adjust the quality if you want smaller files.</li>
<li>Type a name or choose a folder, then click <b>Save</b>.</li>
</ol>
<p>The converted copy is saved under the name and in the folder you chose.</p>
<h3>Several photos at once</h3>
<p>Open all the photos in one Preview window and select them in the sidebar. Then follow the same steps.</p>
<h3>Other formats</h3>
<p>The Format menu also offers HEIC, JPEG-2000, OpenEXR, PDF, PNG and TIFF. Hold <kbd>⌥</kbd> while you click it to see older or specialized formats.</p>

<h2 id="photos">Export from Photos</h2>
<p>Good when the photos live in your Photos library rather than in a folder.</p>
<ol>
<li>In <b>Photos</b>, select the photos.</li>
<li>Choose <b>File → Export → Export [number] Photos</b>.</li>
<li>In the <b>Photo Kind</b> pop-up menu, choose <b>JPEG</b>. Set the quality and size if you want.</li>
<li>Click <b>Export</b>, choose a folder, then click <b>Export</b> again.</li>
</ol>
<p>Apple describes JPEG as small files that suit websites and other photo apps, and HEIC as the default image format on Apple devices. Need the HEIC file itself instead? <b>File → Export → Export Unmodified Original</b> exports it as it was imported.</p>
<div class="ptip"><p><b>Pro tip:</b> in a Finder window, choose <b>View → Show Preview</b>. Quick Actions buttons then sit at the bottom of the Preview pane, one click from any photo you select.</p></div>

<h2 id="tidymint">Convert a batch on the Mintdrop shelf</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Its Quick actions, part of Mintdrop Plus, convert every photo on the shelf in one step, whichever folders the photos came from. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drop the HEIC photos on the shelf: shake the pointer while dragging, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> first.</li>
<li>Select the photos to convert, or select none to convert them all.</li>
<li>Click <b>Quick actions</b> at the bottom of the shelf, or right-click a row.</li>
<li>Choose <b>Convert image to → JPEG</b>.</li>
</ol>
<figure class="fig-app wide"><video src="../videos/mintdrop/convert-heic-jpeg-en.mp4" autoplay muted loop playsinline preload="metadata" width="1280" height="720" aria-label="Mintdrop converts HEIC photos to JPEG right on the shelf."></video><figcaption>Mintdrop converts HEIC photos to JPEG right on the shelf.</figcaption></figure>
<p>Each JPEG is a new file next to its original, which stays as it was. The new files land on the shelf already selected, ready to drag into an email or an upload box. Undo moves them to the Trash. To collect every new file in one folder instead, choose it under <b>Save new files</b> on the Mintdrop page. PNG and WebP are in the same menu, and AVIF when your macOS can write it. More short clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>Quick actions come with Mintdrop Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("Does converting HEIC to JPG lose quality?",
        "JPEG uses image compression, and Apple calls HEIC the more efficient way to store images. Preview and Photos let you choose the JPEG quality when you export, so pick a high setting for photos you plan to print or edit."),
       ("Can I convert many HEIC photos to JPG at once?",
        "Yes. In Preview, open them in one window, select them all in the sidebar and choose File, Export. In Photos, select them and export as JPEG. Mintdrop converts every photo on its shelf in one step."),
       ("Is the original HEIC file kept?",
        "Preview and Photos export a new file where you choose. Mintdrop writes each JPEG next to the original and leaves the original as it was. Delete the HEIC files yourself once you've checked the JPEGs."),
       ("Why does my iPhone save photos as HEIC?",
        "Apple describes HEIC as the default image format for Apple devices: it stores images more efficiently without lowering their quality. Preview and Photos on your Mac open HEIC files, so convert only for apps or websites that need JPG.")],
  sources=[("Apple: Perform quick actions in the Finder on Mac", "https://support.apple.com/guide/mac-help/mchl97ff9142/mac"),
           ("Apple: Convert image file types using Preview on Mac", "https://support.apple.com/guide/preview/prvw1012/mac"),
           ("Apple: Export photos, videos, slideshows, and memories on Mac", "https://support.apple.com/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("Mintdrop tips, with short clips", "{HOME}mintdrop-tips/", "Shake to open the shelf, drag all out, convert images."),
        ("How to resize an image on Mac", "{HOME}resize-image-mac/", "Preview, Finder, Photos, or a batch on the shelf."),
        ("How to combine PDF files on Mac", "{HOME}combine-pdf-mac/", "Merge PDFs and photos into one file, in order."),
        ("Gather files on one floating shelf", "{HOME}mintdrop-drop-shelf-mac/", "Drag files from several folders, then drop each where it goes.")],
  alt="doi-heic-sang-jpg-mac"),

# 30. doi-heic-sang-jpg-mac (VI)
dict(
  lang="vi", slug="doi-heic-sang-jpg-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Đổi đuôi HEIC sang JPG trên Mac: 4 cách (2026) | Tidymint",
  desc="Đổi đuôi HEIC sang JPG trên Mac bằng Tác vụ nhanh của Finder, Xem trước hoặc Ảnh, đều có sẵn, hoặc đổi cả loạt ảnh sang JPEG ngay trên kệ Mintdrop.",
  crumb="Đổi HEIC sang JPG",
  h1="Cách đổi đuôi HEIC sang JPG trên Mac",
  dek="Ảnh iPhone gửi sang Mac có đuôi HEIC, và vài app, trang web không nhận. Ba cách có sẵn của macOS đổi chúng sang JPG, thêm một cách đổi cả loạt một lần.",
  side="Đổi cả loạt ảnh HEIC sang JPEG ngay trên kệ.",
  tldr="",
  toc=[("finder", "Đổi một ảnh trong Finder"),
       ("xem-truoc", "Đổi bằng Xem trước"),
       ("anh", "Xuất từ app Ảnh"),
       ("tidymint", "Đổi cả loạt bằng Mintdrop"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Đổi HEIC sang JPG trên Mac",
         ["Trong Finder, giữ Control khi bấm vào ảnh HEIC, chọn Tác vụ nhanh.",
          "Bấm Thêm, rồi chọn Chuyển đổi hình ảnh.",
          "Chọn định dạng JPEG và một kích cỡ."]),
  body='''
<p>Bạn AirDrop vài ảnh từ iPhone sang Mac, định tải lên một biểu mẫu thì trang web không nhận file .heic. Bạn cần ảnh JPG thường, và cần ngay.</p>
<p class="answer"><b>Trả lời ngắn:</b> trong Finder, giữ Control khi bấm vào ảnh, chọn <b>Tác vụ nhanh</b>, bấm <b>Thêm</b>, chọn <b>Chuyển đổi hình ảnh</b> rồi chọn JPEG. Nhiều ảnh thì mở bằng <b>Xem trước</b>, chọn hết ở thanh bên rồi chọn <b>Tệp → Xuất</b>, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> và đổi cả loạt trên kệ Mintdrop.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng cho</th><th>Ghi chú</th></tr>
<tr><td>Finder: Tác vụ nhanh → Chuyển đổi hình ảnh</td><td>Một ảnh trong Finder hoặc trên màn hình nền</td><td>Có sẵn trong macOS, chọn được cả kích cỡ</td></tr>
<tr><td>Xem trước: Tệp → Xuất</td><td>Một hoặc nhiều ảnh đang mở</td><td>Có sẵn trong macOS, chỉnh được chất lượng JPEG</td></tr>
<tr><td>Ảnh: Tệp → Xuất</td><td>Ảnh trong thư viện Ảnh</td><td>Có sẵn trong macOS, chỉnh kích cỡ và chất lượng</td></tr>
<tr><td>Mintdrop: Làm nhanh → Đổi định dạng ảnh</td><td>Mọi ảnh trên kệ</td><td>Tidymint Plus, có cả PNG và WebP</td></tr></table></div>

<h2 id="finder">Đổi một ảnh trong Finder</h2>
<p>Hợp khi chỉ cần đổi một ảnh đang thấy trong Finder hoặc trên màn hình nền. Không cần mở app nào.</p>
<ol>
<li>Giữ Control khi bấm vào ảnh HEIC, rồi chọn <b>Tác vụ nhanh</b>.</li>
<li>Bấm <b>Thêm</b>, rồi chọn <b>Chuyển đổi hình ảnh</b>.</li>
<li>Chọn định dạng <b>JPEG</b>, rồi chọn kích cỡ.</li>
</ol>
<p>Đây chính là ví dụ Apple đưa ra cho Chuyển đổi hình ảnh: ảnh .heic từ iPhone đổi sang .jpeg hoặc .png. Các tác vụ trong menu thay đổi tuỳ loại file bạn bấm vào.</p>

<h2 id="xem-truoc">Đổi một hay nhiều ảnh bằng Xem trước</h2>
<p>Hợp khi bạn muốn chọn chất lượng JPEG, hoặc đổi nhiều ảnh một lượt.</p>
<ol>
<li>Mở ảnh bằng <b>Xem trước</b>, rồi chọn <b>Tệp → Xuất</b>.</li>
<li>Bấm menu bật lên <b>Định dạng</b>, chọn <b>JPEG</b>.</li>
<li>Chỉnh chất lượng nếu muốn file nhẹ hơn.</li>
<li>Đặt tên hoặc chọn thư mục, rồi bấm <b>Lưu</b>.</li>
</ol>
<p>Bản đã đổi được lưu với tên và ở thư mục bạn chọn.</p>
<h3>Nhiều ảnh một lúc</h3>
<p>Mở tất cả ảnh trong cùng một cửa sổ Xem trước, chọn chúng ở thanh bên. Sau đó làm đúng các bước trên.</p>
<h3>Định dạng khác</h3>
<p>Menu Định dạng còn có HEIC, JPEG-2000, OpenEXR, PDF, PNG và TIFF. Giữ <kbd>⌥</kbd> khi bấm vào menu để thấy các định dạng chuyên dụng hoặc cũ hơn.</p>

<h2 id="anh">Xuất từ app Ảnh</h2>
<p>Hợp khi ảnh nằm trong thư viện Ảnh chứ không nằm trong một thư mục.</p>
<ol>
<li>Trong app <b>Ảnh</b>, chọn các ảnh cần đổi.</li>
<li>Chọn <b>Tệp → Xuất → Xuất [số] Ảnh</b>.</li>
<li>Ở menu bật lên <b>Loại Ảnh</b>, chọn <b>JPEG</b>. Chỉnh chất lượng và kích cỡ nếu muốn.</li>
<li>Bấm <b>Xuất</b>, chọn thư mục, rồi bấm <b>Xuất</b> lần nữa.</li>
</ol>
<p>Theo Apple, JPEG tạo file nhỏ, hợp với trang web và app ảnh khác; HEIC là định dạng ảnh mặc định của thiết bị Apple. Cần chính file HEIC? <b>Tệp → Xuất → Xuất Bản gốc Chưa sửa đổi</b> xuất ảnh đúng định dạng lúc nhập vào.</p>
<div class="ptip"><p><b>Mẹo:</b> trong cửa sổ Finder, chọn <b>Xem → Hiển thị bản xem trước</b>. Các nút Tác vụ nhanh sẽ nằm ở cuối khung Xem trước, chọn ảnh nào là bấm được ngay.</p></div>

<h2 id="tidymint">Đổi cả loạt ảnh trên kệ Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Làm nhanh, phần của Mintdrop Plus, đổi mọi ảnh trên kệ trong một bước, dù ảnh đến từ thư mục nào. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Thả các ảnh HEIC lên kệ: lắc chuột khi đang kéo, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> trước.</li>
<li>Chọn những ảnh cần đổi, hoặc không chọn gì để đổi hết.</li>
<li>Bấm <b>Làm nhanh</b> ở cuối kệ, hoặc bấm chuột phải vào một dòng.</li>
<li>Chọn <b>Đổi định dạng ảnh → JPEG</b>.</li>
</ol>
<figure class="fig-app wide"><video src="../../videos/mintdrop/convert-heic-jpeg-vi.mp4" autoplay muted loop playsinline preload="metadata" width="1280" height="720" aria-label="Mintdrop đổi ảnh HEIC sang JPEG ngay trên kệ."></video><figcaption>Mintdrop đổi ảnh HEIC sang JPEG ngay trên kệ.</figcaption></figure>
<p>Mỗi ảnh JPEG là một file mới nằm cạnh file gốc, file gốc giữ nguyên. File mới hiện lên kệ, đã được chọn sẵn, kéo thẳng vào email hay ô tải lên là xong. Hoàn tác chuyển các file mới vào Thùng rác. Muốn gom mọi file mới vào một thư mục, chọn thư mục đó ở <b>Lưu file mới</b> trên trang Mintdrop. Cùng menu còn có PNG, WebP, và AVIF khi bản macOS của bạn ghi được. Xem thêm clip ngắn ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Làm nhanh có trong Mintdrop Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("Đổi HEIC sang JPG có làm ảnh xấu đi không?",
        "JPEG có nén ảnh, còn Apple gọi HEIC là cách lưu ảnh hiệu quả hơn. Xem trước và Ảnh cho bạn chọn chất lượng JPEG lúc xuất, nên chọn mức cao cho ảnh định in hoặc chỉnh sửa tiếp."),
       ("Đổi nhiều ảnh HEIC sang JPG một lúc được không?",
        "Được. Trong Xem trước, mở các ảnh trong một cửa sổ, chọn hết ở thanh bên rồi chọn Tệp, Xuất. Trong Ảnh, chọn các ảnh rồi xuất dạng JPEG. Mintdrop đổi mọi ảnh trên kệ trong một bước."),
       ("File HEIC gốc có còn không?",
        "Xem trước và Ảnh xuất ra một file mới ở chỗ bạn chọn. Mintdrop ghi từng file JPEG cạnh file gốc và giữ nguyên file gốc. Kiểm tra ảnh JPEG xong thì bạn tự xoá file HEIC nếu không cần."),
       ("Vì sao iPhone lưu ảnh dạng HEIC?",
        "Apple ghi HEIC là định dạng ảnh mặc định của thiết bị Apple: lưu ảnh gọn hơn mà không giảm chất lượng. Xem trước và Ảnh trên Mac mở được file HEIC, nên chỉ cần đổi khi app hay trang web đòi JPG.")],
  sources=[("Apple: Thực hiện các tác vụ nhanh trong Finder trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl97ff9142/mac"),
           ("Apple: Chuyển đổi loại tệp hình ảnh bằng ứng dụng Xem trước", "https://support.apple.com/vi-vn/guide/preview/prvw1012/mac"),
           ("Apple: Xuất ảnh, video, bản trình chiếu và kỷ niệm trên máy Mac", "https://support.apple.com/vi-vn/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("Mẹo Mintdrop, có clip ngắn", "{HOME}meo-mintdrop/", "Lắc chuột mở kệ, kéo cả kệ, đổi định dạng ảnh."),
        ("Cách đổi kích thước ảnh trên Mac", "{HOME}doi-kich-thuoc-anh-mac/", "Xem trước, Finder, Ảnh, hoặc cả loạt trên kệ."),
        ("Cách gộp file PDF trên Mac", "{HOME}gop-file-pdf-mac/", "Gộp PDF và ảnh thành một file, đúng thứ tự."),
        ("Gom file từ nhiều nơi lên một kệ", "{HOME}mintdrop-ke-tha-file-mac/", "Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ.")],
  alt="convert-heic-to-jpg-mac"),

# 31. combine-pdf-mac (EN)
dict(
  lang="en", slug="combine-pdf-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="How to Combine PDF Files on Mac, in Order (2026) | Tidymint",
  desc="Combine PDF files on Mac: Create PDF in Finder, drag pages between PDFs in Preview, or merge PDFs and photos into one file on the Mintdrop shelf.",
  crumb="Combine PDF files",
  h1="How to Combine PDF Files on Mac",
  dek="Merge several PDFs, or PDFs and photos, into one file you can send. Two ways are built into macOS, and one more merges straight from a shelf of files.",
  side="Merge PDFs and photos into one PDF, in the order on the shelf.",
  tldr="",
  toc=[("finder", "Create one PDF in Finder"),
       ("preview", "Merge pages in Preview"),
       ("tidymint", "Merge on the Mintdrop shelf"),
       ("faq", "FAQ")],
  howto=("Combine PDF files on Mac",
         ["In Finder, select the files in the order you want them.",
          "Control-click the selected files.",
          "Choose Quick Actions, then Create PDF."]),
  body='''
<p>A form asks for one PDF, and you have three: the signed page, a scan of your ID and an invoice. Uploading them one by one isn't an option.</p>
<p class="answer"><b>The short answer:</b> in Finder, select the files in the order you want them, Control-click the selection and choose <b>Quick Actions → Create PDF</b>. To pick single pages, open the PDFs in <b>Preview</b>, choose <b>View → Thumbnails</b> and drag pages from one sidebar to the other. Select several files with <kbd>⌘</kbd>-click.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works on</th><th>Note</th></tr>
<tr><td>Finder: Quick Actions → Create PDF</td><td>Files you select in Finder</td><td>Built into macOS, order follows your selection</td></tr>
<tr><td>Preview: drag thumbnails</td><td>Pages from two or more PDFs</td><td>Built into macOS, saves into the open PDF</td></tr>
<tr><td>Mintdrop: Merge into one PDF</td><td>PDFs and photos on the shelf</td><td>Tidymint Plus, originals stay as they were</td></tr></table></div>

<h2 id="finder">Create one PDF in Finder</h2>
<p>Good when you want whole files in one PDF and don't need to pick pages.</p>
<ol>
<li>In Finder or on the desktop, select the files. Hold <kbd>⌘</kbd> and click each one, in the order you want them.</li>
<li>Control-click the selected files.</li>
<li>Choose <b>Quick Actions → Create PDF</b>.</li>
</ol>
<p>The files appear in the PDF in the order you selected them, and the new file gets a name like the first one. The <b>Create PDF</b> button at the bottom of the Preview pane in a Finder window does the same. Wrong order? Select the files again, one by one, in the order you want.</p>

<h2 id="preview">Merge pages in Preview</h2>
<p>Good when you need only some pages, or want to put them in a different order. Preview saves changes automatically, so choose <b>File → Duplicate</b> first if you want to keep the original PDFs.</p>
<ol>
<li>Open the PDFs you want to combine in <b>Preview</b>.</li>
<li>In each one, choose <b>View → Thumbnails</b>.</li>
<li>Drag the pages you want from the sidebar of one PDF to the sidebar of the other. <kbd>⌘</kbd>-click to pick pages that aren't next to each other.</li>
<li>Drag thumbnails up or down to change the order.</li>
</ol>
<p>You can drop pages at the end of the document or between two pages.</p>
<h3>Add a whole PDF at once</h3>
<p>Drag the PDF's icon from Finder onto the sidebar of the open document. All its pages come in together.</p>
<h3>Take pages out</h3>
<p>Select the pages in the sidebar and press <kbd>Delete</kbd>, or choose <b>Edit → Delete</b>. Annotations on those pages are removed too. To start a new PDF from a few pages, drag their thumbnails to the desktop.</p>
<div class="ptip"><p><b>Pro tip:</b> combined PDF too big to email? In Preview, choose <b>File → Export</b>, then <b>Reduce File Size</b> in the Quartz Filter pop-up menu. Apple notes the result may look less sharp than the original.</p></div>

<h2 id="tidymint">Merge PDFs and photos on the Mintdrop shelf</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Its Quick actions, part of Mintdrop Plus, merge PDFs and photos from any folder into one PDF, without opening them. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drop the PDFs and photos on the shelf, in the order you want the pages.</li>
<li>Select the ones to merge, or select none to merge them all.</li>
<li>Click <b>Quick actions</b> at the bottom of the shelf, or right-click a row.</li>
<li>Choose <b>Merge into one PDF</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-merge-pdf.jpg" alt="The Mintdrop shelf with two PDFs and a photo: Quick actions → Merge into one PDF." width="1600" height="1386" loading="lazy"><figcaption>The Mintdrop shelf with two PDFs and a photo: Quick actions → Merge into one PDF.</figcaption></figure>
<p>Pages follow the order of the files on the shelf. PDFs keep their own page size, and each photo becomes an A4 page, portrait or landscape like the photo. The new file, named after the first one with "(merged)", goes next to it, and the originals stay as they were. A PDF locked with a password is left out, and the shelf says which. Undo moves the new PDF to the Trash. With a single photo selected, the same line reads <b>Make a PDF</b>.</p>
<p>Too big to send? <b>Compress PDF → For email: under 20 MB</b> in the same menu shrinks it. More clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>Quick actions come with Mintdrop Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("How do I put the pages in the right order?",
        "In Finder, select the files in the order you want: Create PDF follows that order. In Preview, drag thumbnails up or down in the sidebar. On the Mintdrop shelf, pages follow the order of the files on the shelf."),
       ("Can I combine JPG photos and PDFs into one PDF?",
        "Yes. Finder's Create PDF combines the files you select into one PDF. Mintdrop's Merge into one PDF takes PDFs and photos together and turns each photo into an A4 page, portrait or landscape like the photo."),
       ("Does combining PDFs change the original files?",
        "In Preview it can: changes are saved automatically, so Apple suggests File, Duplicate before you combine. Finder's Create PDF and Mintdrop both make a new file and leave the original files as they were."),
       ("How do I make a combined PDF smaller?",
        "In Preview, choose File, Export and pick Reduce File Size in the Quartz Filter menu; quality may drop. Mintdrop's Compress PDF has a level for email that aims under 20 MB and a sharper level for scans.")],
  sources=[("Apple: Combine files into a PDF on Mac", "https://support.apple.com/guide/mac-help/mchl21ac2368/mac"),
           ("Apple: Combine PDFs in Preview on Mac", "https://support.apple.com/guide/preview/prvw43696/mac"),
           ("Apple: Add, delete, or move PDF pages in Preview on Mac", "https://support.apple.com/guide/preview/prvw11793/mac"),
           ("Apple: Reduce the size of a PDF in Preview on Mac", "https://support.apple.com/guide/preview/prvw1509/mac"),
           ("Apple: Perform quick actions in the Finder on Mac", "https://support.apple.com/guide/mac-help/mchl97ff9142/mac")],
  related=[],
  more=[("How to select multiple files on Mac", "{HOME}select-multiple-files-mac/", "Command-click, Shift-click, drag a box, Command-A."),
        ("How to convert HEIC to JPG on Mac", "{HOME}convert-heic-to-jpg-mac/", "Turn iPhone photos into JPGs, one or a batch."),
        ("How to zip files on Mac", "{HOME}zip-files-mac/", "Send many files as one, and open a .zip you get."),
        ("Mintdrop tips, with short clips", "{HOME}mintdrop-tips/", "Shake to open the shelf, drag all out, convert images.")],
  alt="gop-file-pdf-mac"),

# 31. gop-file-pdf-mac (VI)
dict(
  lang="vi", slug="gop-file-pdf-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách gộp file PDF trên Mac, đúng thứ tự (2026) | Tidymint",
  desc="Gộp file PDF trên Mac: Tạo PDF trong Finder, kéo trang giữa các PDF trong Xem trước, hoặc gộp cả PDF lẫn ảnh thành một file ngay trên kệ Mintdrop.",
  crumb="Gộp file PDF",
  h1="Cách gộp file PDF trên Mac",
  dek="Gộp nhiều PDF, hoặc cả PDF lẫn ảnh, thành một file để gửi đi. macOS có sẵn hai cách, thêm một cách gộp thẳng từ kệ file.",
  side="Gộp PDF và ảnh thành một PDF, theo thứ tự trên kệ.",
  tldr="",
  toc=[("finder", "Tạo một PDF trong Finder"),
       ("xem-truoc", "Ghép trang bằng Xem trước"),
       ("tidymint", "Gộp trên kệ Mintdrop"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Gộp file PDF trên Mac",
         ["Trong Finder, chọn các file theo đúng thứ tự muốn gộp.",
          "Giữ Control khi bấm vào các file đã chọn.",
          "Chọn Tác vụ nhanh, rồi Tạo PDF."]),
  body='''
<p>Biểu mẫu đòi đúng một file PDF, mà bạn có ba: trang đã ký, ảnh chụp căn cước và một hoá đơn. Tải lên từng file thì không được.</p>
<p class="answer"><b>Trả lời ngắn:</b> trong Finder, chọn các file theo đúng thứ tự, giữ Control khi bấm vào phần đã chọn rồi chọn <b>Tác vụ nhanh → Tạo PDF</b>. Muốn lấy từng trang, mở các PDF bằng <b>Xem trước</b>, chọn <b>Xem → Hình thu nhỏ</b> rồi kéo trang từ thanh bên này sang thanh bên kia. Chọn nhiều file bằng <kbd>⌘</kbd> + bấm.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng cho</th><th>Ghi chú</th></tr>
<tr><td>Finder: Tác vụ nhanh → Tạo PDF</td><td>Các file chọn trong Finder</td><td>Có sẵn trong macOS, thứ tự theo lúc chọn</td></tr>
<tr><td>Xem trước: kéo hình thu nhỏ</td><td>Trang từ hai PDF trở lên</td><td>Có sẵn trong macOS, lưu thẳng vào PDF đang mở</td></tr>
<tr><td>Mintdrop: Gộp thành một PDF</td><td>PDF và ảnh trên kệ</td><td>Tidymint Plus, file gốc giữ nguyên</td></tr></table></div>

<h2 id="finder">Tạo một PDF trong Finder</h2>
<p>Hợp khi cần gộp nguyên các file, không cần chọn từng trang.</p>
<ol>
<li>Trong Finder hoặc trên màn hình nền, chọn các file. Giữ <kbd>⌘</kbd> rồi bấm từng file, theo đúng thứ tự muốn gộp.</li>
<li>Giữ Control khi bấm vào các file đã chọn.</li>
<li>Chọn <b>Tác vụ nhanh → Tạo PDF</b>.</li>
</ol>
<p>Các file vào PDF theo đúng thứ tự bạn chọn, file mới có tên giống file chọn đầu tiên. Nút <b>Tạo PDF</b> ở cuối khung Xem trước trong cửa sổ Finder cũng làm y như vậy. Sai thứ tự? Chọn lại từng file một, theo đúng thứ tự bạn muốn.</p>

<h2 id="xem-truoc">Ghép trang bằng Xem trước</h2>
<p>Hợp khi chỉ cần vài trang, hoặc muốn sắp lại thứ tự. Xem trước tự lưu mọi thay đổi, nên muốn giữ PDF gốc thì chọn <b>Tệp → Nhân bản</b> trước.</p>
<ol>
<li>Mở các PDF cần gộp bằng <b>Xem trước</b>.</li>
<li>Trong từng file, chọn <b>Xem → Hình thu nhỏ</b>.</li>
<li>Kéo các trang cần lấy từ thanh bên của PDF này sang thanh bên của PDF kia. Giữ <kbd>⌘</kbd> khi bấm để chọn các trang không nằm cạnh nhau.</li>
<li>Kéo hình thu nhỏ lên xuống để đổi thứ tự.</li>
</ol>
<p>Bạn thả trang vào cuối tài liệu hoặc xen giữa hai trang đều được.</p>
<h3>Thêm cả một PDF một lần</h3>
<p>Kéo biểu tượng file PDF từ Finder thả vào thanh bên của tài liệu đang mở. Mọi trang của nó vào cùng lúc.</p>
<h3>Bỏ bớt trang</h3>
<p>Chọn các trang ở thanh bên rồi nhấn phím <kbd>Delete</kbd>, hoặc chọn <b>Sửa → Xóa</b>. Chú thích trên các trang đó cũng bị xoá theo. Muốn tạo một PDF mới từ vài trang, kéo hình thu nhỏ của chúng ra màn hình nền.</p>
<div class="ptip"><p><b>Mẹo:</b> PDF gộp xong quá nặng để gửi email? Trong Xem trước, chọn <b>Tệp → Xuất</b>, rồi chọn <b>Giảm kích cỡ tệp</b> ở menu bật lên Bộ lọc Quartz. Apple lưu ý file nén có thể kém nét hơn bản gốc.</p></div>

<h2 id="tidymint">Gộp PDF và ảnh trên kệ Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Làm nhanh, phần của Mintdrop Plus, gộp PDF và ảnh từ thư mục nào cũng được thành một PDF, không cần mở file. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Thả các PDF và ảnh lên kệ, theo đúng thứ tự trang muốn có.</li>
<li>Chọn những file cần gộp, hoặc không chọn gì để gộp hết.</li>
<li>Bấm <b>Làm nhanh</b> ở cuối kệ, hoặc bấm chuột phải vào một dòng.</li>
<li>Chọn <b>Gộp thành một PDF</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-merge-pdf.jpg" alt="Kệ Mintdrop có hai PDF và một ảnh: Làm nhanh → Gộp thành một PDF." width="1600" height="1386" loading="lazy"><figcaption>Kệ Mintdrop có hai PDF và một ảnh: Làm nhanh → Gộp thành một PDF.</figcaption></figure>
<p>Trang xếp theo thứ tự file trên kệ. PDF giữ nguyên cỡ trang, còn mỗi ảnh thành một trang A4, dọc hay ngang theo ảnh. File mới mang tên file đầu kèm chữ "(gộp)", nằm cạnh file đó, các file gốc giữ nguyên. PDF có mật khẩu bị bỏ qua, và kệ báo rõ file nào. Hoàn tác chuyển PDF mới vào Thùng rác. Chỉ chọn một ảnh thì dòng đó thành <b>Tạo PDF</b>.</p>
<p>Nặng quá không gửi được? Cùng menu có <b>Nén PDF → Gửi email: dưới 20 MB</b>. Xem thêm clip ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Làm nhanh có trong Mintdrop Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("Làm sao để các trang đúng thứ tự?",
        "Trong Finder, chọn các file theo thứ tự bạn muốn: Tạo PDF làm theo đúng thứ tự đó. Trong Xem trước, kéo hình thu nhỏ lên xuống ở thanh bên. Trên kệ Mintdrop, trang xếp theo thứ tự file trên kệ."),
       ("Gộp ảnh JPG và PDF thành một file PDF được không?",
        "Được. Tạo PDF của Finder gộp các file bạn chọn thành một PDF. Gộp thành một PDF của Mintdrop nhận cả PDF lẫn ảnh, mỗi ảnh thành một trang A4, dọc hay ngang theo ảnh."),
       ("Gộp PDF có làm thay đổi file gốc không?",
        "Với Xem trước thì có thể: thay đổi được lưu tự động, nên Apple khuyên chọn Tệp, Nhân bản trước khi gộp. Tạo PDF của Finder và Mintdrop đều tạo file mới, file gốc giữ nguyên."),
       ("Làm sao cho file PDF gộp nhẹ hơn?",
        "Trong Xem trước, chọn Tệp, Xuất rồi chọn Giảm kích cỡ tệp ở menu Bộ lọc Quartz; chất lượng có thể giảm. Nén PDF của Mintdrop có mức gửi email dưới 20 MB và mức giữ nét cho bản scan.")],
  sources=[("Apple: Kết hợp các tệp vào tài liệu PDF trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl21ac2368/mac"),
           ("Apple: Kết hợp các tệp PDF trong Xem trước trên máy Mac", "https://support.apple.com/vi-vn/guide/preview/prvw43696/mac"),
           ("Apple: Thêm, xóa hoặc di chuyển các trang PDF trong Xem trước", "https://support.apple.com/vi-vn/guide/preview/prvw11793/mac"),
           ("Apple: Giảm kích cỡ tệp PDF trong Xem trước trên máy Mac", "https://support.apple.com/vi-vn/guide/preview/prvw1509/mac"),
           ("Apple: Thực hiện các tác vụ nhanh trong Finder trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl97ff9142/mac")],
  related=[],
  more=[("Cách chọn nhiều file trên Mac", "{HOME}chon-nhieu-file-mac/", "Giữ ⌘ khi bấm, giữ Shift, kéo khung, ⌘A."),
        ("Cách đổi đuôi HEIC sang JPG trên Mac", "{HOME}doi-heic-sang-jpg-mac/", "Đổi ảnh iPhone sang JPG, một ảnh hay cả loạt."),
        ("Cách nén file trên MacBook", "{HOME}nen-file-mac/", "Gửi nhiều file thành một, và mở file .zip nhận được."),
        ("Mẹo Mintdrop, có clip ngắn", "{HOME}meo-mintdrop/", "Lắc chuột mở kệ, kéo cả kệ, đổi định dạng ảnh.")],
  alt="combine-pdf-mac"),

# 32. select-multiple-files-mac (EN)
dict(
  lang="en", slug="select-multiple-files-mac", topic="start", date="2026-12-18", read="4 min read", layout="A",
  title="How to Select Multiple Files on Mac (2026) | Tidymint",
  desc="Select multiple files on Mac: Command-click to pick one by one, Shift-click for a range, drag a box, or Command-A for all. Then move, zip or merge them.",
  crumb="Select multiple files",
  h1="How to Select Multiple Files on Mac",
  dek="Pick several files to move, copy, zip or send at once. Four ways in Finder, and how to gather files from different folders on one shelf.",
  side="Gather files from several folders, then select them like in Finder.",
  tldr="",
  toc=[("command", "Pick files one by one"),
       ("shift", "Select a range"),
       ("drag", "Drag a box"),
       ("all", "Select everything"),
       ("next", "What to do with them"),
       ("tidymint", "Gather files with Mintdrop"),
       ("faq", "FAQ")],
  howto=("Select multiple files on Mac",
         ["Open the folder in a Finder window.",
          "Hold Command and click each file you want.",
          "Command-click a selected file again to deselect it."]),
  body='''
<p>You need twelve photos out of a folder of two hundred, and clicking one file drops the one you picked before. The fix is a key you hold while you click.</p>
<p class="answer"><b>The short answer:</b> hold <kbd>⌘</kbd> and click each file to pick files anywhere in a window. Click the first file, then <kbd>⇧</kbd>-click the last to select everything in between. Press <kbd>⌘</kbd> <kbd>A</kbd> to select all. <kbd>⌘</kbd>-click a selected file again to drop just that one.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Selects</th><th>Note</th></tr>
<tr><td><kbd>⌘</kbd>-click</td><td>Files anywhere in the window, one by one</td><td>They don't need to be next to each other</td></tr>
<tr><td>Click, then <kbd>⇧</kbd>-click</td><td>The first file, the last, and all in between</td><td>Quick for a run of files</td></tr>
<tr><td>Drag a box</td><td>Every file the box passes over</td><td>Handy in Icon view</td></tr>
<tr><td><kbd>⌘</kbd> <kbd>A</kbd></td><td>Everything in the window</td><td>Click the window first</td></tr>
<tr><td>Mintdrop shelf</td><td>Files gathered from several folders</td><td>Same keys, free for up to 5 files</td></tr></table></div>

<h2 id="command">Pick files one by one with Command</h2>
<p>Good when the files you want are scattered through the folder.</p>
<ol>
<li>Click the first file.</li>
<li>Hold <kbd>⌘</kbd> and click each other file you want.</li>
<li>Picked one by mistake? <kbd>⌘</kbd>-click it again. Only that file is deselected.</li>
</ol>
<p>The files don't need to be next to each other, and the rest of the selection stays as it is.</p>

<h2 id="shift">Select a range with Shift</h2>
<p>Good for a run of files in a row, such as photos from one afternoon in List view.</p>
<ol>
<li>Click the first file of the run.</li>
<li>Hold <kbd>⇧</kbd> and click the last file.</li>
</ol>
<p>Every file in between is included. Add a few more with <kbd>⌘</kbd>-click afterwards if you need them.</p>

<h2 id="drag">Drag a box over the files</h2>
<p>Good in Icon view, where files sit in a grid.</p>
<ol>
<li>Click in an empty spot near the first file.</li>
<li>Press and hold the trackpad or mouse button, then drag over the files.</li>
</ol>
<p>Every file the box passes over is selected when you let go.</p>

<h2 id="all">Select everything in a folder</h2>
<p>Click the Finder window to make it active, then press <kbd>⌘</kbd> <kbd>A</kbd>. Every item in the window is selected. To keep all but a few, <kbd>⌘</kbd>-click the ones to leave out.</p>
<h3>Selecting text instead</h3>
<p>The same idea works in documents: drag over the text, double-click to select a word, or triple-click to select a paragraph.</p>
<div class="ptip"><p><b>Pro tip:</b> the keys combine. Select a range with <kbd>⇧</kbd>-click, then <kbd>⌘</kbd>-click to add a file further down or take one out of the middle.</p></div>

<h2 id="next">What to do with the selected files</h2>
<ul>
<li><b>Move them:</b> drag the selection to another folder. Hold <kbd>⌥</kbd> while you drag to copy instead of move.</li>
<li><b>Zip them:</b> Control-click the selection and choose Compress. See <a href="{HOME}zip-files-mac/">how to zip files on Mac</a>.</li>
<li><b>Make one PDF:</b> Control-click and choose Quick Actions → Create PDF, in the order you selected. See <a href="{HOME}combine-pdf-mac/">how to combine PDF files</a>.</li>
<li><b>Attach them:</b> drag them into an email. Apple lists adding an image to an email as one of the things drag and drop is for.</li>
</ul>

<h2 id="tidymint">Gather files from several folders with Mintdrop</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Drop files from any folder on it, then select them there exactly as in Finder. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drag files onto the shelf from each folder. Shake the pointer while dragging, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>, to open it.</li>
<li>Select rows: click, <kbd>⌘</kbd>-click, <kbd>⇧</kbd>-click, drag a box on the empty part of the list, or press <kbd>⌘</kbd> <kbd>A</kbd>.</li>
<li>Drag the files where they go. <kbd>Esc</kbd> clears the selection.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-select.jpg" alt="Three of five files selected on the Mintdrop shelf with ⌘-click." width="1244" height="860" loading="lazy"><figcaption>Three of five files selected on the Mintdrop shelf with ⌘-click.</figcaption></figure>
<p>The free shelf holds up to 5 files, and you drag them out one at a time. Press <kbd>Space</kbd> to preview a selected file. <kbd>⌘</kbd> <kbd>⌫</kbd> takes the selected rows off the shelf; the files themselves are not deleted. Mintdrop Plus removes the limit, drags the whole selection out in one move, and runs Quick actions such as zip or merge on it. With nothing selected, Quick actions work on every file on the shelf. More clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>The shelf is free for up to 5 files. Mintdrop Plus is a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("How do I select multiple files on a Mac trackpad?",
        "Hold Command and click each file with the trackpad, the same as with a mouse. Or click near the first file, press and hold the trackpad, and drag over the others to draw a selection box."),
       ("How do I select all files in a folder on Mac?",
        "Click the Finder window to make it active, then press Command-A. Every item in that window is selected. Command-click any file you want to leave out of the selection."),
       ("How do I deselect one file without losing the rest?",
        "Hold Command and click the file you want to drop. Only that file is deselected; the others stay selected. A plain click would select just the file you clicked."),
       ("Can I select files from different folders at once?",
        "The simplest way is to gather them first. Drop files from each folder on the Mintdrop shelf, free for up to 5 files, then select them there with the same keys as Finder and drag them where they go.")],
  sources=[("Apple: Select items on your Mac screen", "https://support.apple.com/guide/mac-help/mchlp1378/mac"),
           ("Apple: Drag and drop items on Mac", "https://support.apple.com/guide/mac-help/mh35852/mac"),
           ("Apple: Zip and unzip files and folders on Mac", "https://support.apple.com/guide/mac-help/mchlp2528/mac"),
           ("Apple: Combine files into a PDF on Mac", "https://support.apple.com/guide/mac-help/mchl21ac2368/mac")],
  related=[],
  more=[("Gather files on one floating shelf", "{HOME}mintdrop-drop-shelf-mac/", "Drag files from several folders, then drop each where it goes."),
        ("How to zip files on Mac", "{HOME}zip-files-mac/", "Send many files as one, and open a .zip you get."),
        ("Drag and drop not working on Mac", "{HOME}drag-and-drop-not-working-mac/", "What to check when dragging files fails."),
        ("How to copy and paste on Mac", "{HOME}how-to-copy-and-paste-on-mac/", "Text, files and screenshots, with the keys for each.")],
  alt="chon-nhieu-file-mac"),

# 32. chon-nhieu-file-mac (VI)
dict(
  lang="vi", slug="chon-nhieu-file-mac", topic="start", date="2026-12-18", read="4 phút đọc", layout="A",
  title="Cách chọn nhiều file trên Mac, MacBook (2026) | Tidymint",
  desc="Chọn nhiều file trên Mac: giữ Command bấm từng file, giữ Shift chọn cả dải, kéo khung, hoặc Command-A chọn hết. Rồi chuyển, nén hay gộp chúng một lần.",
  crumb="Chọn nhiều file",
  h1="Cách chọn nhiều file trên Mac",
  dek="Chọn nhiều file để chuyển, sao chép, nén hay gửi một lần. Bốn cách trong Finder, và cách gom file từ nhiều thư mục lên một kệ.",
  side="Gom file từ nhiều thư mục, rồi chọn như trong Finder.",
  tldr="",
  toc=[("command", "Chọn từng file"),
       ("shift", "Chọn cả dải"),
       ("keo", "Kéo khung chọn"),
       ("tat-ca", "Chọn hết"),
       ("tiep", "Chọn xong làm gì"),
       ("tidymint", "Gom file bằng Mintdrop"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Chọn nhiều file trên Mac",
         ["Mở thư mục trong cửa sổ Finder.",
          "Giữ Command rồi bấm từng file cần chọn.",
          "Giữ Command bấm lại file đã chọn để bỏ chọn file đó."]),
  body='''
<p>Bạn cần 12 tấm ảnh trong thư mục 200 tấm, mà bấm file này thì file vừa chọn lại mất. Cách chữa là một phím giữ trong lúc bấm.</p>
<p class="answer"><b>Trả lời ngắn:</b> giữ <kbd>⌘</kbd> rồi bấm từng file để chọn file ở bất kỳ đâu trong cửa sổ. Bấm file đầu, giữ <kbd>⇧</kbd> bấm file cuối để chọn mọi file ở giữa. Nhấn <kbd>⌘</kbd> <kbd>A</kbd> để chọn hết. Giữ <kbd>⌘</kbd> bấm lại một file đã chọn để bỏ riêng file đó.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Chọn được</th><th>Ghi chú</th></tr>
<tr><td><kbd>⌘</kbd> + bấm</td><td>Từng file ở bất kỳ đâu trong cửa sổ</td><td>Không cần nằm cạnh nhau</td></tr>
<tr><td>Bấm, rồi <kbd>⇧</kbd> + bấm</td><td>File đầu, file cuối và mọi file ở giữa</td><td>Nhanh cho một dãy file liền nhau</td></tr>
<tr><td>Kéo khung</td><td>Mọi file khung kéo qua</td><td>Tiện ở chế độ xem Biểu tượng</td></tr>
<tr><td><kbd>⌘</kbd> <kbd>A</kbd></td><td>Mọi thứ trong cửa sổ</td><td>Bấm vào cửa sổ trước</td></tr>
<tr><td>Kệ Mintdrop</td><td>File gom từ nhiều thư mục</td><td>Cùng phím, miễn phí tới 5 file</td></tr></table></div>

<h2 id="command">Chọn từng file bằng Command</h2>
<p>Hợp khi các file cần chọn nằm rải rác trong thư mục.</p>
<ol>
<li>Bấm vào file đầu tiên.</li>
<li>Giữ <kbd>⌘</kbd> rồi bấm từng file khác cần chọn.</li>
<li>Lỡ chọn nhầm? Giữ <kbd>⌘</kbd> bấm lại file đó. Chỉ riêng file đó bị bỏ chọn.</li>
</ol>
<p>Các file không cần nằm cạnh nhau, và phần đã chọn còn lại vẫn giữ nguyên.</p>

<h2 id="shift">Chọn cả dải bằng Shift</h2>
<p>Hợp với một dãy file liền nhau, như ảnh chụp trong một buổi chiều ở chế độ xem Danh sách.</p>
<ol>
<li>Bấm vào file đầu của dãy.</li>
<li>Giữ <kbd>⇧</kbd> rồi bấm file cuối.</li>
</ol>
<p>Mọi file ở giữa đều được chọn. Cần thêm vài file khác thì giữ <kbd>⌘</kbd> bấm tiếp.</p>

<h2 id="keo">Kéo khung qua các file</h2>
<p>Hợp ở chế độ xem Biểu tượng, nơi file xếp thành lưới.</p>
<ol>
<li>Bấm vào chỗ trống gần file đầu tiên.</li>
<li>Nhấn giữ bàn di chuột hoặc nút chuột, rồi kéo qua các file.</li>
</ol>
<p>Thả tay ra là mọi file khung kéo qua đều được chọn.</p>

<h2 id="tat-ca">Chọn hết file trong thư mục</h2>
<p>Bấm vào cửa sổ Finder cho nó thành cửa sổ đang dùng, rồi nhấn <kbd>⌘</kbd> <kbd>A</kbd>. Mọi mục trong cửa sổ được chọn. Muốn bỏ ra vài file, giữ <kbd>⌘</kbd> bấm vào chúng.</p>
<h3>Chọn chữ thì sao</h3>
<p>Trong tài liệu cũng tương tự: kéo qua đoạn chữ, bấm hai lần để chọn một từ, bấm ba lần để chọn một đoạn.</p>
<div class="ptip"><p><b>Mẹo:</b> các phím dùng chung được. Chọn một dải bằng <kbd>⇧</kbd> + bấm, rồi giữ <kbd>⌘</kbd> bấm để thêm một file ở xa hay bỏ một file ở giữa.</p></div>

<h2 id="tiep">Chọn xong làm gì</h2>
<ul>
<li><b>Chuyển đi:</b> kéo phần đã chọn sang thư mục khác. Giữ <kbd>⌥</kbd> khi kéo để sao chép thay vì chuyển.</li>
<li><b>Nén lại:</b> giữ Control khi bấm vào phần đã chọn, chọn Nén. Xem <a href="{HOME}nen-file-mac/">cách nén file trên MacBook</a>.</li>
<li><b>Gộp thành một PDF:</b> giữ Control khi bấm, chọn Tác vụ nhanh → Tạo PDF, theo thứ tự bạn đã chọn. Xem <a href="{HOME}gop-file-pdf-mac/">cách gộp file PDF</a>.</li>
<li><b>Đính kèm:</b> kéo chúng thả vào email. Apple kể thêm ảnh vào email là một trong những việc kéo thả dùng được.</li>
</ul>

<h2 id="tidymint">Gom file từ nhiều thư mục bằng Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Thả file từ thư mục nào cũng được lên kệ, rồi chọn ngay trên kệ y như trong Finder. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Kéo file từ từng thư mục lên kệ. Lắc chuột khi đang kéo, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>, để mở kệ.</li>
<li>Chọn dòng: bấm, <kbd>⌘</kbd> + bấm, <kbd>⇧</kbd> + bấm, kéo khung trên phần trống của danh sách, hoặc nhấn <kbd>⌘</kbd> <kbd>A</kbd>.</li>
<li>Kéo file tới chỗ cần đặt. <kbd>Esc</kbd> để bỏ chọn.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-select.jpg" alt="Chọn 3 trong 5 file trên kệ Mintdrop bằng ⌘ + bấm." width="1244" height="860" loading="lazy"><figcaption>Chọn 3 trong 5 file trên kệ Mintdrop bằng ⌘ + bấm.</figcaption></figure>
<p>Kệ miễn phí giữ tối đa 5 file, kéo ra từng file một. Nhấn <kbd>Space</kbd> để xem nhanh file đang chọn. <kbd>⌘</kbd> <kbd>⌫</kbd> bỏ các dòng đã chọn khỏi kệ; file vẫn còn nguyên, không bị xoá. Mintdrop Plus bỏ giới hạn, kéo cả nhóm đã chọn đi một lần, và chạy Làm nhanh như nén hay gộp PDF trên nhóm đó. Không chọn dòng nào thì Làm nhanh áp cho mọi file trên kệ. Xem thêm clip ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Kệ miễn phí tới 5 file. Mintdrop Plus mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("Chọn nhiều file trên MacBook bằng bàn di chuột thế nào?",
        "Giữ Command rồi bấm từng file bằng bàn di chuột, giống hệt khi dùng chuột. Hoặc bấm gần file đầu, nhấn giữ bàn di chuột rồi kéo qua các file khác để khoanh vùng chọn."),
       ("Chọn tất cả file trong thư mục trên Mac thế nào?",
        "Bấm vào cửa sổ Finder cho nó thành cửa sổ đang dùng, rồi nhấn Command-A. Mọi mục trong cửa sổ đó được chọn. Giữ Command bấm vào file nào muốn bỏ ra khỏi phần đã chọn."),
       ("Bỏ chọn một file mà không mất các file khác thế nào?",
        "Giữ Command rồi bấm vào file muốn bỏ. Chỉ file đó bị bỏ chọn, các file khác vẫn được chọn. Bấm thường không giữ phím sẽ chỉ chọn mỗi file vừa bấm."),
       ("Chọn file ở nhiều thư mục khác nhau cùng lúc được không?",
        "Cách dễ nhất là gom chúng lại trước. Thả file từ từng thư mục lên kệ Mintdrop, miễn phí tới 5 file, rồi chọn trên kệ bằng đúng các phím của Finder và kéo tới chỗ cần.")],
  sources=[("Apple: Chọn các mục trên màn hình máy Mac của bạn", "https://support.apple.com/vi-vn/guide/mac-help/mchlp1378/mac"),
           ("Apple: Kéo và thả các mục trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mh35852/mac"),
           ("Apple: Nén và giải nén các tệp và thư mục trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp2528/mac"),
           ("Apple: Kết hợp các tệp vào tài liệu PDF trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl21ac2368/mac")],
  related=[],
  more=[("Gom file từ nhiều nơi lên một kệ", "{HOME}mintdrop-ke-tha-file-mac/", "Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ."),
        ("Cách nén file trên MacBook", "{HOME}nen-file-mac/", "Gửi nhiều file thành một, và mở file .zip nhận được."),
        ("Kéo thả không được trên Mac", "{HOME}keo-tha-khong-duoc-mac/", "Kiểm tra gì khi kéo thả file không ăn."),
        ("Cách copy paste trên MacBook", "{HOME}cach-copy-paste-tren-macbook/", "Chữ, file và ảnh chụp màn hình, phím tắt cho từng loại.")],
  alt="select-multiple-files-mac"),

# 33. resize-image-mac (EN)
dict(
  lang="en", slug="resize-image-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="How to Resize an Image on Mac, One or Many (2026) | Tidymint",
  desc="Resize an image on Mac with Preview's Adjust Size, Finder Quick Actions or a Photos export, or resize a whole batch to 1920 px on the Mintdrop shelf.",
  crumb="Resize an image",
  h1="How to Resize an Image on Mac",
  dek="Make a photo smaller for email, a website or a form. Three ways are built into macOS, and one more resizes a whole batch without opening anything.",
  side="Resize a batch of photos to 1920 px right on the shelf.",
  tldr="",
  toc=[("preview", "Resize in Preview"),
       ("finder", "Resize from Finder"),
       ("photos", "Export a smaller copy from Photos"),
       ("tidymint", "Resize a batch with Mintdrop"),
       ("faq", "FAQ")],
  howto=("Resize an image on Mac",
         ["Open the image in Preview, then choose Tools, Adjust Size.",
          "Enter a new width and height, or choose a size from the Fit into menu.",
          "Keep Scale proportionally selected so the image keeps its shape."]),
  body='''
<p>A job portal wants a profile photo under a set size, and the one from your camera is far too large. You need the same picture, smaller.</p>
<p class="answer"><b>The short answer:</b> open the image in <b>Preview</b>, choose <b>Tools → Adjust Size</b>, and enter a new width or pick a size from <b>Fit into</b>, with <b>Scale proportionally</b> on. Preview saves the change into the file, so choose <b>File → Duplicate</b> first to keep the original.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works on</th><th>Note</th></tr>
<tr><td>Preview: Tools → Adjust Size</td><td>One or several open images</td><td>Built into macOS, exact pixels or percent</td></tr>
<tr><td>Finder: Quick Actions → Convert Image</td><td>A photo in Finder or on the desktop</td><td>Built into macOS, picks a smaller size</td></tr>
<tr><td>Photos: File → Export</td><td>Photos in your library</td><td>Built into macOS, exports a resized copy</td></tr>
<tr><td>Mintdrop: Quick actions → Resize image</td><td>Every photo on the shelf</td><td>Tidymint Plus, a new file next to each</td></tr></table></div>

<h2 id="preview">Resize an image in Preview</h2>
<p>Good when you need an exact width and height, or a percentage. Preview saves changes automatically, so choose <b>File → Duplicate</b> first if you want to keep the original.</p>
<ol>
<li>Open the image in <b>Preview</b>.</li>
<li>Choose <b>Tools → Adjust Size</b>.</li>
<li>Enter a new width and height, or choose a size from the <b>Fit into</b> pop-up menu. To scale by a percentage, choose <b>percent</b> next to the fields.</li>
<li>Keep <b>Scale proportionally</b> selected: change one value and the other follows.</li>
</ol>
<p>With a size from Fit into, one side may come out smaller than the size you chose, so the image keeps its proportions.</p>
<h3>Make the file smaller, not just the picture</h3>
<p>In the same window, select <b>Resample image</b> and enter a smaller value in <b>Resolution</b>. The new size shows at the bottom.</p>
<h3>Several images at once</h3>
<p>Open the images in one Preview window, select them all in the sidebar, then choose <b>Tools → Adjust Size</b>.</p>

<h2 id="finder">Resize from Finder with a Quick Action</h2>
<p>Good for one photo when you don't want to open an app.</p>
<ol>
<li>Control-click the image, then choose <b>Quick Actions</b>.</li>
<li>Click <b>More</b>, then choose <b>Convert Image</b>.</li>
<li>Choose a format and a smaller size.</li>
</ol>
<p>Apple lists this action for turning an image into another format or a smaller size, so it works for both at once. The same Quick Actions also sit as buttons at the bottom of the Preview pane in a Finder window.</p>

<h2 id="photos">Export a smaller copy from Photos</h2>
<p>Good when the photo lives in your Photos library.</p>
<ol>
<li>In <b>Photos</b>, select the photos.</li>
<li>Choose <b>File → Export → Export [number] Photos</b>.</li>
<li>Choose a <b>Photo Kind</b> such as JPEG, then a size in the <b>Size</b> pop-up menu.</li>
<li>Click <b>Export</b>, choose a folder, then click <b>Export</b> again.</li>
</ol>
<div class="ptip"><p><b>Pro tip:</b> in Preview, deselect <b>Resample image</b> before you change the width or height. Apple says the dimensions then get smaller without losing any detail.</p></div>

<h2 id="tidymint">Resize a batch on the Mintdrop shelf</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Its Quick actions, part of Mintdrop Plus, resize every photo on the shelf by its long side, whatever folder each came from. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drop the photos on the shelf: shake the pointer while dragging, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> first.</li>
<li>Select the ones to resize, or select none to resize them all.</li>
<li>Click <b>Quick actions</b> at the bottom of the shelf, or right-click a row.</li>
<li>Choose <b>Resize image</b>, then <b>Long side 1920 px</b>, another preset, <b>50%</b> or <b>Other size…</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-resize.jpg" alt="Four photos on the Mintdrop shelf: Quick actions → Resize image, long side from 3840 to 640 px." width="1600" height="1362" loading="lazy"><figcaption>Four photos on the Mintdrop shelf: Quick actions → Resize image, long side from 3840 to 640 px.</figcaption></figure>
<p>Each result is a new file next to the original, named like "photo (1920px).jpg", in the same format when your Mac can write it. The originals stay as they were. Photos already smaller than the size you chose are left alone, and the shelf says how many. <b>Other size…</b> asks for the long side in pixels, and <b>Save new files</b> on the Mintdrop page can send every result to one folder. Undo moves the new files to the Trash. More clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>Quick actions come with Mintdrop Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("How do I resize an image on Mac without losing quality?",
        "In Preview, choose Tools, Adjust Size and deselect Resample image before you change the width or height. Apple says the dimensions then shrink without losing any detail. Keep a duplicate of the original either way."),
       ("How do I resize many images at once on Mac?",
        "Open them in one Preview window, select them all in the sidebar and choose Tools, Adjust Size. In Photos, select them and export at a smaller size. Mintdrop resizes every photo on its shelf in one step."),
       ("Does resizing in Preview change the original file?",
        "Yes. Preview saves changes automatically, so choose File, Duplicate first if you want to keep the original. Photos exports a separate copy, and Mintdrop writes a new file next to the original."),
       ("How do I reduce an image's file size on Mac?",
        "In Preview, choose Tools, Adjust Size, select Resample image and enter a smaller Resolution; the new size shows at the bottom. A smaller width and height in pixels also gives a smaller file.")],
  sources=[("Apple: Crop, resize, or rotate an image in Preview on Mac", "https://support.apple.com/guide/preview/prvw2015/mac"),
           ("Apple: Combine PDFs in Preview on Mac (changes are saved automatically)", "https://support.apple.com/guide/preview/prvw43696/mac"),
           ("Apple: Perform quick actions in the Finder on Mac", "https://support.apple.com/guide/mac-help/mchl97ff9142/mac"),
           ("Apple: Export photos, videos, slideshows, and memories on Mac", "https://support.apple.com/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("How to convert HEIC to JPG on Mac", "{HOME}convert-heic-to-jpg-mac/", "Turn iPhone photos into JPGs, one or a batch."),
        ("How to compress a video on Mac", "{HOME}compress-video-mac/", "Make a clip small enough to send, as MP4."),
        ("Mintdrop tips, with short clips", "{HOME}mintdrop-tips/", "Shake to open the shelf, drag all out, convert images."),
        ("How to free up space on Mac: 10 safe ways", "{HOME}free-up-space-mac/", "Caches, downloads, large and duplicate files, old apps.")],
  alt="doi-kich-thuoc-anh-mac"),

# 33. doi-kich-thuoc-anh-mac (VI)
dict(
  lang="vi", slug="doi-kich-thuoc-anh-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách đổi kích thước, giảm dung lượng ảnh trên Mac | Tidymint",
  desc="Đổi kích thước, giảm dung lượng ảnh trên Mac bằng Xem trước, Tác vụ nhanh của Finder hay xuất từ Ảnh, hoặc thu nhỏ cả loạt ảnh về 1920 px trên kệ Mintdrop.",
  crumb="Đổi kích thước ảnh",
  h1="Cách đổi kích thước và giảm dung lượng ảnh trên Mac",
  dek="Thu nhỏ ảnh để gửi email, đăng web hay nộp biểu mẫu. macOS có sẵn ba cách, thêm một cách đổi cỡ cả loạt mà không cần mở file nào.",
  side="Đổi cỡ cả loạt ảnh về 1920 px ngay trên kệ.",
  tldr="",
  toc=[("xem-truoc", "Đổi cỡ bằng Xem trước"),
       ("finder", "Đổi cỡ từ Finder"),
       ("anh", "Xuất bản nhỏ hơn từ Ảnh"),
       ("tidymint", "Đổi cỡ cả loạt bằng Mintdrop"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Đổi kích thước ảnh trên Mac",
         ["Mở ảnh bằng Xem trước, rồi chọn Công cụ, Điều chỉnh kích cỡ.",
          "Nhập chiều rộng, chiều cao mới, hoặc chọn một kích cỡ ở menu Vừa trong.",
          "Giữ Chia tỷ lệ cân xứng để ảnh không bị méo."]),
  body='''
<p>Trang tuyển dụng đòi ảnh đại diện dưới một kích thước nhất định, mà ảnh từ máy chụp thì to quá. Bạn cần đúng tấm ảnh đó, chỉ nhỏ lại.</p>
<p class="answer"><b>Trả lời ngắn:</b> mở ảnh bằng <b>Xem trước</b>, chọn <b>Công cụ → Điều chỉnh kích cỡ</b>, nhập chiều rộng mới hoặc chọn một cỡ ở <b>Vừa trong</b>, để bật <b>Chia tỷ lệ cân xứng</b>. Xem trước lưu thẳng vào file, nên chọn <b>Tệp → Nhân bản</b> trước để giữ bản gốc.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng cho</th><th>Ghi chú</th></tr>
<tr><td>Xem trước: Công cụ → Điều chỉnh kích cỡ</td><td>Một hoặc nhiều ảnh đang mở</td><td>Có sẵn trong macOS, đúng từng px hoặc theo phần trăm</td></tr>
<tr><td>Finder: Tác vụ nhanh → Chuyển đổi hình ảnh</td><td>Một ảnh trong Finder hoặc trên màn hình nền</td><td>Có sẵn trong macOS, chọn cỡ nhỏ hơn</td></tr>
<tr><td>Ảnh: Tệp → Xuất</td><td>Ảnh trong thư viện Ảnh</td><td>Có sẵn trong macOS, xuất ra bản đã đổi cỡ</td></tr>
<tr><td>Mintdrop: Làm nhanh → Đổi cỡ ảnh</td><td>Mọi ảnh trên kệ</td><td>Tidymint Plus, file mới nằm cạnh file gốc</td></tr></table></div>

<h2 id="xem-truoc">Đổi kích thước ảnh bằng Xem trước</h2>
<p>Hợp khi cần đúng chiều rộng, chiều cao, hoặc theo phần trăm. Xem trước tự lưu mọi thay đổi, nên muốn giữ bản gốc thì chọn <b>Tệp → Nhân bản</b> trước.</p>
<ol>
<li>Mở ảnh bằng <b>Xem trước</b>.</li>
<li>Chọn <b>Công cụ → Điều chỉnh kích cỡ</b>.</li>
<li>Nhập chiều rộng, chiều cao mới, hoặc chọn một cỡ ở menu bật lên <b>Vừa trong</b>. Muốn đổi theo phần trăm, chọn <b>phần trăm</b> cạnh các ô nhập.</li>
<li>Giữ <b>Chia tỷ lệ cân xứng</b>: đổi một số, số kia tự đổi theo.</li>
</ol>
<p>Chọn cỡ ở Vừa trong thì một cạnh có thể nhỏ hơn cỡ đã chọn, để ảnh giữ đúng tỷ lệ.</p>
<h3>Làm file nhẹ hơn, không chỉ ảnh nhỏ hơn</h3>
<p>Cũng trong cửa sổ đó, chọn <b>Lấy mẫu lại hình ảnh</b> rồi nhập số nhỏ hơn ở <b>Độ phân giải</b>. Kích cỡ mới hiện ở dưới.</p>
<h3>Nhiều ảnh một lúc</h3>
<p>Mở các ảnh trong cùng một cửa sổ Xem trước, chọn hết ở thanh bên, rồi chọn <b>Công cụ → Điều chỉnh kích cỡ</b>.</p>

<h2 id="finder">Đổi cỡ từ Finder bằng Tác vụ nhanh</h2>
<p>Hợp với một ảnh khi bạn không muốn mở app nào.</p>
<ol>
<li>Giữ Control khi bấm vào ảnh, rồi chọn <b>Tác vụ nhanh</b>.</li>
<li>Bấm <b>Thêm</b>, rồi chọn <b>Chuyển đổi hình ảnh</b>.</li>
<li>Chọn định dạng và một kích cỡ nhỏ hơn.</li>
</ol>
<p>Apple ghi tác vụ này dùng để đổi ảnh sang định dạng khác hoặc kích cỡ nhỏ hơn, nên làm cả hai việc trong một lần được. Các Tác vụ nhanh này cũng nằm thành nút ở cuối khung Xem trước trong cửa sổ Finder.</p>

<h2 id="anh">Xuất bản nhỏ hơn từ app Ảnh</h2>
<p>Hợp khi ảnh nằm trong thư viện Ảnh.</p>
<ol>
<li>Trong app <b>Ảnh</b>, chọn các ảnh.</li>
<li>Chọn <b>Tệp → Xuất → Xuất [số] Ảnh</b>.</li>
<li>Chọn <b>Loại Ảnh</b>, ví dụ JPEG, rồi chọn cỡ ở menu bật lên <b>Kích cỡ</b>.</li>
<li>Bấm <b>Xuất</b>, chọn thư mục, rồi bấm <b>Xuất</b> lần nữa.</li>
</ol>
<div class="ptip"><p><b>Mẹo:</b> trong Xem trước, bỏ chọn <b>Lấy mẫu lại hình ảnh</b> trước khi đổi chiều rộng, chiều cao. Theo Apple, kích thước sẽ nhỏ đi mà không mất chi tiết nào.</p></div>

<h2 id="tidymint">Đổi cỡ cả loạt ảnh trên kệ Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Làm nhanh, phần của Mintdrop Plus, đổi cỡ mọi ảnh trên kệ theo cạnh dài, dù ảnh đến từ thư mục nào. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Thả ảnh lên kệ: lắc chuột khi đang kéo, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> trước.</li>
<li>Chọn những ảnh cần đổi, hoặc không chọn gì để đổi hết.</li>
<li>Bấm <b>Làm nhanh</b> ở cuối kệ, hoặc bấm chuột phải vào một dòng.</li>
<li>Chọn <b>Đổi cỡ ảnh</b>, rồi <b>Cạnh dài 1920 px</b>, một cỡ khác, <b>50%</b> hoặc <b>Tự nhập…</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-resize.jpg" alt="Bốn ảnh trên kệ Mintdrop: Làm nhanh → Đổi cỡ ảnh, cạnh dài từ 3840 tới 640 px." width="1600" height="1362" loading="lazy"><figcaption>Bốn ảnh trên kệ Mintdrop: Làm nhanh → Đổi cỡ ảnh, cạnh dài từ 3840 tới 640 px.</figcaption></figure>
<p>Mỗi kết quả là một file mới cạnh file gốc, tên kiểu "anh (1920px).jpg", cùng định dạng nếu máy ghi được. File gốc giữ nguyên. Ảnh vốn nhỏ hơn cỡ đã chọn thì để nguyên, kệ báo có mấy ảnh như vậy. <b>Tự nhập…</b> hỏi cạnh dài bao nhiêu px, còn <b>Lưu file mới</b> trên trang Mintdrop gom mọi kết quả vào một thư mục. Hoàn tác chuyển các file mới vào Thùng rác. Xem thêm clip ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Làm nhanh có trong Mintdrop Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("Đổi kích thước ảnh trên Mac mà không giảm chất lượng được không?",
        "Trong Xem trước, chọn Công cụ, Điều chỉnh kích cỡ và bỏ chọn Lấy mẫu lại hình ảnh trước khi đổi chiều rộng, chiều cao. Theo Apple, kích thước nhỏ đi mà không mất chi tiết. Dù sao vẫn nên giữ một bản gốc."),
       ("Đổi cỡ nhiều ảnh cùng lúc trên Mac thế nào?",
        "Mở các ảnh trong một cửa sổ Xem trước, chọn hết ở thanh bên rồi chọn Công cụ, Điều chỉnh kích cỡ. Trong Ảnh, chọn các ảnh rồi xuất với cỡ nhỏ hơn. Mintdrop đổi cỡ mọi ảnh trên kệ trong một bước."),
       ("Đổi cỡ bằng Xem trước có làm đổi file gốc không?",
        "Có. Xem trước tự lưu thay đổi, nên muốn giữ bản gốc thì chọn Tệp, Nhân bản trước. App Ảnh xuất ra một bản riêng, còn Mintdrop ghi file mới cạnh file gốc."),
       ("Giảm dung lượng ảnh trên Mac thế nào?",
        "Trong Xem trước, chọn Công cụ, Điều chỉnh kích cỡ, chọn Lấy mẫu lại hình ảnh rồi nhập Độ phân giải nhỏ hơn; dung lượng mới hiện ở dưới. Thu nhỏ chiều rộng, chiều cao tính bằng px cũng làm file nhẹ đi.")],
  sources=[("Apple: Cắt xén, định cỡ lại hoặc xoay hình ảnh trong Xem trước", "https://support.apple.com/vi-vn/guide/preview/prvw2015/mac"),
           ("Apple: Kết hợp các tệp PDF trong Xem trước (thay đổi được lưu tự động)", "https://support.apple.com/vi-vn/guide/preview/prvw43696/mac"),
           ("Apple: Thực hiện các tác vụ nhanh trong Finder trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl97ff9142/mac"),
           ("Apple: Xuất ảnh, video, bản trình chiếu và kỷ niệm trên máy Mac", "https://support.apple.com/vi-vn/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("Cách đổi đuôi HEIC sang JPG trên Mac", "{HOME}doi-heic-sang-jpg-mac/", "Đổi ảnh iPhone sang JPG, một ảnh hay cả loạt."),
        ("Cách nén video trên Mac", "{HOME}nen-video-mac/", "Làm clip đủ nhẹ để gửi, dạng MP4."),
        ("Mẹo Mintdrop, có clip ngắn", "{HOME}meo-mintdrop/", "Lắc chuột mở kệ, kéo cả kệ, đổi định dạng ảnh."),
        ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/", "Bộ nhớ đệm, file tải về, file lớn, file trùng, app cũ.")],
  alt="resize-image-mac"),

# 34. zip-files-mac (EN)
dict(
  lang="en", slug="zip-files-mac", topic="start", date="2026-12-18", read="4 min read", layout="A",
  title="How to Zip Files on Mac, and Unzip Them (2026) | Tidymint",
  desc="Zip files on Mac: Control-click and choose Compress, for one file or many. Unzip with a double-click, or zip files from different folders on Mintdrop.",
  crumb="Zip files",
  h1="How to Zip Files on Mac",
  dek="Turn a pile of files into one .zip that's easy to send, and open the ones you receive. Finder does both, and Mintdrop zips files from different folders.",
  side="Zip files from different folders into one .zip on the shelf.",
  tldr="",
  toc=[("one", "Zip a file or folder"),
       ("many", "Zip several files into one"),
       ("unzip", "Unzip a .zip file"),
       ("other", "Other ways to send many files"),
       ("tidymint", "Zip files from several folders"),
       ("faq", "FAQ")],
  howto=("Zip files on Mac",
         ["In Finder, select the files or folders.",
          "Control-click the selection.",
          "Choose Compress."]),
  body='''
<p>You need to email twenty photos and a few documents, and attaching them one at a time is slow. One .zip file carries them all.</p>
<p class="answer"><b>The short answer:</b> in Finder, select the files, Control-click them and choose <b>Compress</b>. One item becomes "name.zip"; several become "Archive.zip". To open a .zip you received, double-click it. Select several files first with <kbd>⌘</kbd>-click or <kbd>⌘</kbd> <kbd>A</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works on</th><th>Note</th></tr>
<tr><td>Finder: Control-click → Compress</td><td>Files and folders you select</td><td>Built into macOS</td></tr>
<tr><td>Finder: double-click the .zip</td><td>Any .zip you receive</td><td>Built into macOS, unzips next to it</td></tr>
<tr><td>Mintdrop: Quick actions → Compress into .zip</td><td>Files on the shelf, from any folders</td><td>Tidymint Plus, asks where to save</td></tr></table></div>

<h2 id="one">Zip a file or folder</h2>
<p>Good for one big folder you want to send or keep as a backup copy.</p>
<ol>
<li>In a Finder window or on the desktop, Control-click the file or folder.</li>
<li>Choose <b>Compress</b>.</li>
</ol>
<p>The .zip takes the name of the original item, and a zipped folder carries everything inside it. Apple notes compressed files take up less disk space, which helps for backups and for sending over the internet.</p>

<h2 id="many">Zip several files into one</h2>
<p>Good when files sit in the same folder and you want them in one attachment.</p>
<ol>
<li>Select the files: <kbd>⌘</kbd>-click each one, or <kbd>⌘</kbd> <kbd>A</kbd> for the whole window. More ways in <a href="{HOME}select-multiple-files-mac/">how to select multiple files</a>.</li>
<li>Control-click the selection.</li>
<li>Choose <b>Compress</b>.</li>
</ol>
<p>The result is called <b>Archive.zip</b>. Rename it before you send it, so the person on the other end knows what's inside.</p>
<h3>Only some files from a folder</h3>
<p>Click the first file and <kbd>⇧</kbd>-click the last to take a run of files, then <kbd>⌘</kbd>-click to add or drop single ones. Compress works on whatever is selected.</p>

<h2 id="unzip">Unzip a .zip file</h2>
<p>Double-click the .zip file. The unzipped item appears in the same folder as the .zip, which you can delete afterwards if you like.</p>
<div class="ptip"><p><b>Pro tip:</b> a .zip that won't open? Check that your Mac has enough free space for the unzipped files. If someone sent it, the file itself may be damaged: ask them to zip it again and resend it.</p></div>

<h2 id="other">Other ways to send many files as one</h2>
<ul>
<li><b>One PDF:</b> for documents and photos, Control-click the selection and choose Quick Actions → Create PDF. See <a href="{HOME}combine-pdf-mac/">how to combine PDF files</a>.</li>
<li><b>Smaller photos first:</b> big photos make a big .zip. See <a href="{HOME}resize-image-mac/">how to resize an image on Mac</a>.</li>
<li><b>Just moving them?</b> No .zip needed: drag the files to the other folder, and hold <kbd>⌥</kbd> to copy instead. See <a href="{HOME}select-multiple-files-mac/">how to select multiple files</a>.</li>
</ul>

<h2 id="tidymint">Zip files from several folders on the Mintdrop shelf</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Gather files from different folders on it, then zip them in one step with Quick actions, part of Mintdrop Plus. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drop the files on the shelf from each folder: shake the pointer while dragging, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> first.</li>
<li>Select the ones to zip, or select none to zip everything on the shelf.</li>
<li>Click <b>Quick actions</b> at the bottom of the shelf, or right-click a row.</li>
<li>Choose <b>Compress into .zip</b> (for several items, <b>Compress … items into one .zip</b>).</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-zip.jpg" alt="Four files from different folders on the shelf: Quick actions → Compress 4 items into one .zip." width="1600" height="1386" loading="lazy"><figcaption>Four files from different folders on the shelf: Quick actions → Compress 4 items into one .zip.</figcaption></figure>
<p>When the files come from different folders, Mintdrop asks where to save the .zip and suggests Downloads. Files from one folder are zipped right there. Names follow Finder: one item becomes "name.zip", several become "Archive.zip". Folders go in with everything inside them. Each item keeps its own name inside the archive, and the .zip is checked before it's put in place. A file with the same name is never overwritten: Mintdrop picks a new name, or the save panel asks first. It lands on the shelf, ready to drag into an email; Undo moves it to the Trash. More clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>Quick actions come with Mintdrop Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("How do I zip multiple files on a Mac?",
        "Select the files in Finder with Command-click or Command-A, Control-click the selection and choose Compress. macOS makes one file called Archive.zip. Rename it before you send it so the name says what's inside."),
       ("How do I unzip a file on Mac?",
        "Double-click the .zip file. The unzipped item appears in the same folder as the .zip, and you can delete the .zip afterwards if you like. If it won't open, first check that your Mac has enough free space."),
       ("Why won't my .zip file open?",
        "Make sure your Mac has enough free space for the unzipped item. If you received the file from someone else, it may be damaged on the way: ask them to zip it again and resend it."),
       ("Can I zip files from different folders into one .zip?",
        "Yes, with the Mintdrop shelf in Tidymint. Drop files from each folder on the shelf, then choose Quick actions, Compress into .zip. Mintdrop asks where to save it, and each file keeps its name inside.")],
  sources=[("Apple: Zip and unzip files and folders on Mac", "https://support.apple.com/guide/mac-help/mchlp2528/mac"),
           ("Apple: Select items on your Mac screen", "https://support.apple.com/guide/mac-help/mchlp1378/mac")],
  related=[],
  more=[("How to select multiple files on Mac", "{HOME}select-multiple-files-mac/", "Command-click, Shift-click, drag a box, Command-A."),
        ("How to combine PDF files on Mac", "{HOME}combine-pdf-mac/", "Merge PDFs and photos into one file, in order."),
        ("How to compress a video on Mac", "{HOME}compress-video-mac/", "Make a clip small enough to send, as MP4."),
        ("Gather files on one floating shelf", "{HOME}mintdrop-drop-shelf-mac/", "Drag files from several folders, then drop each where it goes.")],
  alt="nen-file-mac"),

# 34. nen-file-mac (VI)
dict(
  lang="vi", slug="nen-file-mac", topic="start", date="2026-12-18", read="4 phút đọc", layout="A",
  title="Cách nén file trên MacBook thành .zip và giải nén | Tidymint",
  desc="Nén file trên MacBook: giữ Control khi bấm rồi chọn Nén, cho một file hay nhiều file. Giải nén bằng bấm hai lần, hoặc nén file ở nhiều thư mục bằng Mintdrop.",
  crumb="Nén file",
  h1="Cách nén file trên MacBook",
  dek="Gom cả đống file thành một file .zip để gửi cho dễ, và mở file .zip bạn nhận được. Finder làm được cả hai, còn Mintdrop nén file từ nhiều thư mục.",
  side="Nén file từ nhiều thư mục thành một .zip ngay trên kệ.",
  tldr="",
  toc=[("mot", "Nén một file hay thư mục"),
       ("nhieu", "Nén nhiều file thành một"),
       ("giai-nen", "Giải nén file .zip"),
       ("khac", "Cách khác để gửi nhiều file"),
       ("tidymint", "Nén file từ nhiều thư mục"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Nén file trên MacBook",
         ["Trong Finder, chọn các file hoặc thư mục.",
          "Giữ Control khi bấm vào phần đã chọn.",
          "Chọn Nén."]),
  body='''
<p>Bạn cần gửi email 20 tấm ảnh và vài tài liệu, đính kèm từng file thì lâu. Một file .zip chở hết.</p>
<p class="answer"><b>Trả lời ngắn:</b> trong Finder, chọn các file, giữ Control khi bấm vào chúng rồi chọn <b>Nén</b>. Một mục thành "tên.zip"; nhiều mục thành "Archive.zip". Mở file .zip nhận được thì bấm hai lần vào nó. Chọn nhiều file trước bằng <kbd>⌘</kbd> + bấm hoặc <kbd>⌘</kbd> <kbd>A</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng cho</th><th>Ghi chú</th></tr>
<tr><td>Finder: giữ Control khi bấm → Nén</td><td>File và thư mục bạn chọn</td><td>Có sẵn trong macOS</td></tr>
<tr><td>Finder: bấm hai lần vào file .zip</td><td>File .zip bạn nhận được</td><td>Có sẵn trong macOS, giải nén ngay cạnh file</td></tr>
<tr><td>Mintdrop: Làm nhanh → Nén thành .zip</td><td>File trên kệ, từ nhiều thư mục</td><td>Tidymint Plus, hỏi chỗ lưu</td></tr></table></div>

<h2 id="mot">Nén một file hay thư mục</h2>
<p>Hợp với một thư mục lớn bạn muốn gửi đi hoặc giữ làm bản sao lưu.</p>
<ol>
<li>Trong cửa sổ Finder hoặc trên màn hình nền, giữ Control khi bấm vào file hay thư mục.</li>
<li>Chọn <b>Nén</b>.</li>
</ol>
<p>File .zip mang tên của mục gốc, nén thư mục thì mọi thứ bên trong đi theo. Theo Apple, file nén chiếm ít dung lượng hơn, tiện để sao lưu và gửi qua mạng.</p>

<h2 id="nhieu">Nén nhiều file thành một</h2>
<p>Hợp khi các file nằm chung một thư mục và bạn muốn gửi trong một file đính kèm.</p>
<ol>
<li>Chọn các file: giữ <kbd>⌘</kbd> bấm từng file, hoặc <kbd>⌘</kbd> <kbd>A</kbd> để chọn cả cửa sổ. Thêm cách khác ở <a href="{HOME}chon-nhieu-file-mac/">cách chọn nhiều file trên Mac</a>.</li>
<li>Giữ Control khi bấm vào phần đã chọn.</li>
<li>Chọn <b>Nén</b>.</li>
</ol>
<p>File tạo ra có tên <b>Archive.zip</b>. Đổi tên trước khi gửi, để người nhận biết bên trong có gì.</p>
<h3>Chỉ lấy vài file trong thư mục</h3>
<p>Bấm file đầu, giữ <kbd>⇧</kbd> bấm file cuối để lấy một dãy file, rồi giữ <kbd>⌘</kbd> bấm để thêm hay bỏ từng file. Nén áp cho đúng những gì đang được chọn.</p>

<h2 id="giai-nen">Giải nén file .zip</h2>
<p>Bấm hai lần vào file .zip. Mục đã giải nén hiện ra trong cùng thư mục với file .zip; xong rồi muốn thì xoá file .zip đi.</p>
<div class="ptip"><p><b>Mẹo:</b> file .zip không mở được? Kiểm tra máy còn đủ chỗ trống cho các file sau khi giải nén. Nếu file do người khác gửi, có thể file bị lỗi: nhờ họ nén lại và gửi lần nữa.</p></div>

<h2 id="khac">Cách khác để gửi nhiều file thành một</h2>
<ul>
<li><b>Một file PDF:</b> với tài liệu và ảnh, giữ Control khi bấm vào phần đã chọn, chọn Tác vụ nhanh → Tạo PDF. Xem <a href="{HOME}gop-file-pdf-mac/">cách gộp file PDF</a>.</li>
<li><b>Thu nhỏ ảnh trước:</b> ảnh lớn thì file .zip cũng lớn. Xem <a href="{HOME}doi-kich-thuoc-anh-mac/">cách đổi kích thước ảnh trên Mac</a>.</li>
<li><b>Chỉ cần chuyển chỗ?</b> Không cần .zip: kéo file sang thư mục kia, giữ <kbd>⌥</kbd> để sao chép. Xem <a href="{HOME}chon-nhieu-file-mac/">cách chọn nhiều file</a>.</li>
</ul>

<h2 id="tidymint">Nén file từ nhiều thư mục trên kệ Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Gom file từ nhiều thư mục lên kệ, rồi nén một lần bằng Làm nhanh, phần của Mintdrop Plus. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Thả file từ từng thư mục lên kệ: lắc chuột khi đang kéo, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> trước.</li>
<li>Chọn những file cần nén, hoặc không chọn gì để nén mọi thứ trên kệ.</li>
<li>Bấm <b>Làm nhanh</b> ở cuối kệ, hoặc bấm chuột phải vào một dòng.</li>
<li>Chọn <b>Nén thành .zip</b> (nhiều mục thì là <b>Nén … mục thành một .zip</b>).</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-zip.jpg" alt="Bốn file từ nhiều thư mục trên kệ: Làm nhanh → Nén 4 mục thành một .zip." width="1600" height="1386" loading="lazy"><figcaption>Bốn file từ nhiều thư mục trên kệ: Làm nhanh → Nén 4 mục thành một .zip.</figcaption></figure>
<p>File đến từ nhiều thư mục thì Mintdrop hỏi lưu .zip ở đâu, gợi ý thư mục Downloads. File cùng một thư mục thì nén ngay tại đó. Một mục thành "tên.zip", nhiều mục thành "Lưu trữ.zip". Thư mục được nén cùng mọi thứ bên trong. Mỗi mục giữ đúng tên của nó trong file nén, và file .zip được kiểm tra trước khi đặt vào chỗ. File trùng tên không bao giờ bị ghi đè: Mintdrop đặt tên mới, hoặc hộp lưu hỏi bạn trước. File .zip hiện lên kệ, kéo thẳng vào email được; Hoàn tác chuyển nó vào Thùng rác. Xem thêm clip ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Làm nhanh có trong Mintdrop Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("Nén nhiều file trên MacBook thế nào?",
        "Chọn các file trong Finder bằng Command + bấm hoặc Command-A, giữ Control khi bấm vào phần đã chọn rồi chọn Nén. macOS tạo một file tên Archive.zip. Đổi tên trước khi gửi để tên nói rõ bên trong có gì."),
       ("Giải nén file trên Mac thế nào?",
        "Bấm hai lần vào file .zip. Mục đã giải nén hiện ra trong cùng thư mục với file .zip, xong rồi muốn thì xoá file .zip đi. Nếu không mở được, trước hết kiểm tra máy còn đủ chỗ trống."),
       ("Vì sao file .zip không mở được?",
        "Kiểm tra máy còn đủ chỗ trống cho mục sau khi giải nén. Nếu file do người khác gửi, có thể file bị lỗi trên đường đi: nhờ họ nén lại và gửi lần nữa."),
       ("Nén file ở nhiều thư mục khác nhau vào một .zip được không?",
        "Được, bằng kệ Mintdrop trong Tidymint. Thả file từ từng thư mục lên kệ, rồi chọn Làm nhanh, Nén thành .zip. Mintdrop hỏi lưu ở đâu, và mỗi file giữ đúng tên của nó bên trong.")],
  sources=[("Apple: Nén và giải nén các tệp và thư mục trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp2528/mac"),
           ("Apple: Chọn các mục trên màn hình máy Mac của bạn", "https://support.apple.com/vi-vn/guide/mac-help/mchlp1378/mac")],
  related=[],
  more=[("Cách chọn nhiều file trên Mac", "{HOME}chon-nhieu-file-mac/", "Giữ ⌘ khi bấm, giữ Shift, kéo khung, ⌘A."),
        ("Cách gộp file PDF trên Mac", "{HOME}gop-file-pdf-mac/", "Gộp PDF và ảnh thành một file, đúng thứ tự."),
        ("Cách nén video trên Mac", "{HOME}nen-video-mac/", "Làm clip đủ nhẹ để gửi, dạng MP4."),
        ("Gom file từ nhiều nơi lên một kệ", "{HOME}mintdrop-ke-tha-file-mac/", "Kéo file từ nhiều thư mục, rồi thả từng file đúng chỗ.")],
  alt="zip-files-mac"),

# 35. compress-video-mac (EN)
dict(
  lang="en", slug="compress-video-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="How to Compress Video on Mac, Even to MP4 (2026) | Tidymint",
  desc="Compress a video on Mac with QuickTime Player, a Finder encode or a Photos export, or shrink it to an MP4 under 25 MB for email on the Mintdrop shelf.",
  crumb="Compress a video",
  h1="How to Compress a Video on Mac",
  dek="Make a video small enough to email, message or upload. Three ways are built into macOS, and one more turns it into an MP4 under a size you pick.",
  side="Shrink a video to an MP4 under 25 MB, right on the shelf.",
  tldr="",
  toc=[("quicktime", "Export a smaller copy in QuickTime"),
       ("finder", "Encode from Finder"),
       ("photos", "Export from Photos"),
       ("tidymint", "Compress to MP4 with Mintdrop"),
       ("faq", "FAQ")],
  howto=("Compress a video on Mac",
         ["Open the video in QuickTime Player.",
          "Choose File, Export As, then a smaller resolution such as 720p.",
          "Enter a name, choose where to save it, then click Save."]),
  body='''
<p>A two-minute clip from your phone is several hundred megabytes, and the email or chat app says it's too large. You need the same video, a lot lighter.</p>
<p class="answer"><b>The short answer:</b> open the video in <b>QuickTime Player</b>, choose <b>File → Export As</b> and pick a smaller resolution such as <b>720p</b> or <b>480p</b>. QuickTime saves a .mov copy and doesn't export MP4. For an MP4 under a set size, use <b>Compress video (MP4)</b> on the Mintdrop shelf (<kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>).</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works on</th><th>Note</th></tr>
<tr><td>QuickTime Player: File → Export As</td><td>One open video</td><td>Built into macOS, saves a .mov copy</td></tr>
<tr><td>Finder: Encode Selected Video Files</td><td>Videos you select in Finder</td><td>Built into macOS, lower resolution</td></tr>
<tr><td>Photos: File → Export</td><td>Videos in your library</td><td>Built into macOS, 480p to 4K</td></tr>
<tr><td>Mintdrop: Quick actions → Compress video (MP4)</td><td>Videos on the shelf</td><td>Tidymint Plus, MP4 under 25 MB</td></tr></table></div>

<h2 id="quicktime">Export a smaller copy in QuickTime Player</h2>
<p>Good for one video when a .mov file is fine. Exporting saves a copy, so the original stays as it is.</p>
<ol>
<li>Open the video in <b>QuickTime Player</b>.</li>
<li>Choose <b>File → Export As</b>, then <b>1080p</b>, <b>720p</b> or <b>480p</b>.</li>
<li>For 4K or 1080p, choose <b>Smaller File Size</b> in the Format pop-up menu.</li>
<li>Enter a name, choose where to save it, then click <b>Save</b>.</li>
</ol>
<p>To watch the progress, choose <b>Window → Show Export Progress</b>. Resolutions larger than your video are dimmed. Apple says 480p suits videos you plan to post online, and that QuickTime Player doesn't export movies as MP4 videos.</p>

<h2 id="finder">Encode from Finder</h2>
<p>Good when you don't want to open the video first.</p>
<ol>
<li>Control-click the video in Finder.</li>
<li>Choose <b>Encode Selected Video Files</b>.</li>
<li>Pick a lower resolution, then choose between higher quality and working on more devices.</li>
</ol>
<p>Select several videos first to encode them together. The same action can also pull just the audio out of a video.</p>

<h2 id="photos">Export from Photos</h2>
<p>Good when the video lives in your Photos library.</p>
<ol>
<li>In <b>Photos</b>, select the videos.</li>
<li>Choose <b>File → Export → Export [number] Videos</b>.</li>
<li>In <b>Movie Quality</b>, choose <b>720p</b> or <b>480p</b> for a smaller file. Apple suggests 480p for standard-definition TV, 720p or 1080p for HD screens.</li>
<li>Click <b>Export</b>, choose a folder, then click <b>Export</b> again.</li>
</ol>
<p>Apple's guides for these three ways offer resolutions and quality, not a target file size. Check the size in Finder after exporting, and go one step lower if it's still too big.</p>
<div class="ptip"><p><b>Pro tip:</b> exporting at 4K or 1080p from QuickTime? <b>Smaller File Size</b> saves as HEVC, while <b>Greater Compatibility</b> saves as H.264 for older devices. Not sure what the other person uses? Pick Greater Compatibility.</p></div>

<h2 id="tidymint">Compress to MP4 on the Mintdrop shelf</h2>
<p>Mintdrop is the floating file shelf in Tidymint. Its Quick actions, part of Mintdrop Plus, compress videos to MP4 by the size you need, not by a resolution you have to guess. Turn it on under <b>TOOLS › Mintdrop</b>.</p>
<ol>
<li>Drop the video on the shelf: shake the pointer while dragging, or press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> first.</li>
<li>Click <b>Quick actions</b> at the bottom of the shelf, or right-click the row.</li>
<li>Choose <b>Compress video (MP4)</b>.</li>
<li>Pick <b>For messages and email (under 25 MB)</b>, <b>For online stores (under 30 MB)</b> or <b>Smaller, still sharp (720p)</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-compress-video.jpg" alt="A 180 MB video on the shelf: Quick actions → Compress video (MP4), three size levels." width="1600" height="1362" loading="lazy"><figcaption>A 180 MB video on the shelf: Quick actions → Compress video (MP4), three size levels.</figcaption></figure>
<p>The result is an H.264 MP4 with its sound, and a phone video stays upright. The shelf shows progress and time left, and you can cancel. By default the smaller file takes the original's place and the original goes to the Trash; Undo puts it back. To keep both, turn on <b>Keep originals when compressing</b> on the Mintdrop page. A video already under the size is left as it is. Select several videos and each one is compressed in turn. Levels of your own, with a size limit or a maximum picture size, can be added under Quick actions on the Mintdrop page. More clips: <a href="{HOME}mintdrop-tips/">Mintdrop tips</a>.</p>
<p>Quick actions come with Mintdrop Plus, a one-time purchase: $3.99 per tool or $10.99 for all five. <a href="{HOME}plus/">See what Mintdrop Plus adds</a>.</p>
''',
  faq=[("Can QuickTime Player export a video as MP4?",
        "No. Apple says QuickTime Player exports movies as QuickTime .mov files using H.264 or HEVC, and doesn't export MP4. For an MP4, use Mintdrop's Compress video (MP4) or another app that writes MP4."),
       ("How do I compress a video for email on Mac?",
        "Export a 720p or 480p copy from QuickTime Player or Photos, then check the file size. With Mintdrop, choose Compress video (MP4), For messages and email, which aims for a file under 25 MB."),
       ("Does compressing a video replace the original?",
        "QuickTime Player and Photos save a separate copy. Mintdrop replaces the original by default and moves it to the Trash, where Undo can bring it back; turn on Keep originals when compressing to keep both."),
       ("Why are some resolutions greyed out in QuickTime?",
        "Apple says the Export menu dims resolutions larger than your movie, and shows sizes based on common video sizes. Choose one that is still available, such as 720p or 480p, for a smaller copy.")],
  sources=[("Apple: Export movies to other file formats and resolutions using QuickTime Player on Mac", "https://support.apple.com/guide/quicktime-player/qtp20e395859/mac"),
           ("Apple: Automation tips in QuickTime Player on Mac (Encode Selected Video Files)", "https://support.apple.com/guide/quicktime-player/qtp797f6599f/mac"),
           ("Apple: Export photos, videos, slideshows, and memories on Mac", "https://support.apple.com/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("How to resize an image on Mac", "{HOME}resize-image-mac/", "Preview, Finder, Photos, or a batch on the shelf."),
        ("How to zip files on Mac", "{HOME}zip-files-mac/", "Send many files as one, and open a .zip you get."),
        ("Mintdrop tips, with short clips", "{HOME}mintdrop-tips/", "Shake to open the shelf, drag all out, convert images."),
        ("How to find large files on Mac", "{HOME}find-large-files-mac/", "See which files and folders take the most space.")],
  alt="nen-video-mac"),

# 35. nen-video-mac (VI)
dict(
  lang="vi", slug="nen-video-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách nén video trên Mac, ra cả file MP4 (2026) | Tidymint",
  desc="Nén video trên Mac bằng QuickTime Player, Mã hóa trong Finder hay xuất từ Ảnh, hoặc thu video về MP4 dưới 25 MB để gửi Zalo, email ngay trên kệ Mintdrop.",
  crumb="Nén video",
  h1="Cách nén video trên Mac",
  dek="Làm video đủ nhẹ để gửi email, nhắn tin hay tải lên. macOS có sẵn ba cách, thêm một cách đổi sang MP4 dưới đúng dung lượng bạn chọn.",
  side="Thu video về MP4 dưới 25 MB ngay trên kệ.",
  tldr="",
  toc=[("quicktime", "Xuất bản nhẹ hơn bằng QuickTime"),
       ("finder", "Mã hóa từ Finder"),
       ("anh", "Xuất từ app Ảnh"),
       ("tidymint", "Nén sang MP4 bằng Mintdrop"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Nén video trên Mac",
         ["Mở video bằng QuickTime Player.",
          "Chọn Tệp, Xuất thành, rồi chọn độ phân giải nhỏ hơn như 720p.",
          "Đặt tên, chọn nơi lưu, rồi bấm Lưu."]),
  body='''
<p>Đoạn clip hai phút quay bằng điện thoại nặng vài trăm MB, và email hay app nhắn tin báo file quá lớn. Bạn cần đúng video đó, nhẹ đi nhiều.</p>
<p class="answer"><b>Trả lời ngắn:</b> mở video bằng <b>QuickTime Player</b>, chọn <b>Tệp → Xuất thành</b> rồi chọn độ phân giải nhỏ hơn như <b>720p</b> hoặc <b>480p</b>. QuickTime lưu bản sao dạng .mov, không xuất MP4. Cần MP4 dưới một dung lượng cố định thì dùng <b>Nén video (MP4)</b> trên kệ Mintdrop (<kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd>).</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng cho</th><th>Ghi chú</th></tr>
<tr><td>QuickTime Player: Tệp → Xuất thành</td><td>Một video đang mở</td><td>Có sẵn trong macOS, lưu bản sao .mov</td></tr>
<tr><td>Finder: Mã hóa Tệp Video Đã chọn</td><td>Video chọn trong Finder</td><td>Có sẵn trong macOS, hạ độ phân giải</td></tr>
<tr><td>Ảnh: Tệp → Xuất</td><td>Video trong thư viện Ảnh</td><td>Có sẵn trong macOS, từ 480p tới 4K</td></tr>
<tr><td>Mintdrop: Làm nhanh → Nén video (MP4)</td><td>Video trên kệ</td><td>Tidymint Plus, MP4 dưới 25 MB</td></tr></table></div>

<h2 id="quicktime">Xuất bản nhẹ hơn bằng QuickTime Player</h2>
<p>Hợp với một video khi file .mov là được. Xuất là lưu một bản sao, video gốc giữ nguyên.</p>
<ol>
<li>Mở video bằng <b>QuickTime Player</b>.</li>
<li>Chọn <b>Tệp → Xuất thành</b>, rồi chọn <b>1080p</b>, <b>720p</b> hoặc <b>480p</b>.</li>
<li>Với 4K hay 1080p, chọn <b>Kích cỡ tệp nhỏ hơn</b> ở menu bật lên Định dạng.</li>
<li>Đặt tên, chọn nơi lưu, rồi bấm <b>Lưu</b>.</li>
</ol>
<p>Muốn xem tiến trình, chọn <b>Cửa sổ → Hiển thị Tiến trình Xuất</b>. Độ phân giải lớn hơn video gốc sẽ bị làm mờ. Apple ghi 480p hợp với video định đăng lên mạng, và QuickTime Player không xuất phim dưới dạng video MP4.</p>

<h2 id="finder">Mã hóa từ Finder</h2>
<p>Hợp khi bạn không muốn mở video ra trước.</p>
<ol>
<li>Giữ Control khi bấm vào video trong Finder.</li>
<li>Chọn <b>Mã hóa Tệp Video Đã chọn</b>.</li>
<li>Chọn độ phân giải thấp hơn, rồi chọn ưu tiên chất lượng cao hơn hay tương thích với nhiều thiết bị hơn.</li>
</ol>
<p>Chọn nhiều video trước để mã hóa cùng lúc. Tác vụ này cũng tách riêng được phần âm thanh của video.</p>

<h2 id="anh">Xuất từ app Ảnh</h2>
<p>Hợp khi video nằm trong thư viện Ảnh.</p>
<ol>
<li>Trong app <b>Ảnh</b>, chọn các video.</li>
<li>Chọn <b>Tệp → Xuất → Xuất [số] Video</b>.</li>
<li>Ở <b>Chất lượng Phim</b>, chọn <b>720p</b> hoặc <b>480p</b> để file nhẹ hơn. Apple gợi ý 480p cho TV độ nét chuẩn, 720p hay 1080p cho màn hình độ nét cao.</li>
<li>Bấm <b>Xuất</b>, chọn thư mục, rồi bấm <b>Xuất</b> lần nữa.</li>
</ol>
<p>Hướng dẫn của Apple cho cả ba cách này chỉ cho chọn độ phân giải và chất lượng, không cho đặt dung lượng file. Xuất xong xem dung lượng trong Finder, còn nặng thì hạ thêm một mức.</p>
<div class="ptip"><p><b>Mẹo:</b> xuất 4K hay 1080p trong QuickTime? <b>Kích cỡ tệp nhỏ hơn</b> lưu dạng HEVC, còn <b>Độ tương thích cao hơn</b> lưu dạng H.264 cho máy cũ. Không rõ người nhận dùng máy gì thì chọn Độ tương thích cao hơn.</p></div>

<h2 id="tidymint">Nén sang MP4 trên kệ Mintdrop</h2>
<p>Mintdrop là kệ thả file nổi của Tidymint. Làm nhanh, phần của Mintdrop Plus, nén video sang MP4 theo dung lượng bạn cần, không phải đoán độ phân giải. Bật kệ ở <b>CÔNG CỤ › Mintdrop</b>.</p>
<ol>
<li>Thả video lên kệ: lắc chuột khi đang kéo, hoặc nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>S</kbd> trước.</li>
<li>Bấm <b>Làm nhanh</b> ở cuối kệ, hoặc bấm chuột phải vào dòng đó.</li>
<li>Chọn <b>Nén video (MP4)</b>.</li>
<li>Chọn <b>Gửi tin nhắn, email (dưới 25 MB)</b>, <b>Đăng bán hàng online (dưới 30 MB)</b> hoặc <b>Gọn mà vẫn nét (720p)</b>.</li>
</ol>
<figure class="fig-app wide"><img src="../mintdrop-compress-video.jpg" alt="Video 180 MB trên kệ: Làm nhanh → Nén video (MP4), ba mức dung lượng." width="1600" height="1362" loading="lazy"><figcaption>Video 180 MB trên kệ: Làm nhanh → Nén video (MP4), ba mức dung lượng.</figcaption></figure>
<p>Kết quả là file MP4 H.264 còn nguyên tiếng, video quay dọc vẫn đứng đúng chiều. Kệ hiện phần trăm và thời gian còn lại, bạn huỷ giữa chừng được. Mặc định file nhẹ hơn thế chỗ file gốc, file gốc vào Thùng rác; Hoàn tác trả lại. Muốn giữ cả hai, bật <b>Giữ file gốc khi nén</b> trên trang Mintdrop. Video vốn đã dưới mức thì để nguyên. Chọn nhiều video thì kệ nén lần lượt từng cái. Muốn có mức riêng, với giới hạn dung lượng hay cỡ khung tối đa, thêm ở mục Làm nhanh trên trang Mintdrop. Xem thêm clip ở <a href="{HOME}meo-mintdrop/">Mẹo Mintdrop</a>.</p>
<p>Làm nhanh có trong Mintdrop Plus, mua một lần: 3,99 USD mỗi công cụ hoặc 10,99 USD trọn gói. <a href="{HOME}plus/">Xem Mintdrop Plus có gì</a>.</p>
''',
  faq=[("QuickTime Player xuất video MP4 được không?",
        "Không. Apple ghi QuickTime Player xuất phim dạng .mov của QuickTime bằng H.264 hoặc HEVC, không xuất MP4. Cần MP4 thì dùng Nén video (MP4) của Mintdrop hoặc một app khác ghi được MP4."),
       ("Nén video để gửi email trên Mac thế nào?",
        "Xuất bản 720p hoặc 480p từ QuickTime Player hay app Ảnh, rồi xem dung lượng file. Với Mintdrop, chọn Nén video (MP4), mức Gửi tin nhắn, email, nhắm file dưới 25 MB."),
       ("Nén video có thay file gốc không?",
        "QuickTime Player và Ảnh lưu một bản riêng. Mintdrop mặc định thay file gốc và chuyển file gốc vào Thùng rác, Hoàn tác lấy lại được; bật Giữ file gốc khi nén để giữ cả hai."),
       ("Vì sao có độ phân giải bị làm mờ trong QuickTime?",
        "Theo Apple, menu Xuất làm mờ các độ phân giải lớn hơn phim gốc, và chỉ hiện các cỡ video thường dùng. Chọn một mức còn bấm được, như 720p hay 480p, để có bản nhẹ hơn.")],
  sources=[("Apple: Xuất phim thành các định dạng tệp và độ phân giải khác bằng QuickTime Player", "https://support.apple.com/vi-vn/guide/quicktime-player/qtp20e395859/mac"),
           ("Apple: Mẹo tự động hóa trong QuickTime Player (Mã hóa Tệp Video Đã chọn)", "https://support.apple.com/vi-vn/guide/quicktime-player/qtp797f6599f/mac"),
           ("Apple: Xuất ảnh, video, bản trình chiếu và kỷ niệm trên máy Mac", "https://support.apple.com/vi-vn/guide/photos/pht6e157c5f/mac")],
  related=[],
  more=[("Cách đổi kích thước ảnh trên Mac", "{HOME}doi-kich-thuoc-anh-mac/", "Xem trước, Finder, Ảnh, hoặc cả loạt trên kệ."),
        ("Cách nén file trên MacBook", "{HOME}nen-file-mac/", "Gửi nhiều file thành một, và mở file .zip nhận được."),
        ("Mẹo Mintdrop, có clip ngắn", "{HOME}meo-mintdrop/", "Lắc chuột mở kệ, kéo cả kệ, đổi định dạng ảnh."),
        ("Cách tìm file lớn trên Mac", "{HOME}tim-file-lon-tren-mac/", "Xem file và thư mục nào chiếm nhiều chỗ nhất.")],
  alt="compress-video-mac"),

]


# --- Wave 5, part C, Trash and windows (items 36 to 38), 18/12/2026, layout A.
GUIDES += [

# 36. empty-trash-mac (EN)
dict(
  lang="en", slug="empty-trash-mac", topic="disk", date="2026-12-18", read="5 min read", layout="A",
  title="How to Empty Trash on Mac: Shortcuts and Options | Tidymint",
  desc="Empty the Trash on Mac from the Dock, the Finder menu or with Shift-Command-Delete, delete one item at once, empty it on a schedule, or put files back.",
  crumb="Empty the Trash",
  h1="How to Empty the Trash on Mac",
  dek="Files in the Trash still take up space until you empty it. Here are the ways to do it, from the Dock, the Finder menu or the keyboard, plus how to empty it on a schedule.",
  side="See how big the Trash is, then empty it. Free to clean.",
  tldr="",
  toc=[("dock", "Empty the Trash from the Dock"),
       ("finder", "Empty it from the Finder menu"),
       ("one", "Delete one item right away"),
       ("auto", "Empty it after 30 days"),
       ("back", "Put something back first"),
       ("tidymint", "See and empty the Trash in Tidymint"),
       ("rules", "Empty it on a schedule with Trash rules"),
       ("faq", "FAQ")],
  howto=("Empty the Trash on Mac",
         ["Click the Trash icon in the Dock.",
          "Check what is in the Trash window.",
          "Click Empty in the top-right corner of the window.",
          "Confirm in the warning."]),
  body='''
<p>You moved a pile of files to the Trash, yet your Mac still says the disk is almost full. Files in the Trash keep their space until the Trash is emptied, so that last step is the one that counts.</p>
<p class="answer"><b>The short answer:</b> click the <b>Trash</b> in the Dock, then click <b>Empty</b> in the top-right corner of the window. Or choose <b>Finder → Empty Trash</b>, or press <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd> in Finder. Finder asks you to confirm, unless you turned the warning off. Once the Trash is emptied, those items are deleted for good.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Where</th><th>Note</th></tr>
<tr><td>Empty button</td><td>Trash window, opened from the Dock</td><td>Lets you look before you empty</td></tr>
<tr><td>Empty Trash, <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd></td><td>Finder menu</td><td>Add <kbd>⌥</kbd> to skip the warning</td></tr>
<tr><td>Remove items after 30 days</td><td>Finder Settings → Advanced</td><td>Runs on its own, deletes for good</td></tr>
<tr><td>Trash page in Tidymint</td><td>Tidymint sidebar</td><td>Size on your Mac and each drive; Trash rules empty by days or GB</td></tr></table></div>

<h2 id="dock">Empty the Trash from the Dock</h2>
<p>Good for you if you want to see what is in the Trash before it goes.</p>
<ol>
<li>Click the <b>Trash</b> icon in the Dock. A Finder window opens with everything in the Trash.</li>
<li>Look through the list. To keep something, take it out first (see <a href="#back">Put something back first</a>).</li>
<li>Click <b>Empty</b> in the top-right corner of the window.</li>
<li>Confirm in the warning.</li>
</ol>
<p>The items are deleted for good, and their space is free again.</p>

<h2 id="finder">Empty it from the Finder menu or the keyboard</h2>
<p>Good for you if you already know nothing in the Trash needs saving.</p>
<ol>
<li>Click a Finder window so Finder is the app in front.</li>
<li>Choose <b>Finder → Empty Trash</b>, or press <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd>.</li>
<li>Confirm in the warning.</li>
</ol>
<h3>Skip the warning</h3>
<p>Press <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd> to empty the Trash with no confirmation dialog. You can also hold <kbd>⌥</kbd> while you click <b>Empty</b> or choose <b>Empty Trash</b>, for that one time.</p>
<p>To turn the warning off for good, choose <b>Finder → Settings → Advanced</b> and deselect <b>Show warning before emptying the Trash</b>. It is there to stop you from deleting by accident, so think twice.</p>

<h2 id="one">Delete one item right away</h2>
<p>Good for you if one large file sits in the Trash and you want to keep the rest for now.</p>
<ol>
<li>Click the <b>Trash</b> icon in the Dock.</li>
<li>Control-click the item, then choose <b>Delete Immediately</b>.</li>
<li>Click <b>Delete</b> in the warning.</li>
</ol>
<p>Only that item is gone, for good. Everything else stays in the Trash.</p>

<h2 id="auto">Empty it after 30 days</h2>
<p>Good for you if you rarely pull anything back out of the Trash.</p>
<ol>
<li>In Finder, choose <b>Finder → Settings</b>, or press <kbd>⌘</kbd> <kbd>,</kbd>.</li>
<li>Click <b>Advanced</b>.</li>
<li>Select <b>Remove items from the Trash after 30 days</b>.</li>
</ol>
<p>Items that have been in the Trash for 30 days are deleted for good. Items you move to the Trash from iCloud Drive are removed after 30 days whatever this setting says.</p>
<div class="ptip"><p><b>Pro tip:</b> before you let anything empty the Trash on its own, keep a Time Machine backup or another copy of your files. That is how Apple suggests getting back something that was deleted from the Trash.</p></div>

<h2 id="back">Put something back first</h2>
<p>Until the Trash is emptied, nothing in it is lost.</p>
<ol>
<li>Click the <b>Trash</b> icon in the Dock.</li>
<li>Drag the item out of the window, or select it and choose <b>File → Put Back</b>.</li>
</ol>
<p>After the Trash is emptied, the item can no longer come back from the Trash.</p>

<h2 id="tidymint">See and empty the Trash in Tidymint</h2>
<p>Good for you if you clean with Tidymint and want the Trash size in the same window. It's free to clean.</p>
<ol>
<li>In Tidymint, click <b>Trash</b> in the sidebar, or press <kbd>⌘</kbd> <kbd>4</kbd>.</li>
<li>Read the size and number of items. A connected drive that holds Trash items gets its own line.</li>
<li>Click <b>Empty Trash</b>. Tidymint asks first and shows the number of items and their size.</li>
<li>Tidymint asks Finder to empty the Trash and updates the numbers.</li>
</ol>
<figure class="fig-app wide"><img src="../trash.jpg" alt="The Trash page in Tidymint: size, a line per drive, Empty Trash, and the last clean with Undo." width="1600" height="1079" loading="lazy"><figcaption>The Trash page in Tidymint: size, a line per drive, Empty Trash, and the last clean with Undo.</figcaption></figure>
<p>If Finder leaves items behind, the page says how many are left, and names the app holding them open when it can tell. The count leaves out items Finder moved to the Trash from iCloud Drive, so Finder may show more. If Tidymint says it could not empty the Trash, allow it to control Finder in <b>System Settings → Privacy &amp; Security → Automation</b>.</p>
<p>Everything Tidymint cleans goes to the Trash first. While those items are still there, the Trash page shows your last clean with an <b>Undo</b> button. Emptying cannot be undone.</p>

<h2 id="rules">Empty it on a schedule with Trash rules</h2>
<p>Good for you if you want a small Trash without thinking about it, with more choice than a fixed 30 days. Trash rules come with the full Plus set and are off until you turn them on.</p>
<ol>
<li>Open the <b>Trash</b> page in Tidymint and find <b>Empty itself</b>.</li>
<li>Turn on <b>Delete items older than</b> and pick 3 to 90 days, or <b>Keep the Trash under</b> and pick 1 to 50 GB. You can use both.</li>
<li>Tidymint counts what the rule would delete right now and asks. Click <b>Delete</b> to start, or <b>Cancel</b> to leave things as they were.</li>
</ol>
<p>Tidymint then checks the Trash a minute after it opens and every hour. Items are deleted for good, oldest first. A new item always stays at least a day, and items from your last clean stay while Undo can still bring them back.</p>
''',
  faq=[("Why is my Mac still full after I deleted files?",
        "Moving a file to the Trash doesn't free its space. The space comes back only when you empty the Trash. Click the Trash in the Dock and then Empty, or press Shift-Command-Delete in Finder."),
       ("Can I get files back after emptying the Trash?",
        "Not from the Trash: Apple says items removed from the Trash are permanently deleted. If you keep a Time Machine backup or another copy, get the file from there. Before emptying, use File, Put Back instead."),
       ("How do I empty the Trash without the warning?",
        "Press Option-Shift-Command-Delete, or hold Option when you click Empty. To stop the warning for good, open Finder Settings, click Advanced and deselect Show warning before emptying the Trash. Keeping it on guards against mistakes."),
       ("Does Tidymint empty the Trash on its own?",
        "Only if you ask. The Empty Trash button asks first and shows what will go. Trash rules, in the full Plus set, delete old or large items every hour, but they are off until you turn them on.")],
  sources=[("Apple: Delete files and folders on Mac", "https://support.apple.com/guide/mac-help/mchlp1093/mac"),
           ("Apple: Change Finder settings on Mac", "https://support.apple.com/guide/mac-help/mchlp2803/mac"),
           ("Apple: Mac keyboard shortcuts", "https://support.apple.com/102650"),
           ("Apple: Free up storage space on your Mac", "https://support.apple.com/102624")],
  related=[],
  more=[("How to free up space on Mac: 10 safe ways", "{HOME}free-up-space-mac/", "Caches, downloads, large and duplicate files, old apps."),
        ("How to Optimize Storage on Mac", "{HOME}optimize-storage-mac/", "What Store in iCloud, Optimize Storage and Empty Trash automatically do."),
        ("How to uninstall apps on Mac completely", "{HOME}uninstall-apps-mac/", "Remove an app and the files it leaves in Library."),
        ("Is Tidymint safe?", "{HOME}safety/", "The Trash, Undo, and how to check each promise yourself.")],
  alt="do-thung-rac-mac"),

# 36. do-thung-rac-mac (VI)
dict(
  lang="vi", slug="do-thung-rac-mac", topic="disk", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách đổ Thùng rác trên Mac, có phím tắt (2026) | Tidymint",
  desc="Đổ Thùng rác trên Mac từ Dock, menu Finder hoặc phím Shift-Command-Delete, xoá ngay một mục, tự đổ theo lịch, và cách lấy file ra trước khi đổ.",
  crumb="Đổ Thùng rác",
  h1="Cách đổ Thùng rác trên Mac",
  dek="File trong Thùng rác vẫn chiếm chỗ cho tới khi bạn đổ. Bài này gom các cách đổ từ Dock, menu Finder, bàn phím, và cách để Thùng rác tự đổ theo lịch.",
  side="Xem Thùng rác đang chiếm bao nhiêu, rồi đổ. Dọn dẹp miễn phí.",
  tldr="",
  toc=[("dock", "Đổ Thùng rác từ Dock"),
       ("finder", "Đổ từ menu Finder"),
       ("mot-muc", "Xoá ngay một mục"),
       ("tu-dong", "Tự đổ sau 30 ngày"),
       ("lay-lai", "Lấy file ra trước khi đổ"),
       ("tidymint", "Xem và đổ Thùng rác bằng Tidymint"),
       ("quy-tac", "Tự đổ theo quy tắc"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Đổ Thùng rác trên Mac",
         ["Bấm biểu tượng Thùng rác ở Dock.",
          "Xem lại các mục trong cửa sổ Thùng rác.",
          "Bấm Dọn sạch ở góc trên bên phải cửa sổ.",
          "Xác nhận trong hộp cảnh báo."]),
  body='''
<p>Bạn đã kéo cả đống file vào Thùng rác, mà Mac vẫn báo ổ gần đầy. File trong Thùng rác vẫn giữ chỗ cho tới khi bạn đổ, nên bước cuối này mới là bước trả lại dung lượng.</p>
<p class="answer"><b>Trả lời ngắn:</b> bấm <b>Thùng rác</b> ở Dock, rồi bấm <b>Dọn sạch</b> ở góc trên bên phải cửa sổ. Hoặc chọn <b>Finder → Dọn sạch Thùng rác</b>, hoặc nhấn <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd> trong Finder. Finder hỏi lại trước, trừ khi bạn đã tắt cảnh báo. Đổ xong, các mục đó bị xoá vĩnh viễn.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Ở đâu</th><th>Ghi chú</th></tr>
<tr><td>Nút Dọn sạch</td><td>Cửa sổ Thùng rác, mở từ Dock</td><td>Xem được trước khi đổ</td></tr>
<tr><td>Dọn sạch Thùng rác, <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd></td><td>Menu Finder</td><td>Thêm <kbd>⌥</kbd> để bỏ qua cảnh báo</td></tr>
<tr><td>Xoá mục sau 30 ngày</td><td>Finder → Cài đặt → Nâng cao</td><td>Tự chạy, xoá vĩnh viễn</td></tr>
<tr><td>Trang Thùng rác của Tidymint</td><td>Thanh bên Tidymint</td><td>Dung lượng trên máy và từng ổ; Tự dọn theo ngày hoặc GB</td></tr></table></div>

<h2 id="dock">Đổ Thùng rác từ Dock</h2>
<p>Hợp với bạn nếu muốn xem trong Thùng rác có gì trước khi đổ.</p>
<ol>
<li>Bấm biểu tượng <b>Thùng rác</b> ở Dock. Một cửa sổ Finder mở ra với mọi thứ trong Thùng rác.</li>
<li>Xem qua danh sách. Muốn giữ mục nào, lấy nó ra trước (xem <a href="#lay-lai">Lấy file ra trước khi đổ</a>).</li>
<li>Bấm <b>Dọn sạch</b> ở góc trên bên phải cửa sổ.</li>
<li>Xác nhận trong hộp cảnh báo.</li>
</ol>
<p>Các mục bị xoá vĩnh viễn, và chỗ trống trả lại cho ổ.</p>

<h2 id="finder">Đổ từ menu Finder hoặc bàn phím</h2>
<p>Hợp với bạn nếu đã chắc không còn gì cần giữ trong Thùng rác.</p>
<ol>
<li>Bấm vào một cửa sổ Finder để Finder là app phía trước.</li>
<li>Chọn <b>Finder → Dọn sạch Thùng rác</b>, hoặc nhấn <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd>.</li>
<li>Xác nhận trong hộp cảnh báo.</li>
</ol>
<h3>Bỏ qua hộp cảnh báo</h3>
<p>Nhấn <kbd>⌥</kbd> <kbd>⇧</kbd> <kbd>⌘</kbd> <kbd>⌫</kbd> để đổ Thùng rác mà không có hộp xác nhận. Bạn cũng có thể giữ <kbd>⌥</kbd> khi bấm <b>Dọn sạch</b> hoặc chọn <b>Dọn sạch Thùng rác</b>, chỉ cho lần đó.</p>
<p>Muốn tắt hẳn cảnh báo, chọn <b>Finder → Cài đặt → Nâng cao</b>, bỏ chọn <b>Hiển thị cảnh báo trước khi dọn sạch Thùng rác</b>. Cảnh báo này giúp bạn không lỡ tay xoá, nên cân nhắc trước khi tắt.</p>

<h2 id="mot-muc">Xoá ngay một mục</h2>
<p>Hợp với bạn khi có một file lớn trong Thùng rác, còn các mục khác muốn giữ thêm ít lâu.</p>
<ol>
<li>Bấm biểu tượng <b>Thùng rác</b> ở Dock.</li>
<li>Giữ Control khi bấm vào mục đó, chọn <b>Xóa ngay lập tức</b>.</li>
<li>Bấm <b>Xóa</b> trong hộp cảnh báo.</li>
</ol>
<p>Chỉ mục đó bị xoá vĩnh viễn. Các mục khác vẫn nằm trong Thùng rác.</p>

<h2 id="tu-dong">Tự đổ sau 30 ngày</h2>
<p>Hợp với bạn nếu hiếm khi lấy gì ra khỏi Thùng rác.</p>
<ol>
<li>Trong Finder, chọn <b>Finder → Cài đặt</b>, hoặc nhấn <kbd>⌘</kbd> <kbd>,</kbd>.</li>
<li>Bấm <b>Nâng cao</b>.</li>
<li>Chọn <b>Xóa các mục khỏi Thùng rác sau 30 ngày</b>.</li>
</ol>
<p>Mục nằm trong Thùng rác đủ 30 ngày bị xoá vĩnh viễn. Mục bạn chuyển vào Thùng rác từ iCloud Drive luôn bị dọn sau 30 ngày, dù cài đặt này bật hay tắt.</p>
<div class="ptip"><p><b>Mẹo:</b> trước khi để Thùng rác tự đổ, nên có bản sao lưu Time Machine hoặc một bản sao khác. Đó là cách Apple gợi ý để lấy lại thứ đã bị xoá khỏi Thùng rác.</p></div>

<h2 id="lay-lai">Lấy file ra trước khi đổ</h2>
<p>Chừng nào chưa đổ, mọi thứ trong Thùng rác vẫn còn nguyên.</p>
<ol>
<li>Bấm biểu tượng <b>Thùng rác</b> ở Dock.</li>
<li>Kéo mục đó ra khỏi cửa sổ, hoặc chọn mục rồi chọn <b>Tệp → Đưa trở lại</b>.</li>
</ol>
<p>Đã đổ Thùng rác thì mục đó không lấy lại từ Thùng rác được nữa.</p>

<h2 id="tidymint">Xem và đổ Thùng rác bằng Tidymint</h2>
<p>Hợp với bạn nếu đang dọn máy bằng Tidymint và muốn thấy dung lượng Thùng rác ngay trong cùng cửa sổ. Dọn dẹp miễn phí.</p>
<ol>
<li>Trong Tidymint, bấm <b>Thùng rác</b> ở thanh bên, hoặc nhấn <kbd>⌘</kbd> <kbd>4</kbd>.</li>
<li>Xem dung lượng và số mục. Ổ cắm ngoài có mục trong Thùng rác thì hiện một dòng riêng.</li>
<li>Bấm <b>Đổ Thùng rác</b>. Tidymint hỏi lại trước, kèm số mục và dung lượng.</li>
<li>Tidymint nhờ Finder đổ Thùng rác, rồi cập nhật con số.</li>
</ol>
<figure class="fig-app wide"><img src="../trash.jpg" alt="Trang Thùng rác của Tidymint: dung lượng, một dòng cho từng ổ, nút Đổ Thùng rác, và lần dọn vừa rồi kèm Hoàn tác." width="1600" height="1079" loading="lazy"><figcaption>Trang Thùng rác của Tidymint: dung lượng, một dòng cho từng ổ, nút Đổ Thùng rác, và lần dọn vừa rồi kèm Hoàn tác.</figcaption></figure>
<p>Nếu Finder chưa đổ hết, trang báo còn bao nhiêu mục, và nêu tên app đang giữ file khi tìm ra. Con số không gồm các mục Finder chuyển vào Thùng rác từ iCloud Drive, nên Finder có thể hiện nhiều hơn. Nếu Tidymint báo chưa đổ được Thùng rác, hãy cho Tidymint điều khiển Finder trong <b>Cài đặt hệ thống → Quyền riêng tư &amp; Bảo mật → Tự động hoá</b>.</p>
<p>Mọi thứ Tidymint dọn luôn vào Thùng rác trước. Khi các mục đó còn trong Thùng rác, trang Thùng rác hiện lần dọn vừa rồi kèm nút <b>Hoàn tác</b>. Đổ rồi thì không lấy lại được.</p>

<h2 id="quy-tac">Tự đổ theo quy tắc với Tự dọn Thùng rác</h2>
<p>Hợp với bạn nếu muốn Thùng rác luôn gọn mà không phải nhớ, và muốn chọn số ngày khác 30. Tự dọn Thùng rác có trong Plus trọn gói, tắt sẵn cho tới khi bạn bật.</p>
<ol>
<li>Mở trang <b>Thùng rác</b> trong Tidymint, tìm mục <b>Tự dọn</b>.</li>
<li>Bật <b>Xoá món nằm lâu hơn</b> và chọn từ 3 tới 90 ngày, hoặc <b>Giữ Thùng rác dưới</b> và chọn từ 1 tới 50 GB. Bật cả hai cũng được.</li>
<li>Tidymint đếm trước những gì quy tắc sẽ xoá ngay lúc đó và hỏi bạn. Bấm <b>Xoá</b> để bắt đầu, hoặc <b>Huỷ</b> để giữ nguyên.</li>
</ol>
<p>Sau đó Tidymint kiểm Thùng rác một phút sau khi mở app và mỗi giờ. Các mục bị xoá hẳn, mục cũ nhất trước. Mục mới vào luôn được giữ ít nhất một ngày, và mục của lần dọn vừa rồi được chừa lại khi còn Hoàn tác được.</p>
''',
  faq=[("Vì sao xoá file rồi mà Mac vẫn đầy?",
        "Chuyển file vào Thùng rác chưa trả lại chỗ trống. Dung lượng chỉ trở lại khi bạn đổ Thùng rác. Bấm Thùng rác ở Dock rồi bấm Dọn sạch, hoặc nhấn Shift-Command-Delete trong Finder."),
       ("Đổ Thùng rác rồi có lấy lại file được không?",
        "Không lấy lại từ Thùng rác được: Apple ghi rõ mục bị xoá khỏi Thùng rác là xoá vĩnh viễn. Nếu có bản sao lưu Time Machine hoặc bản sao khác, lấy file từ đó. Trước khi đổ, dùng Tệp, Đưa trở lại."),
       ("Làm sao đổ Thùng rác mà không hiện cảnh báo?",
        "Nhấn Option-Shift-Command-Delete, hoặc giữ Option khi bấm Dọn sạch. Muốn tắt hẳn, mở Finder, Cài đặt, Nâng cao, bỏ chọn Hiển thị cảnh báo trước khi dọn sạch Thùng rác."),
       ("Tidymint có tự đổ Thùng rác không?",
        "Chỉ khi bạn bảo. Nút Đổ Thùng rác luôn hỏi trước và nói rõ sẽ xoá bao nhiêu. Tự dọn Thùng rác trong Plus trọn gói xoá mục cũ hoặc lớn mỗi giờ, nhưng tắt sẵn cho tới khi bạn bật.")],
  sources=[("Apple: Xóa tệp và thư mục trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp1093/mac"),
           ("Apple: Thay đổi cài đặt Finder trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp2803/mac"),
           ("Apple: Phím tắt trên máy Mac", "https://support.apple.com/vi-vn/102650"),
           ("Apple: Giải phóng dung lượng lưu trữ trên máy Mac", "https://support.apple.com/vi-vn/102624")],
  related=[],
  more=[("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/", "Bộ nhớ đệm, file tải về, file lớn, file trùng, app cũ."),
        ("Tối ưu hóa dung lượng trên Mac", "{HOME}toi-uu-dung-luong-mac/", "Lưu trữ vào iCloud, Tối ưu hóa Dung lượng, Tự động dọn sạch Thùng rác."),
        ("Cách xoá ứng dụng trên MacBook sạch hoàn toàn", "{HOME}xoa-ung-dung-macbook/", "Gỡ app và phần nó để lại trong Library."),
        ("Tidymint có an toàn không?", "{HOME}an-toan/", "Thùng rác, Hoàn tác, và cách tự kiểm từng lời hứa.")],
  alt="empty-trash-mac"),

# 37. switch-between-windows-mac (EN)
dict(
  lang="en", slug="switch-between-windows-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="How to Switch Between Windows on Mac (2026) | Tidymint",
  desc="Switch between windows on Mac with Command-Tab and Command-`, see every window in Mission Control, show the desktop, and set up hot corners.",
  crumb="Switch between windows",
  h1="How to Switch Between Windows on Mac",
  dek="Jump between apps, between windows of one app, or see every window at once. Plus the keys to show the desktop, how to set hot corners, and a way to stop switching back and forth.",
  side="Two windows side by side with one key. No more switching back and forth.",
  tldr="",
  toc=[("apps", "Switch apps with Command-Tab"),
       ("same", "Switch windows of the same app"),
       ("mission", "See every window in Mission Control"),
       ("desktop", "Show the desktop"),
       ("corners", "Set up hot corners"),
       ("hide", "Hide or minimize what's in the way"),
       ("mintangle", "Put two windows side by side with Mintangle"),
       ("faq", "FAQ")],
  howto=("Switch between windows on Mac",
         ["Press and hold Command, then press Tab to see your open apps.",
          "Press Tab again, or an arrow key, to pick an app, then let go.",
          "Press Command-Grave accent to move to the next window of the same app.",
          "Press Control-Up Arrow to see every open window in Mission Control."]),
  body='''
<p>A browser, a document and a chat are open, and the window you need is always underneath. Clicking around the Dock works, but a few keys get you there faster.</p>
<p class="answer"><b>The short answer:</b> press <kbd>⌘</kbd> <kbd>Tab</kbd> to switch apps, and <kbd>⌘</kbd> <kbd>`</kbd> to switch between windows of the same app. Press <kbd>⌃</kbd> <kbd>↑</kbd> to see every open window in Mission Control. To show the desktop, press <kbd>Fn</kbd> <kbd>H</kbd> or <kbd>Fn</kbd> <kbd>F11</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Shows</th><th>Keys</th></tr>
<tr><td>App switcher</td><td>Your open apps</td><td><kbd>⌘</kbd> <kbd>Tab</kbd></td></tr>
<tr><td>Same-app windows</td><td>The next window of the app in front</td><td><kbd>⌘</kbd> <kbd>`</kbd></td></tr>
<tr><td>Mission Control</td><td>Every open window; <kbd>⌃</kbd> <kbd>↓</kbd> for one app</td><td><kbd>⌃</kbd> <kbd>↑</kbd></td></tr>
<tr><td>Show desktop</td><td>The desktop, windows moved aside</td><td><kbd>Fn</kbd> <kbd>H</kbd>, <kbd>Fn</kbd> <kbd>F11</kbd></td></tr></table></div>

<h2 id="apps">Switch apps with Command-Tab</h2>
<p>Good for you when the window you need belongs to a different app.</p>
<ol>
<li>Press and hold <kbd>⌘</kbd>, then press <kbd>Tab</kbd>. Your open apps show in a row.</li>
<li>Keep holding <kbd>⌘</kbd>. Press <kbd>Tab</kbd> again, or <kbd>←</kbd> and <kbd>→</kbd>, to move to the app you want.</li>
<li>Let go of <kbd>⌘</kbd>. That app comes to the front.</li>
</ol>
<p>Changed your mind? Press <kbd>Esc</kbd> or the Period key before you let go.</p>
<div class="ptip"><p><b>Pro tip:</b> a quick <kbd>⌘</kbd> <kbd>Tab</kbd> jumps to the app you used just before. Press it again to jump back. It's the fastest way to go back and forth between two apps.</p></div>

<h2 id="same">Switch windows of the same app</h2>
<p>Good for you with two browser windows or two documents open in one app. Command-Tab only switches apps, so it won't help here.</p>
<ol>
<li>Click any window of the app.</li>
<li>Press <kbd>⌘</kbd> <kbd>`</kbd> (the Grave accent key). Each press brings the next window of that app to the front.</li>
</ol>

<h2 id="mission">See every window in Mission Control</h2>
<p>Good for you when you can't remember which app the window is in.</p>
<ol>
<li>Press the <b>Mission Control</b> key, or <kbd>⌃</kbd> <kbd>↑</kbd>. On a trackpad, swipe up with three or four fingers, depending on your Trackpad settings.</li>
<li>Every open window on the desktop is laid out in a single layer. Full-screen apps and other desktops appear as thumbnails in the Spaces bar along the top.</li>
<li>Click the window you want.</li>
</ol>
<h3>Only the windows of one app</h3>
<p>Press <kbd>⌃</kbd> <kbd>↓</kbd> to show all open windows of the app in front.</p>

<h2 id="desktop">Show the desktop</h2>
<p>Good for you when you need a file on the desktop and every window is in the way.</p>
<ul>
<li><b>Keyboard:</b> press <kbd>⌘</kbd> and the Mission Control key, <kbd>Fn</kbd> <kbd>H</kbd>, or <kbd>Fn</kbd> <kbd>F11</kbd>. Open windows move aside.</li>
<li><b>Trackpad:</b> spread your thumb and three fingers apart.</li>
<li><b>Click the wallpaper:</b> in <b>System Settings → Desktop &amp; Dock</b>, set <b>Show Desktop</b> to <b>Always on Wallpaper Click</b>. The other choice, <b>Only in Stage Manager on Click</b>, does it only while Stage Manager is on.</li>
</ul>

<h2 id="corners">Set up hot corners</h2>
<p>A hot corner runs an action when you move the pointer into a corner of the screen. Good for you if you prefer the mouse to the keyboard.</p>
<ol>
<li>Open <b>System Settings</b>, then click <b>Desktop &amp; Dock</b> in the sidebar. You may need to scroll down.</li>
<li>Click <b>Hot Corners</b>.</li>
<li>For each corner you want to use, open its pop-up menu and choose an action, such as <b>Notification Center</b>, <b>Apps</b> or <b>Lock Screen</b>.</li>
<li>Click <b>Done</b>.</li>
</ol>
<h3>Stop corners from firing by accident</h3>
<p>Hold <kbd>⌘</kbd>, <kbd>⇧</kbd>, <kbd>⌥</kbd> or <kbd>⌃</kbd> while you choose the action. The corner then works only while you hold that key.</p>

<h2 id="hide">Hide or minimize what's in the way</h2>
<ul>
<li><kbd>⌘</kbd> <kbd>H</kbd> hides the windows of the app in front.</li>
<li><kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>H</kbd> keeps the app in front and hides all the others.</li>
<li><kbd>⌘</kbd> <kbd>M</kbd> minimizes the front window to the Dock. <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>M</kbd> minimizes every window of that app.</li>
</ul>

<h2 id="mintangle">Put two windows side by side with Mintangle</h2>
<p>Switching between the same two windows all day? Put them next to each other instead. Mintangle, the window tool in Tidymint, snaps the front window to half of the screen with one key.</p>
<ol>
<li>In Tidymint, choose <b>TOOLS › Mintangle</b> in the sidebar and click <b>Turn on and grant permission</b>. macOS asks you to switch Tidymint on in <b>Privacy &amp; Security › Accessibility</b>.</li>
<li>Click the first window and press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>←</kbd>. It takes the left half.</li>
<li>Click the second window and press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>→</kbd>. It takes the right half.</li>
</ol>
<figure class="fig-app fig-vid wide"><video src="../videos/mintangle/split-halves.mp4" autoplay loop muted playsinline preload="metadata" width="1280" height="720" aria-label="Two windows put side by side with Control-Option and the arrow keys"></video><figcaption>Two windows put side by side with Control-Option and the arrow keys.</figcaption></figure>
<p>Both windows stay in view, so there is nothing to switch. On macOS 15 and later you can also press <kbd>Fn</kbd> <kbd>⌃</kbd> with an arrow key for a half; Mintangle adds keys for the four corners too. All the keys: <a href="{HOME}mintangle-window-tiling-mac/">how to split screen on Mac</a>. Each one in a short clip: <a href="{HOME}mintangle-tips/">Mintangle tips</a>.</p>
''',
  faq=[("How do I switch between windows of the same app on Mac?",
        "Press Command-Grave accent (the ` key). Each press brings the next window of the app in front to the top. To see all of that app's windows at once, press Control-Down Arrow."),
       ("What is the shortcut to show the desktop on Mac?",
        "Press Command and the Mission Control key, Fn-H, or Fn-F11. On a trackpad, spread your thumb and three fingers apart. You can also show the desktop by clicking the wallpaper, set in Desktop & Dock settings."),
       ("How do I turn on hot corners on a Mac?",
        "Open System Settings, click Desktop & Dock, then click Hot Corners. Pick an action for each corner from its pop-up menu and click Done. Hold a key such as Command while choosing to avoid accidental triggers."),
       ("Why doesn't Command-Tab show all my windows?",
        "Command-Tab switches between apps, not windows. To move between windows of the same app, press Command-Grave accent. To see every open window at once, open Mission Control with Control-Up Arrow.")],
  sources=[("Apple: Mac keyboard shortcuts", "https://support.apple.com/102650"),
           ("Apple: Work with app windows on Mac", "https://support.apple.com/guide/mac-help/mchlp2469/mac"),
           ("Apple: View open windows and spaces in Mission Control on Mac", "https://support.apple.com/guide/mac-help/mh35798/mac"),
           ("Apple: Use hot corners on Mac", "https://support.apple.com/guide/mac-help/mchlp3000/mac"),
           ("Apple: Change Desktop & Dock settings on Mac", "https://support.apple.com/guide/mac-help/mchlp1119/mac"),
           ("Apple: Mac window tiling icons & keyboard shortcuts", "https://support.apple.com/guide/mac-help/mchl9674d0b0/mac")],
  related=[],
  more=[("How to Split Screen on Mac: Two Windows Side by Side", "{HOME}mintangle-window-tiling-mac/", "Halves and corners with one key, or drag to an edge."),
        ("How to Go Full Screen on Mac", "{HOME}full-screen-mac/", "Enter and exit full screen, and fill the screen without it."),
        ("How to Move a Window to Another Monitor on Mac", "{HOME}move-window-to-another-monitor-mac/", "Send a window to your second display."),
        ("Mintangle tips", "{HOME}mintangle-tips/", "Every Mintangle shortcut in a short clip.")],
  alt="chuyen-cua-so-mac"),

# 37. chuyen-cua-so-mac (VI)
dict(
  lang="vi", slug="chuyen-cua-so-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Cách chuyển qua lại giữa các cửa sổ trên Mac | Tidymint",
  desc="Chuyển cửa sổ trên Mac bằng Command-Tab và Command-`, xem mọi cửa sổ trong Mission Control, hiện màn hình nền, và cài góc nóng để dùng chuột cho nhanh.",
  crumb="Chuyển cửa sổ",
  h1="Cách chuyển qua lại giữa các cửa sổ trên Mac",
  dek="Nhảy giữa các app, giữa các cửa sổ của cùng một app, hoặc xem mọi cửa sổ cùng lúc. Kèm phím hiện màn hình nền, cách cài góc nóng, và cách khỏi phải chuyển qua lại.",
  side="Hai cửa sổ cạnh nhau bằng một phím. Khỏi phải chuyển qua lại.",
  tldr="",
  toc=[("app", "Chuyển app bằng Command-Tab"),
       ("cung-app", "Chuyển cửa sổ trong cùng một app"),
       ("mission", "Xem mọi cửa sổ trong Mission Control"),
       ("man-hinh-nen", "Hiện màn hình nền"),
       ("goc-nong", "Cài góc nóng"),
       ("an", "Ẩn hoặc thu nhỏ cửa sổ vướng"),
       ("mintangle", "Đặt hai cửa sổ cạnh nhau bằng Mintangle"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Chuyển qua lại giữa các cửa sổ trên Mac",
         ["Nhấn giữ Command, rồi nhấn Tab để thấy các app đang mở.",
          "Nhấn Tab lần nữa, hoặc phím mũi tên, để chọn app, rồi thả tay.",
          "Nhấn Command-Dấu huyền để sang cửa sổ kế tiếp của cùng app.",
          "Nhấn Control-Mũi tên lên để xem mọi cửa sổ trong Mission Control."]),
  body='''
<p>Trình duyệt, file Word và app chat cùng mở, và cửa sổ bạn cần lúc nào cũng nằm bên dưới. Bấm qua Dock vẫn được, nhưng vài phím tắt đưa bạn tới nhanh hơn.</p>
<p class="answer"><b>Trả lời ngắn:</b> nhấn <kbd>⌘</kbd> <kbd>Tab</kbd> để chuyển app, và <kbd>⌘</kbd> <kbd>`</kbd> để chuyển giữa các cửa sổ của cùng một app. Nhấn <kbd>⌃</kbd> <kbd>↑</kbd> để xem mọi cửa sổ đang mở trong Mission Control. Muốn hiện màn hình nền, nhấn <kbd>Fn</kbd> <kbd>H</kbd> hoặc <kbd>Fn</kbd> <kbd>F11</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Hiện gì</th><th>Phím</th></tr>
<tr><td>Chuyển app</td><td>Các app đang mở</td><td><kbd>⌘</kbd> <kbd>Tab</kbd></td></tr>
<tr><td>Cửa sổ cùng app</td><td>Cửa sổ kế tiếp của app phía trước</td><td><kbd>⌘</kbd> <kbd>`</kbd></td></tr>
<tr><td>Mission Control</td><td>Mọi cửa sổ đang mở; <kbd>⌃</kbd> <kbd>↓</kbd> cho một app</td><td><kbd>⌃</kbd> <kbd>↑</kbd></td></tr>
<tr><td>Hiện màn hình nền</td><td>Màn hình nền, cửa sổ dạt sang bên</td><td><kbd>Fn</kbd> <kbd>H</kbd>, <kbd>Fn</kbd> <kbd>F11</kbd></td></tr></table></div>

<h2 id="app">Chuyển app bằng Command-Tab</h2>
<p>Hợp với bạn khi cửa sổ cần tìm thuộc một app khác.</p>
<ol>
<li>Nhấn và giữ <kbd>⌘</kbd>, rồi nhấn <kbd>Tab</kbd>. Các app đang mở hiện thành một hàng.</li>
<li>Vẫn giữ <kbd>⌘</kbd>. Nhấn <kbd>Tab</kbd> lần nữa, hoặc <kbd>←</kbd> và <kbd>→</kbd>, để tới app bạn muốn.</li>
<li>Thả <kbd>⌘</kbd>. App đó lên phía trước.</li>
</ol>
<p>Đổi ý thì nhấn <kbd>Esc</kbd> hoặc phím Dấu chấm trước khi thả tay.</p>
<div class="ptip"><p><b>Mẹo:</b> nhấn nhanh <kbd>⌘</kbd> <kbd>Tab</kbd> một lần là về app bạn vừa dùng trước đó. Nhấn lần nữa để quay lại. Đây là cách nhanh nhất để qua lại giữa hai app.</p></div>

<h2 id="cung-app">Chuyển cửa sổ trong cùng một app</h2>
<p>Hợp với bạn khi mở hai cửa sổ trình duyệt hoặc hai tài liệu trong một app. Command-Tab chỉ chuyển app, nên không giúp được ở đây.</p>
<ol>
<li>Bấm vào một cửa sổ bất kỳ của app đó.</li>
<li>Nhấn <kbd>⌘</kbd> <kbd>`</kbd> (phím Dấu huyền). Mỗi lần nhấn đưa cửa sổ kế tiếp của app lên phía trước.</li>
</ol>

<h2 id="mission">Xem mọi cửa sổ trong Mission Control</h2>
<p>Hợp với bạn khi không nhớ cửa sổ đó nằm trong app nào.</p>
<ol>
<li>Nhấn phím <b>Mission Control</b>, hoặc <kbd>⌃</kbd> <kbd>↑</kbd>. Trên trackpad, vuốt lên bằng ba hoặc bốn ngón, tuỳ cài đặt Trackpad của máy.</li>
<li>Mọi cửa sổ đang mở trên màn hình nền được bày ra trên một lớp. App toàn màn hình và các màn hình nền khác hiện thành hình nhỏ ở thanh Spaces phía trên.</li>
<li>Bấm vào cửa sổ bạn cần.</li>
</ol>
<h3>Chỉ cửa sổ của một app</h3>
<p>Nhấn <kbd>⌃</kbd> <kbd>↓</kbd> để hiện tất cả cửa sổ đang mở của app phía trước.</p>

<h2 id="man-hinh-nen">Hiện màn hình nền</h2>
<p>Hợp với bạn khi cần một file ngoài màn hình nền mà cửa sổ nào cũng che.</p>
<ul>
<li><b>Bàn phím:</b> nhấn <kbd>⌘</kbd> cùng phím Mission Control, <kbd>Fn</kbd> <kbd>H</kbd>, hoặc <kbd>Fn</kbd> <kbd>F11</kbd>. Các cửa sổ dạt sang bên.</li>
<li><b>Trackpad:</b> dang ngón cái và ba ngón tay ra.</li>
<li><b>Bấm vào hình nền:</b> trong <b>Cài đặt hệ thống → Màn hình nền &amp; Dock</b>, đặt <b>Hiển thị Màn hình nền</b> thành <b>Luôn bật khi bấm vào hình nền</b>. Lựa chọn còn lại, <b>Chỉ trong Quản lý màn hình khi bấm</b>, chỉ chạy khi đang bật Quản lý màn hình.</li>
</ul>

<h2 id="goc-nong">Cài góc nóng</h2>
<p>Góc nóng chạy một tác vụ khi bạn đưa con trỏ vào một góc màn hình. Hợp với bạn nếu quen dùng chuột hơn bàn phím.</p>
<ol>
<li>Mở <b>Cài đặt hệ thống</b>, bấm <b>Màn hình nền &amp; Dock</b> ở thanh bên. Có thể bạn phải cuộn xuống.</li>
<li>Bấm <b>Góc nóng</b>.</li>
<li>Với từng góc muốn dùng, bấm menu bật lên và chọn một tác vụ, ví dụ <b>Trung tâm thông báo</b>, <b>Ứng dụng</b> hoặc <b>Màn hình khóa</b>.</li>
<li>Bấm <b>Xong</b>.</li>
</ol>
<h3>Tránh lỡ tay chạm góc</h3>
<p>Giữ <kbd>⌘</kbd>, <kbd>⇧</kbd>, <kbd>⌥</kbd> hoặc <kbd>⌃</kbd> khi chọn tác vụ. Góc đó chỉ chạy khi bạn giữ phím ấy.</p>

<h2 id="an">Ẩn hoặc thu nhỏ cửa sổ vướng</h2>
<ul>
<li><kbd>⌘</kbd> <kbd>H</kbd> ẩn các cửa sổ của app phía trước.</li>
<li><kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>H</kbd> giữ app phía trước, ẩn mọi app khác.</li>
<li><kbd>⌘</kbd> <kbd>M</kbd> thu nhỏ cửa sổ phía trước vào Dock. <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>M</kbd> thu nhỏ mọi cửa sổ của app đó.</li>
</ul>

<h2 id="mintangle">Đặt hai cửa sổ cạnh nhau bằng Mintangle</h2>
<p>Cả ngày chuyển qua lại giữa đúng hai cửa sổ? Đặt chúng cạnh nhau là xong. Mintangle, công cụ xếp cửa sổ trong Tidymint, đưa cửa sổ phía trước vào nửa màn hình bằng một phím.</p>
<ol>
<li>Trong Tidymint, chọn <b>CÔNG CỤ › Mintangle</b> ở thanh bên, bấm <b>Bật và cấp quyền</b>. macOS nhắc bạn bật Tidymint trong <b>Quyền riêng tư &amp; Bảo mật › Trợ năng</b>.</li>
<li>Bấm vào cửa sổ thứ nhất, nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>←</kbd>. Cửa sổ chiếm nửa trái.</li>
<li>Bấm vào cửa sổ thứ hai, nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>→</kbd>. Cửa sổ chiếm nửa phải.</li>
</ol>
<figure class="fig-app fig-vid wide"><video src="../../videos/mintangle/split-halves.mp4" autoplay loop muted playsinline preload="metadata" width="1280" height="720" aria-label="Hai cửa sổ đặt cạnh nhau bằng Control-Option và phím mũi tên"></video><figcaption>Hai cửa sổ đặt cạnh nhau bằng Control-Option và phím mũi tên.</figcaption></figure>
<p>Cả hai cửa sổ cùng hiện, nên không còn gì phải chuyển. Từ macOS 15, bạn cũng có thể nhấn <kbd>Fn</kbd> <kbd>⌃</kbd> cùng phím mũi tên cho nửa màn hình; Mintangle có thêm phím cho bốn góc. Đủ bảng phím: <a href="{HOME}mintangle-xep-cua-so-mac/">cách chia đôi màn hình MacBook</a>. Từng phím trong clip ngắn: <a href="{HOME}meo-mintangle/">Mẹo dùng Mintangle</a>.</p>
''',
  faq=[("Làm sao chuyển giữa các cửa sổ của cùng một app trên Mac?",
        "Nhấn Command-Dấu huyền (phím `). Mỗi lần nhấn đưa cửa sổ kế tiếp của app phía trước lên. Muốn thấy mọi cửa sổ của app đó cùng lúc, nhấn Control-Mũi tên xuống."),
       ("Phím tắt hiện màn hình nền trên Mac là gì?",
        "Nhấn Command cùng phím Mission Control, Fn-H hoặc Fn-F11. Trên trackpad, dang ngón cái và ba ngón tay ra. Bạn cũng có thể bấm vào hình nền để hiện màn hình nền, cài trong Màn hình nền & Dock."),
       ("Bật góc nóng trên Mac ở đâu?",
        "Mở Cài đặt hệ thống, bấm Màn hình nền & Dock, rồi bấm Góc nóng. Chọn tác vụ cho từng góc trong menu bật lên, bấm Xong. Giữ một phím như Command khi chọn để tránh lỡ tay chạm góc."),
       ("Vì sao Command-Tab không hiện đủ cửa sổ?",
        "Command-Tab chuyển giữa các app, không phải giữa các cửa sổ. Muốn qua cửa sổ khác của cùng app, nhấn Command-Dấu huyền. Muốn thấy mọi cửa sổ cùng lúc, mở Mission Control bằng Control-Mũi tên lên.")],
  sources=[("Apple: Phím tắt trên máy Mac", "https://support.apple.com/vi-vn/102650"),
           ("Apple: Làm việc với cửa sổ ứng dụng trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp2469/mac"),
           ("Apple: Xem các cửa sổ và không gian đang mở trong Mission Control trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mh35798/mac"),
           ("Apple: Sử dụng góc nóng trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp3000/mac"),
           ("Apple: Thay đổi cài đặt Màn hình nền & Dock trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp1119/mac"),
           ("Apple: Biểu tượng & phím tắt ghép cửa sổ trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl9674d0b0/mac")],
  related=[],
  more=[("Cách chia đôi màn hình MacBook: hai cửa sổ cạnh nhau", "{HOME}mintangle-xep-cua-so-mac/", "Nửa màn hình và góc bằng một phím, hoặc kéo vào mép."),
        ("Cách mở toàn màn hình trên Mac", "{HOME}toan-man-hinh-mac/", "Vào, thoát toàn màn hình, và phóng to mà không cần toàn màn hình."),
        ("Cách đổi cửa sổ sang màn hình khác trên Mac", "{HOME}doi-cua-so-sang-man-hinh-khac-mac/", "Đưa cửa sổ sang màn hình thứ hai."),
        ("Mẹo dùng Mintangle", "{HOME}meo-mintangle/", "Từng phím tắt Mintangle trong một clip ngắn.")],
  alt="switch-between-windows-mac"),

# 38. full-screen-mac (EN)
dict(
  lang="en", slug="full-screen-mac", topic="start", date="2026-12-18", read="5 min read", layout="A",
  title="Full Screen Shortcut on Mac: Enter, Exit (2026) | Tidymint",
  desc="The full screen shortcut on Mac is Control-Command-F. Enter and exit full screen, show the menu bar, or fill the screen and keep the Dock in view.",
  crumb="Full screen",
  h1="How to Go Full Screen on Mac",
  dek="Enter and exit full screen with one shortcut or the green button, bring back the menu bar while you're there, and make a window fill the screen without going full screen.",
  side="Maximize a window and keep your Dock. One key to put it back.",
  tldr="",
  toc=[("enter", "Enter full screen"),
       ("menu", "Show the menu bar in full screen"),
       ("exit", "Exit full screen"),
       ("fill", "Fill the screen without full screen"),
       ("mintangle", "Maximize and restore with Mintangle"),
       ("faq", "FAQ")],
  howto=("Go full screen on Mac",
         ["Click the window you want to make full screen.",
          "Press Control-Command-F, or click the green button in the top-left corner of the window.",
          "Move the pointer to the top of the screen to show the menu bar.",
          "Press Control-Command-F again to exit full screen."]),
  body='''
<p>You want a video or a document to take up the whole screen. Or a window went full screen by accident, the menu bar vanished, and you're not sure how to get out.</p>
<p class="answer"><b>The short answer:</b> press <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> to enter full screen, and the same keys to leave, in apps that support it. Or click the green button in the top-left corner of the window. To make a window bigger but keep the menu bar and Dock, use Fill: <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>What you get</th><th>Keys</th></tr>
<tr><td>Full screen</td><td>The app takes the whole screen, menu bar and Dock hidden</td><td><kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> or the green button</td></tr>
<tr><td>Fill</td><td>The window fills the desktop, menu bar and Dock stay</td><td><kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd></td></tr>
<tr><td>Double-click the title bar</td><td>Fill, Zoom or Minimize, as you set it</td><td>Desktop &amp; Dock settings</td></tr>
<tr><td>Maximize in Mintangle</td><td>The window fills the screen, menu bar and Dock stay; one key puts it back</td><td><kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Return</kbd></td></tr></table></div>

<h2 id="enter">Enter full screen</h2>
<p>Good for you when you want one app and nothing else: a video, a slide deck, a long read.</p>
<ol>
<li>Click the window you want to make full screen.</li>
<li>Press <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd>. It works in apps that support full screen.</li>
<li>Or click the green button in the top-left corner of the window. You can also hold the pointer over it and choose <b>Full Screen → Entire Screen</b>.</li>
</ol>
<p>The app takes the whole screen, and the menu bar and Dock hide. In Mission Control, a full-screen app shows as its own thumbnail in the Spaces bar.</p>

<h2 id="menu">Show the menu bar in full screen</h2>
<p>Move the pointer to the top of the screen and the menu bar slides in. Move it away and the menu bar hides again. The Dock works the same way at its edge of the screen.</p>
<p>Want the menu bar to stay put? Open <b>System Settings → Menu Bar</b> and set <b>Automatically hide and show the menu bar</b> to <b>Never</b>.</p>

<h2 id="exit">Exit full screen</h2>
<ol>
<li>Press <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> again.</li>
<li>Or move the pointer to the top of the screen, hold it over the green button, and choose <b>Exit Full Screen</b>.</li>
</ol>
<p>The app leaves full screen and shows the menu bar and Dock again.</p>

<h2 id="fill">Fill the screen without full screen</h2>
<p>Good for you when you want a big window but still need the menu bar, the Dock and your other windows a click away.</p>
<ol>
<li>Click the window.</li>
<li>Press <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd>, or hold the pointer over the green button and choose <b>Fill</b>.</li>
</ol>
<p>The window expands to fill the desktop, and the menu bar and Dock stay in view. To go back to the earlier size, hold <kbd>⌥</kbd> and click the green button again.</p>
<h3>Double-click the title bar</h3>
<p>In <b>System Settings → Desktop &amp; Dock</b>, choose what <b>Window title bar double-click action</b> does: <b>Fill</b>, <b>Zoom</b>, <b>Minimize</b> or <b>No Action</b>.</p>
<div class="ptip"><p><b>Pro tip:</b> <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> only works in apps that support full screen. If nothing happens, try Fill with <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd> instead.</p></div>

<h2 id="mintangle">Maximize and restore with Mintangle</h2>
<p>Full screen and maximize are not the same thing. Apple puts it simply: a maximized window still shows the menu bar and the Dock, while full screen hides both. Mintangle, the window tool in Tidymint, maximizes the front window with one key and puts it back with another. Handy if you already use Mintangle for halves and corners.</p>
<ol>
<li>In Tidymint, choose <b>TOOLS › Mintangle</b> in the sidebar and click <b>Turn on and grant permission</b>, then switch Tidymint on in <b>Privacy &amp; Security › Accessibility</b>.</li>
<li>Click the window and press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Return</kbd>. It grows to the size of the screen, leaving room for the menu bar and Dock.</li>
<li>Press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Delete</kbd> to bring back the size it had before.</li>
</ol>
<figure class="fig-app fig-vid wide"><video src="../videos/mintangle/maximize-restore.mp4" autoplay loop muted playsinline preload="metadata" width="1280" height="720" aria-label="Maximize a window with Control-Option-Return, then restore it with Control-Option-Delete"></video><figcaption>Maximize a window with Control-Option-Return, then restore it with Control-Option-Delete.</figcaption></figure>
<p>The window stays on your desktop next to your other windows. Restore brings back the size a window had before Mintangle moved it. More keys: <a href="{HOME}mintangle-window-tiling-mac/">how to split screen on Mac</a> and <a href="{HOME}mintangle-tips/">Mintangle tips</a>.</p>
''',
  faq=[("What is the full screen shortcut on Mac?",
        "Press Control-Command-F. It enters full screen in apps that support it, and the same keys exit. You can also click the green button in the top-left corner of the window."),
       ("How do I exit full screen on Mac?",
        "Press Control-Command-F again. Or move the pointer to the top of the screen, hold it over the green button, and choose Exit Full Screen. The menu bar and Dock show again."),
       ("What's the difference between full screen and maximize on Mac?",
        "Full screen hides the menu bar and the Dock, and the app shows as its own thumbnail in the Spaces bar of Mission Control. A maximized window, such as with Fill, keeps the menu bar and the Dock in view."),
       ("Why can't I see the menu bar in full screen?",
        "In full screen the menu bar hides until you move the pointer to the top of the screen. To keep it showing, set Automatically hide and show the menu bar to Never in Menu Bar settings.")],
  sources=[("Apple: Use apps in full screen on Mac", "https://support.apple.com/guide/mac-help/mchl9c21d2be/mac"),
           ("Apple: Mac keyboard shortcuts", "https://support.apple.com/102650"),
           ("Apple: Mac window tiling icons & keyboard shortcuts", "https://support.apple.com/guide/mac-help/mchl9674d0b0/mac"),
           ("Apple: Change Desktop & Dock settings on Mac", "https://support.apple.com/guide/mac-help/mchlp1119/mac"),
           ("Apple: Work with app windows on Mac", "https://support.apple.com/guide/mac-help/mchlp2469/mac"),
           ("Apple: Change Menu Bar settings on Mac", "https://support.apple.com/guide/mac-help/mchlad96d366/mac")],
  related=[],
  more=[("How to Switch Between Windows on Mac", "{HOME}switch-between-windows-mac/", "Command-Tab, Mission Control, show desktop, hot corners."),
        ("How to Split Screen on Mac: Two Windows Side by Side", "{HOME}mintangle-window-tiling-mac/", "Halves and corners with one key, or drag to an edge."),
        ("How to Move a Window to Another Monitor on Mac", "{HOME}move-window-to-another-monitor-mac/", "Send a window to your second display."),
        ("Mintangle tips", "{HOME}mintangle-tips/", "Every Mintangle shortcut in a short clip.")],
  alt="toan-man-hinh-mac"),

# 38. toan-man-hinh-mac (VI)
dict(
  lang="vi", slug="toan-man-hinh-mac", topic="start", date="2026-12-18", read="5 phút đọc", layout="A",
  title="Phím tắt toàn màn hình Mac: vào và thoát (2026) | Tidymint",
  desc="Phím tắt toàn màn hình trên Mac là Control-Command-F. Cách vào, thoát toàn màn hình, hiện lại thanh menu, và phóng to cửa sổ mà vẫn giữ Dock.",
  crumb="Toàn màn hình",
  h1="Cách mở toàn màn hình trên Mac",
  dek="Vào và thoát toàn màn hình bằng một phím tắt hoặc nút màu lục, hiện lại menu bar khi đang toàn màn hình, và phóng to cửa sổ mà không cần toàn màn hình.",
  side="Phóng to cửa sổ mà vẫn thấy Dock. Một phím để trả về cỡ cũ.",
  tldr="",
  toc=[("vao", "Vào toàn màn hình"),
       ("menu", "Hiện menu bar khi toàn màn hình"),
       ("thoat", "Thoát toàn màn hình"),
       ("lap-day", "Lấp đầy màn hình, không cần toàn màn hình"),
       ("mintangle", "Phóng to và trả về bằng Mintangle"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Mở toàn màn hình trên Mac",
         ["Bấm vào cửa sổ muốn mở toàn màn hình.",
          "Nhấn Control-Command-F, hoặc bấm nút màu lục ở góc trên bên trái cửa sổ.",
          "Đưa con trỏ lên mép trên màn hình để hiện menu bar.",
          "Nhấn Control-Command-F lần nữa để thoát toàn màn hình."]),
  body='''
<p>Bạn muốn video hay tài liệu chiếm trọn màn hình. Hoặc một cửa sổ lỡ vào toàn màn hình, menu bar (thanh menu) biến mất, và bạn chưa biết thoát ra sao.</p>
<p class="answer"><b>Trả lời ngắn:</b> nhấn <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> để vào toàn màn hình, nhấn lại để thoát, với app có hỗ trợ. Hoặc bấm nút màu lục ở góc trên bên trái cửa sổ. Muốn cửa sổ to ra mà vẫn giữ menu bar và Dock, dùng Lấp đầy: <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd>.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Kết quả</th><th>Phím</th></tr>
<tr><td>Toàn màn hình</td><td>App chiếm trọn màn hình, menu bar và Dock ẩn</td><td><kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> hoặc nút màu lục</td></tr>
<tr><td>Lấp đầy</td><td>Cửa sổ đầy màn hình nền, menu bar và Dock vẫn hiện</td><td><kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd></td></tr>
<tr><td>Bấm hai lần thanh tiêu đề</td><td>Lấp đầy, Thu phóng hoặc Thu nhỏ, tuỳ bạn cài</td><td>Cài đặt Màn hình nền &amp; Dock</td></tr>
<tr><td>Phóng to hết bằng Mintangle</td><td>Cửa sổ đầy màn hình, menu bar và Dock vẫn hiện; một phím trả về cỡ cũ</td><td><kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Return</kbd></td></tr></table></div>

<h2 id="vao">Vào toàn màn hình</h2>
<p>Hợp với bạn khi chỉ muốn nhìn một app: xem video, trình chiếu, đọc tài liệu dài.</p>
<ol>
<li>Bấm vào cửa sổ muốn mở toàn màn hình.</li>
<li>Nhấn <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd>. Phím này chạy với app có hỗ trợ toàn màn hình.</li>
<li>Hoặc bấm nút màu lục ở góc trên bên trái cửa sổ. Bạn cũng có thể giữ con trỏ trên nút đó rồi chọn <b>Toàn màn hình → Toàn bộ màn hình</b>.</li>
</ol>
<p>App chiếm trọn màn hình, menu bar và Dock ẩn đi. Trong Mission Control, app toàn màn hình hiện thành một hình nhỏ riêng ở thanh Spaces.</p>

<h2 id="menu">Hiện menu bar khi toàn màn hình</h2>
<p>Đưa con trỏ lên mép trên màn hình, menu bar hiện ra. Đưa con trỏ đi chỗ khác, menu bar lại ẩn. Dock cũng vậy ở mép màn hình của nó.</p>
<p>Muốn menu bar luôn hiện? Mở <b>Cài đặt hệ thống → Thanh menu</b>, đặt <b>Tự động ẩn và hiển thị thanh menu</b> thành <b>Không</b>.</p>

<h2 id="thoat">Thoát toàn màn hình</h2>
<ol>
<li>Nhấn <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> lần nữa.</li>
<li>Hoặc đưa con trỏ lên mép trên màn hình, giữ con trỏ trên nút màu lục, chọn <b>Thoát toàn màn hình</b>.</li>
</ol>
<p>App ra khỏi toàn màn hình, menu bar và Dock hiện lại.</p>

<h2 id="lap-day">Lấp đầy màn hình, không cần toàn màn hình</h2>
<p>Hợp với bạn khi cần cửa sổ thật to mà vẫn muốn menu bar, Dock và các cửa sổ khác ngay trong tầm tay.</p>
<ol>
<li>Bấm vào cửa sổ.</li>
<li>Nhấn <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd>, hoặc giữ con trỏ trên nút màu lục rồi chọn <b>Lấp đầy</b>.</li>
</ol>
<p>Cửa sổ mở rộng đầy màn hình nền, menu bar và Dock vẫn hiện. Muốn về cỡ cũ, giữ <kbd>⌥</kbd> và bấm nút màu lục lần nữa.</p>
<h3>Bấm hai lần vào thanh tiêu đề</h3>
<p>Trong <b>Cài đặt hệ thống → Màn hình nền &amp; Dock</b>, chọn việc cho <b>Tác vụ bấm hai lần vào thanh tiêu đề cửa sổ</b>: <b>Lấp đầy</b>, <b>Thu phóng</b>, <b>Thu nhỏ</b> hoặc <b>Không có tác vụ</b>.</p>
<div class="ptip"><p><b>Mẹo:</b> <kbd>⌃</kbd> <kbd>⌘</kbd> <kbd>F</kbd> chỉ chạy với app có hỗ trợ toàn màn hình. Nhấn mà không thấy gì, thử Lấp đầy bằng <kbd>Fn</kbd> <kbd>⌃</kbd> <kbd>F</kbd>.</p></div>

<h2 id="mintangle">Phóng to và trả về bằng Mintangle</h2>
<p>Toàn màn hình và phóng to là hai việc khác nhau. Apple nói gọn: cửa sổ phóng to vẫn hiện menu bar và Dock, còn toàn màn hình ẩn cả hai. Mintangle, công cụ xếp cửa sổ trong Tidymint, phóng to cửa sổ phía trước bằng một phím và trả về bằng một phím khác. Tiện nếu bạn đã dùng Mintangle cho nửa màn hình và góc.</p>
<ol>
<li>Trong Tidymint, chọn <b>CÔNG CỤ › Mintangle</b> ở thanh bên, bấm <b>Bật và cấp quyền</b>, rồi bật Tidymint trong <b>Quyền riêng tư &amp; Bảo mật › Trợ năng</b>.</li>
<li>Bấm vào cửa sổ, nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Return</kbd>. Cửa sổ to bằng màn hình, chừa chỗ cho menu bar và Dock.</li>
<li>Nhấn <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>Delete</kbd> để trả cửa sổ về cỡ cũ.</li>
</ol>
<figure class="fig-app fig-vid wide"><video src="../../videos/mintangle/maximize-restore.mp4" autoplay loop muted playsinline preload="metadata" width="1280" height="720" aria-label="Phóng to cửa sổ bằng Control-Option-Return, rồi trả về bằng Control-Option-Delete"></video><figcaption>Phóng to cửa sổ bằng Control-Option-Return, rồi trả về bằng Control-Option-Delete.</figcaption></figure>
<p>Cửa sổ vẫn nằm trên màn hình nền, cạnh các cửa sổ khác. Trả về cỡ cũ đưa cửa sổ về đúng cỡ trước khi Mintangle di chuyển nó. Thêm phím: <a href="{HOME}mintangle-xep-cua-so-mac/">cách chia đôi màn hình MacBook</a> và <a href="{HOME}meo-mintangle/">Mẹo dùng Mintangle</a>.</p>
''',
  faq=[("Phím tắt toàn màn hình trên Mac là gì?",
        "Nhấn Control-Command-F. Phím này vào toàn màn hình với app có hỗ trợ, nhấn lại để thoát. Bạn cũng có thể bấm nút màu lục ở góc trên bên trái cửa sổ."),
       ("Làm sao thoát toàn màn hình trên Mac?",
        "Nhấn Control-Command-F lần nữa. Hoặc đưa con trỏ lên mép trên màn hình, giữ con trỏ trên nút màu lục, chọn Thoát toàn màn hình. Menu bar và Dock hiện lại."),
       ("Toàn màn hình và phóng to trên Mac khác nhau thế nào?",
        "Toàn màn hình ẩn menu bar và Dock, app hiện thành một hình nhỏ riêng ở thanh Spaces của Mission Control. Cửa sổ phóng to, như khi dùng Lấp đầy, vẫn giữ menu bar và Dock trong tầm nhìn."),
       ("Vì sao không thấy menu bar khi toàn màn hình?",
        "Khi toàn màn hình, menu bar ẩn cho tới khi bạn đưa con trỏ lên mép trên. Muốn luôn hiện, vào cài đặt Thanh menu, đặt Tự động ẩn và hiển thị thanh menu thành Không.")],
  sources=[("Apple: Sử dụng ứng dụng ở toàn màn hình trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl9c21d2be/mac"),
           ("Apple: Phím tắt trên máy Mac", "https://support.apple.com/vi-vn/102650"),
           ("Apple: Biểu tượng & phím tắt ghép cửa sổ trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchl9674d0b0/mac"),
           ("Apple: Thay đổi cài đặt Màn hình nền & Dock trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp1119/mac"),
           ("Apple: Làm việc với cửa sổ ứng dụng trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlp2469/mac"),
           ("Apple: Thay đổi cài đặt Thanh menu trên máy Mac", "https://support.apple.com/vi-vn/guide/mac-help/mchlad96d366/mac")],
  related=[],
  more=[("Cách chuyển qua lại giữa các cửa sổ trên Mac", "{HOME}chuyen-cua-so-mac/", "Command-Tab, Mission Control, hiện màn hình nền, góc nóng."),
        ("Cách chia đôi màn hình MacBook: hai cửa sổ cạnh nhau", "{HOME}mintangle-xep-cua-so-mac/", "Nửa màn hình và góc bằng một phím, hoặc kéo vào mép."),
        ("Cách đổi cửa sổ sang màn hình khác trên Mac", "{HOME}doi-cua-so-sang-man-hinh-khac-mac/", "Đưa cửa sổ sang màn hình thứ hai."),
        ("Mẹo dùng Mintangle", "{HOME}meo-mintangle/", "Từng phím tắt Mintangle trong một clip ngắn.")],
  alt="full-screen-mac"),

]


# --- Wave 5, part D, clean by app (items 39 to 41), 18/12/2026, layout A.
GUIDES += [

# 39. clear-outlook-cache-mac (EN)
dict(
  lang="en", slug="clear-outlook-cache-mac", topic="apps", date="2026-12-18", read="6 min read", layout="A",
  title="How to Clear Outlook Cache on Mac (2026) | Tidymint",
  desc="Clear Outlook cache on Mac: empty a folder's cache in Outlook, clear the add-in cache, and see which folders are safe to clear and which hold your mail.",
  crumb="Clear Outlook cache",
  h1="How to Clear Outlook Cache on Mac",
  dek="Outlook keeps a copy of your mail on your Mac, along with caches, logs and add-in files. Here are three ways to clear the cache, and the one folder to leave alone.",
  side="Clear Outlook's cache and logs. Your mailbox stays locked.",
  tldr="",
  toc=[("where", "Where Outlook keeps its data"),
       ("empty", "Empty a folder's cache in Outlook"),
       ("tidymint", "Clear Outlook cache with Tidymint"),
       ("addins", "Clear the add-in cache"),
       ("faq", "FAQ")],
  howto=("Clear Outlook cache on Mac",
         ["Make sure Outlook is connected to your Exchange server.",
          "Control-click the Exchange folder in the navigation pane and choose Properties.",
          "On the General tab, click Empty Cache.",
          "Wait while Outlook downloads the folder's items again from the server."]),
  body='''
<p>Outlook shows old messages in a folder, or a folder won't sync, and you've read that clearing the cache helps. Or Outlook simply takes more space on your Mac than you expected.</p>
<p class="answer"><b>The short answer:</b> in Outlook, Control-click an Exchange folder, choose <b>Properties</b>, then click <b>Empty Cache</b> on the <b>General</b> tab. Outlook downloads the folder again from the server. Anything not yet synced is lost, so back up first. To clear Outlook's caches and logs without touching mail, quit Outlook with <kbd>⌘</kbd><kbd>Q</kbd> and use Tidymint.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>Works in</th><th>Note</th></tr>
<tr><td>Empty Cache in Outlook</td><td>One Exchange folder, legacy Outlook</td><td>Unsynced items are lost</td></tr>
<tr><td>Tidymint Clean by App</td><td>Outlook's caches, logs and add-in packages</td><td>Mail and accounts stay locked</td></tr>
<tr><td>Clear the add-in cache</td><td>Office add-ins in Outlook</td><td>Removes add-ins you sideloaded</td></tr></table></div>

<h2 id="where">Where Outlook keeps its data</h2>
<p>Microsoft describes Outlook for Mac as a locally cached mail client: it keeps a copy of your mail in a profile in your home folder. That profile lives here:</p>
<p><code>~/Library/Group Containers/UBF8T346G9.Office/Outlook/Outlook 15 Profiles</code></p>
<p>This is your mailbox on this Mac, not a cache. Don't delete it, and don't move it: Microsoft doesn't recommend putting the profile on an external disk or a network drive. Outlook's own caches and logs sit apart, inside <code>~/Library/Containers/com.microsoft.Outlook</code>.</p>
<p>Caches on a Mac hold data an app can create again. Apple's developer guide even lets macOS delete Caches folders when it needs space, so apps must be ready to rebuild them. Your mail gets no such treatment: it lives only in the profile, and on the server for Exchange and Microsoft 365 accounts.</p>

<h2 id="empty">Empty a folder's cache in Outlook</h2>
<p>Good for you if one Exchange folder shows the wrong items or stops syncing. Microsoft's steps are written for legacy Outlook with an Exchange account. It works on one folder at a time, so the rest of your mailbox stays as it is.</p>
<ol>
<li>Make sure your Mac is online and Outlook is connected to the Exchange server.</li>
<li>In the navigation pane, Control-click or right-click the folder, then choose <b>Properties</b>.</li>
<li>On the <b>General</b> tab, click <b>Empty Cache</b>.</li>
</ol>
<p>Once the folder is empty, Outlook downloads its items again from the Exchange server.</p>
<div class="ptip"><p><b>Pro tip:</b> Microsoft warns that Empty Cache deletes anything not synced with the server, including your contacts' mail certificates. Back up your Outlook data first, and empty one folder at a time.</p></div>

<h2 id="tidymint">Clear Outlook cache with Tidymint</h2>
<p>Good for you if you want the caches and logs gone without going near your mail. Tidymint knows which Outlook folders are which and labels each group.</p>
<ol>
<li>Quit Outlook. In Tidymint, click <b>Clean by App</b>, then <b>Microsoft Outlook</b>.</li>
<li>Check the groups. <b>Cache and logs</b> is marked <b>Safe</b> and ticked. <b>Add-in packages</b> waits for you to choose. <b>Mail, attachments and accounts</b> is <b>Locked</b>.</li>
<li>Click <b>Move to Trash</b>, then confirm.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Clean by App in Tidymint: each app shows what can be cleaned and what stays locked" width="1600" height="1079" loading="lazy"><figcaption>Clean by App in Tidymint: each app shows what can be cleaned and what stays locked.</figcaption></figure>
<p>Add-in packages are Office add-ins Outlook downloaded; they download again the next time you use an add-in. If Outlook is still open, Tidymint asks you to quit it first, since it may be writing to these files. Folders with a database inside are always left out. Everything goes to the Trash, and Undo puts it back while it's still there.</p>

<h2 id="addins">Clear the add-in cache</h2>
<p>Good for you if an Office add-in in Outlook loads an old version or won't load. Office keeps this cache so add-ins don't download their files every time. Microsoft's add-in guide says Outlook on Mac has no button to clear it, so you clear two folders by hand.</p>
<ol>
<li>Quit Outlook.</li>
<li>In Finder, choose <b>Go → Go to Folder</b>, or press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>.</li>
<li>Open <code>~/Library/Containers/com.Microsoft.OsfWebHost/Data/</code> and move everything inside to the Trash.</li>
<li>Do the same inside <code>~/Library/Containers/com.microsoft.Outlook/Data/Documents/wef</code>.</li>
</ol>
<p>Clear each folder completely: Microsoft warns that deleting single manifest files can stop all add-ins from loading. Emptying <code>wef</code> also removes any add-in you sideloaded, so note those first. For other caches across your Mac, see <a href="{HOME}clear-cache-mac/">how to clear cache on Mac</a>.</p>
''',
  faq=[("Is it safe to clear Outlook cache on Mac?",
        "Caches and logs, yes: they sit apart from your mail, and Tidymint marks them Safe. Empty Cache on a folder is different. Microsoft says it deletes anything not synced with the Exchange server, so back up first."),
       ("Will clearing Outlook cache delete my emails?",
        "Not from the server. Empty Cache removes a folder's local copy, then Outlook downloads the items again from Exchange. Items not yet synced are lost. Tidymint never touches your mailbox: the Outlook 15 Profiles folder is locked."),
       ("Where is the Outlook cache on Mac?",
        "Outlook's caches and logs are in the Caches and Logs folders of ~/Library/Containers/com.microsoft.Outlook/Data/Library. Your mail is somewhere else: the Outlook 15 Profiles folder inside ~/Library/Group Containers/UBF8T346G9.Office/Outlook. Leave that folder where it is, and don't delete it."),
       ("Why does Outlook take up so much space on my Mac?",
        "Outlook for Mac keeps a local copy of your mail in its profile folder, so a large mailbox means a large folder. Clearing caches won't shrink it. Clean by App in Tidymint shows the mailbox size but keeps it locked.")],
  sources=[("Microsoft Learn: Outlook for Mac is a locally cached email client", "https://learn.microsoft.com/en-us/troubleshoot/outlook/installation/outlook-for-mac-is-a-locally-cached-email-client"),
           ("Microsoft Support: Not receiving email in your Exchange account in Outlook for Mac (Empty Cache)", "https://support.microsoft.com/en-us/outlook/i-m-not-receiving-email-or-other-items-in-my-exchange-account-in-outlook-for-mac"),
           ("Microsoft Learn: Clear the Office cache (add-ins)", "https://learn.microsoft.com/en-us/office/dev/add-ins/testing/clear-cache"),
           ("Apple Developer: File System Basics (Caches)", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html")],
  related=[],
  more=[("How to clear cache on Mac", "{HOME}clear-cache-mac/", "What is safe to delete in your caches, and what to leave alone."),
        ("How to clear VS Code cache on Mac", "{HOME}clear-vscode-cache-mac/", "Clear caches and logs, keep your settings and extensions."),
        ("How to uninstall apps on Mac completely", "{HOME}uninstall-apps-mac/", "Delete an app and the settings and caches it leaves behind."),
        ("How to free up space on Mac: 10 safe ways", "{HOME}free-up-space-mac/", "Caches, downloads, large and duplicate files, old apps.")],
  alt="xoa-cache-outlook-mac"),

# 39. xoa-cache-outlook-mac (VI)
dict(
  lang="vi", slug="xoa-cache-outlook-mac", topic="apps", date="2026-12-18", read="6 phút đọc", layout="A",
  title="Cách xoá cache Outlook trên Mac, giữ thư (2026) | Tidymint",
  desc="Xoá cache Outlook trên Mac: làm trống bộ nhớ đệm một thư mục trong Outlook, dọn bộ nhớ đệm tiện ích, và biết thư mục nào dọn được, thư mục nào là hộp thư.",
  crumb="Xoá cache Outlook",
  h1="Cách xoá cache Outlook trên Mac",
  dek="Outlook giữ một bản thư trên Mac, cùng bộ nhớ đệm, nhật ký và file tiện ích bổ sung. Bài này chỉ ba cách xoá cache, và thư mục duy nhất không được đụng vào.",
  side="Dọn bộ nhớ đệm và nhật ký Outlook. Hộp thư luôn được khoá.",
  tldr="",
  toc=[("noi-luu", "Outlook lưu dữ liệu ở đâu"),
       ("lam-trong", "Làm trống bộ nhớ đệm một thư mục"),
       ("tidymint", "Xoá cache Outlook bằng Tidymint"),
       ("tien-ich", "Dọn bộ nhớ đệm tiện ích bổ sung"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Xoá cache Outlook trên Mac",
         ["Kiểm tra Outlook đang kết nối với máy chủ Exchange.",
          "Giữ Control và bấm thư mục Exchange ở ngăn điều hướng, chọn Properties.",
          "Ở thẻ General, bấm Empty Cache.",
          "Đợi Outlook tải lại các mục của thư mục từ máy chủ."]),
  body='''
<p>Một thư mục trong Outlook hiện thư cũ hoặc không đồng bộ, và bạn nghe nói xoá cache sẽ hết. Hoặc Outlook chiếm trên Mac nhiều chỗ hơn bạn nghĩ.</p>
<p class="answer"><b>Trả lời ngắn:</b> trong Outlook, giữ Control và bấm một thư mục Exchange, chọn <b>Properties</b>, rồi bấm <b>Empty Cache</b> ở thẻ <b>General</b>. Outlook sẽ tải lại thư mục đó từ máy chủ. Thứ gì chưa đồng bộ sẽ mất, nên sao lưu trước. Muốn dọn bộ nhớ đệm và nhật ký mà không đụng tới thư, thoát Outlook bằng <kbd>⌘</kbd><kbd>Q</kbd> rồi dùng Tidymint.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Dùng được ở</th><th>Ghi chú</th></tr>
<tr><td>Empty Cache trong Outlook</td><td>Một thư mục Exchange, Outlook bản cũ</td><td>Mục chưa đồng bộ sẽ mất</td></tr>
<tr><td>Dọn theo ứng dụng của Tidymint</td><td>Bộ nhớ đệm, nhật ký, gói tiện ích của Outlook</td><td>Thư và tài khoản luôn được khoá</td></tr>
<tr><td>Dọn bộ nhớ đệm tiện ích</td><td>Tiện ích bổ sung Office trong Outlook</td><td>Gỡ luôn tiện ích bạn tự nạp</td></tr></table></div>

<h2 id="noi-luu">Outlook lưu dữ liệu ở đâu</h2>
<p>Microsoft gọi Outlook cho Mac là app thư lưu trên máy: nó giữ một bản thư trong hồ sơ ở thư mục người dùng. Hồ sơ đó nằm ở đây:</p>
<p><code>~/Library/Group Containers/UBF8T346G9.Office/Outlook/Outlook 15 Profiles</code></p>
<p>Đây là hộp thư của bạn trên máy này, không phải cache. Đừng xoá, cũng đừng dời đi: Microsoft không khuyên đặt hồ sơ trên ổ ngoài hay ổ mạng. Bộ nhớ đệm và nhật ký của Outlook nằm riêng, trong <code>~/Library/Containers/com.microsoft.Outlook</code>.</p>
<p>Bộ nhớ đệm trên Mac là dữ liệu app tạo lại được. Hướng dẫn cho nhà phát triển của Apple còn cho phép macOS xoá thư mục Caches khi cần chỗ, nên app phải tự dựng lại được. Thư của bạn thì khác: nó chỉ nằm trong hồ sơ, và trên máy chủ nếu là tài khoản Exchange hay Microsoft 365.</p>

<h2 id="lam-trong">Làm trống bộ nhớ đệm một thư mục trong Outlook</h2>
<p>Hợp khi một thư mục Exchange hiện sai thư hoặc ngừng đồng bộ. Các bước dưới đây Microsoft viết cho Outlook bản cũ (legacy) với tài khoản Exchange. Mỗi lần chỉ làm một thư mục, phần còn lại của hộp thư giữ nguyên.</p>
<ol>
<li>Kiểm tra Mac đang có mạng và Outlook đang kết nối với máy chủ Exchange.</li>
<li>Ở ngăn điều hướng, giữ Control và bấm (hoặc bấm chuột phải) vào thư mục, chọn <b>Properties</b>.</li>
<li>Ở thẻ <b>General</b>, bấm <b>Empty Cache</b>.</li>
</ol>
<p>Khi thư mục đã trống, Outlook tự tải lại các mục từ máy chủ Exchange.</p>
<div class="ptip"><p><b>Mẹo:</b> Microsoft cảnh báo Empty Cache xoá mọi thứ chưa đồng bộ với máy chủ, kể cả chứng chỉ thư của danh bạ. Sao lưu dữ liệu Outlook trước, và làm trống từng thư mục một.</p></div>

<h2 id="tidymint">Xoá cache Outlook bằng Tidymint</h2>
<p>Hợp khi bạn muốn dọn bộ nhớ đệm và nhật ký mà không đụng tới thư. Tidymint biết thư mục nào của Outlook là gì và gắn nhãn cho từng nhóm.</p>
<ol>
<li>Thoát Outlook. Trong Tidymint, bấm <b>Dọn theo ứng dụng</b>, rồi <b>Microsoft Outlook</b>.</li>
<li>Xem các nhóm. <b>Bộ nhớ đệm và nhật ký</b> có nhãn <b>An toàn</b> và được chọn sẵn. <b>Gói tiện ích bổ sung</b> để bạn tự chọn. <b>Thư, tệp đính kèm, tài khoản</b> luôn <b>Khoá</b>.</li>
<li>Bấm <b>Chuyển vào Thùng rác</b>, rồi xác nhận.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Dọn theo ứng dụng trong Tidymint: mỗi app ghi rõ phần dọn được và phần luôn được khoá" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: mỗi app ghi rõ phần dọn được và phần luôn được khoá.</figcaption></figure>
<p>Gói tiện ích bổ sung là các tiện ích Office mà Outlook đã tải về; lần sau dùng tiện ích, chúng tải lại. Nếu Outlook còn mở, Tidymint nhắc bạn tắt trước, vì app có thể đang ghi vào các file này. Thư mục có database bên trong luôn được bỏ qua. Mọi thứ luôn vào Thùng rác trước, và Hoàn tác trả lại khi chúng còn trong Thùng rác.</p>

<h2 id="tien-ich">Dọn bộ nhớ đệm tiện ích bổ sung</h2>
<p>Hợp khi một tiện ích Office trong Outlook nạp bản cũ hoặc không nạp được. Office giữ bộ nhớ đệm này để tiện ích khỏi tải lại file mỗi lần dùng. Hướng dẫn tiện ích của Microsoft ghi Outlook trên Mac không có nút để dọn nó, nên bạn dọn tay hai thư mục.</p>
<ol>
<li>Thoát Outlook.</li>
<li>Trong Finder, chọn <b>Đi → Đi tới thư mục</b>, hoặc nhấn <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>.</li>
<li>Mở <code>~/Library/Containers/com.Microsoft.OsfWebHost/Data/</code> và chuyển mọi thứ bên trong vào Thùng rác.</li>
<li>Làm tương tự trong <code>~/Library/Containers/com.microsoft.Outlook/Data/Documents/wef</code>.</li>
</ol>
<p>Dọn trọn mỗi thư mục: Microsoft cảnh báo xoá lẻ từng file manifest có thể làm mọi tiện ích không nạp được nữa. Làm trống <code>wef</code> cũng gỡ các tiện ích bạn tự nạp, nên ghi lại chúng trước. Bộ nhớ đệm ở các chỗ khác trên Mac: xem <a href="{HOME}xoa-bo-nho-dem-macbook/">cách xoá bộ nhớ đệm trên MacBook</a>.</p>
''',
  faq=[("Xoá cache Outlook trên Mac có an toàn không?",
        "Bộ nhớ đệm và nhật ký thì có: chúng nằm riêng với thư, Tidymint gắn nhãn An toàn. Empty Cache trên một thư mục thì khác. Microsoft nói thao tác này xoá mọi thứ chưa đồng bộ với máy chủ Exchange, nên sao lưu trước."),
       ("Xoá cache Outlook có mất email không?",
        "Không mất trên máy chủ. Empty Cache xoá bản trên máy của một thư mục, rồi Outlook tải lại từ Exchange. Mục chưa đồng bộ thì mất. Tidymint không bao giờ đụng vào hộp thư: thư mục Outlook 15 Profiles luôn được khoá."),
       ("Cache Outlook trên Mac nằm ở đâu?",
        "Bộ nhớ đệm và nhật ký của Outlook ở ~/Library/Containers/com.microsoft.Outlook/Data/Library. Thư của bạn ở chỗ khác, trong thư mục Outlook 15 Profiles bên trong ~/Library/Group Containers/UBF8T346G9.Office/Outlook. Để nguyên thư mục đó."),
       ("Vì sao Outlook chiếm nhiều dung lượng trên Mac?",
        "Outlook cho Mac giữ một bản thư trên máy trong thư mục hồ sơ, nên hộp thư lớn thì thư mục cũng lớn. Xoá cache không làm nó nhỏ đi. Dọn theo ứng dụng của Tidymint cho thấy cỡ hộp thư nhưng luôn khoá.")],
  sources=[("Microsoft Learn: Outlook for Mac is a locally cached email client", "https://learn.microsoft.com/en-us/troubleshoot/outlook/installation/outlook-for-mac-is-a-locally-cached-email-client"),
           ("Microsoft Support: Không nhận được email trong tài khoản Exchange trên Outlook for Mac (Empty Cache)", "https://support.microsoft.com/en-us/outlook/i-m-not-receiving-email-or-other-items-in-my-exchange-account-in-outlook-for-mac"),
           ("Microsoft Learn: Clear the Office cache (tiện ích bổ sung)", "https://learn.microsoft.com/en-us/office/dev/add-ins/testing/clear-cache"),
           ("Apple Developer: File System Basics (thư mục Caches)", "https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html")],
  related=[],
  more=[("Cách xoá bộ nhớ đệm trên MacBook", "{HOME}xoa-bo-nho-dem-macbook/", "Phần nào xoá được, phần nào nên để yên."),
        ("Cách xoá cache VS Code trên Mac", "{HOME}xoa-cache-vscode-mac/", "Dọn bộ nhớ đệm, nhật ký, giữ cài đặt và tiện ích."),
        ("Cách gỡ app trên MacBook sạch sẽ", "{HOME}xoa-ung-dung-macbook/", "Xoá app cùng cài đặt và bộ nhớ đệm nó để lại."),
        ("10 cách giải phóng dung lượng MacBook", "{HOME}giai-phong-dung-luong-macbook/", "Bộ nhớ đệm, file tải về, file lớn, file trùng, app cũ.")],
  alt="clear-outlook-cache-mac"),

# 40. clear-vscode-cache-mac (EN)
dict(
  lang="en", slug="clear-vscode-cache-mac", topic="apps", date="2026-12-18", read="6 min read", layout="A",
  title="How to Clear VS Code Cache on Mac (2026) | Tidymint",
  desc="Clear VS Code cache on Mac: which folders in Application Support/Code are cache, how to remove unused extensions, and what to keep so settings stay intact.",
  crumb="Clear VS Code cache",
  h1="How to Clear VS Code Cache on Mac",
  dek="VS Code keeps caches, logs, per-project state and your extensions in two folders. Here is how to clear the cache, trim extensions, and keep your settings.",
  side="Clear VS Code's cache and logs. Settings and extensions stay locked.",
  tldr="",
  toc=[("where", "Where VS Code keeps its data"),
       ("finder", "Clear the cache folders in Finder"),
       ("tidymint", "Clear VS Code cache with Tidymint"),
       ("extensions", "Remove extensions you don't use"),
       ("reset", "Start fresh: the clean uninstall"),
       ("faq", "FAQ")],
  howto=("Clear VS Code cache on Mac",
         ["Quit VS Code with Command-Q.",
          "In Finder, press Shift-Command-G and go to ~/Library/Application Support/Code.",
          "Move the cache folders, such as Cache, CachedData and logs, to the Trash.",
          "Open VS Code again."]),
  body='''
<p>VS Code shows a blank window after an update, or its folder in your Library keeps growing. Clearing the cache is quick, as long as you know which folders hold your settings.</p>
<p class="answer"><b>The short answer:</b> quit VS Code with <kbd>⌘</kbd><kbd>Q</kbd>. In Finder, press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> and go to <code>~/Library/Application Support/Code</code>. Move cache folders such as <code>Cache</code>, <code>CachedData</code>, <code>CachedExtensionVSIXs</code> and <code>logs</code> to the Trash. Leave the <code>User</code> folder: your settings live there.</p>
<div class="tbl"><table class="ways"><tr><th>Way</th><th>What it clears</th><th>Note</th></tr>
<tr><td>Finder</td><td>Cache and log folders</td><td>Leave the User folder alone</td></tr>
<tr><td>Tidymint Clean by App</td><td>Cache and logs; you choose the rest</td><td>Settings and extensions stay locked</td></tr>
<tr><td>Extensions view</td><td>Extensions you no longer use</td><td>Often the largest folder</td></tr>
<tr><td>Clean uninstall</td><td>Everything, settings included</td><td>Back to before you installed VS Code</td></tr></table></div>

<h2 id="where">Where VS Code keeps its data</h2>
<p>VS Code uses two folders on a Mac. Your user data, settings included, lives in <code>~/Library/Application Support/Code</code>. Your settings file is <code>Code/User/settings.json</code>. Extensions live apart, in <code>~/.vscode/extensions</code>.</p>
<p>On our test Mac, the Code folder held 513 MB. The largest cache inside it, <code>CachedExtensionVSIXs</code>, took 361 MB. The extensions folder took 864 MB.</p>

<h2 id="finder">Clear the cache folders in Finder</h2>
<p>Good for you if VS Code misbehaves after an update, or you want the space back without any app. VS Code's FAQ suggests deleting <code>GPUCache</code> when the window turns blank after an update.</p>
<ol>
<li>Quit VS Code with <kbd>⌘</kbd><kbd>Q</kbd>.</li>
<li>In Finder, choose <b>Go → Go to Folder</b>, or press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>, and enter <code>~/Library/Application Support/Code</code>.</li>
<li>Select <code>Cache</code>, <code>CachedData</code>, <code>CachedExtensionVSIXs</code>, <code>CachedProfilesData</code>, <code>Code Cache</code>, <code>GPUCache</code> and <code>logs</code>, then drag them to the Trash.</li>
<li>Open VS Code again.</li>
</ol>
<p>Don't touch <code>User</code>: it holds your settings, and <code>User/globalStorage</code> holds what extensions save. VS Code docs don't list the cache folders one by one; Tidymint's rule, built on a real Mac, treats these as cache.</p>

<h2 id="tidymint">Clear VS Code cache with Tidymint</h2>
<p>Good for you if you'd rather see each group with its size and a label before anything moves.</p>
<ol>
<li>Quit VS Code. In Tidymint, click <b>Clean by App</b>, then <b>Visual Studio Code</b>.</li>
<li><b>Cache and logs</b> is marked <b>Safe</b> and ticked. <b>AI agent SDK cache</b> and <b>Per-project state</b> wait for you to choose. <b>Settings and extensions</b> is <b>Locked</b>.</li>
<li>Click <b>Move to Trash</b>, then confirm.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Clean by App in Tidymint: Visual Studio Code with cache and logs, AI agent SDK cache, per-project state and settings listed apart" width="1600" height="1079" loading="lazy"><figcaption>Clean by App in Tidymint: Visual Studio Code with cache and logs, AI agent SDK cache, per-project state and settings listed apart.</figcaption></figure>
<p>The AI agent SDK cache is downloaded by VS Code's built-in AI agent features and comes back when needed. Per-project state holds open editors, unsaved-file history and extension state for each project; clearing it loses that memory, not your files. If VS Code is open, Tidymint asks you to quit it first, and folders with a database inside are always left out. Everything goes to the Trash, and Undo puts it back while it's still there.</p>

<h2 id="extensions">Remove extensions you don't use</h2>
<p>Extensions often take more space than the cache. On our test Mac they took 864 MB, about twice the cache folders together. Tidymint keeps them locked, so remove the ones you don't need inside VS Code.</p>
<ol>
<li>Open the <b>Extensions</b> view: click the Extensions icon in the Activity Bar.</li>
<li>Click the <b>Manage</b> gear next to an extension and choose <b>Uninstall</b>.</li>
<li>Click <b>Restart Extensions</b> when VS Code asks.</li>
</ol>
<p>Prefer Terminal? <code>code --list-extensions</code> lists them, and <code>code --uninstall-extension publisher.extension</code> removes one by its ID.</p>
<div class="ptip"><p><b>Pro tip:</b> before you delete anything to fix a problem, start a separate copy with <code>code --user-data-dir ~/vscode-test</code>. It runs with its own settings and extensions, so you can see whether a fresh profile fixes it.</p></div>

<h2 id="reset">Start fresh: the clean uninstall</h2>
<p>To remove everything, VS Code's docs say to delete <code>~/Library/Application Support/Code</code>, <code>~/.vscode-shared</code> and <code>~/.vscode</code>. That returns your Mac to the state before you installed VS Code, settings and extensions included. Run <code>code --list-extensions</code> first and save the list, so you can install them again later. For Xcode, Docker and other developer files, see <a href="{HOME}clean-developer-files-mac/">how to free up space from developer files</a>.</p>
''',
  faq=[("Is it safe to delete the VS Code cache on Mac?",
        "Yes for folders like Cache, CachedData and logs, with VS Code closed. Tidymint marks them Safe and notes that VS Code rebuilds them on next launch. Leave the User folder and ~/.vscode alone: they hold your settings and extensions."),
       ("Where is the VS Code cache on Mac?",
        "Most of it is in ~/Library/Application Support/Code, in folders such as Cache, CachedData, CachedExtensionVSIXs, Code Cache, GPUCache and logs. A small part sits in ~/Library/Caches/com.microsoft.VSCode. Extensions live apart in ~/.vscode/extensions."),
       ("Will clearing VS Code cache delete my settings or extensions?",
        "No, as long as you leave the User folder and ~/.vscode in place. Settings are in Code/User/settings.json and extensions in ~/.vscode/extensions. Tidymint keeps both locked. Only a clean uninstall removes them."),
       ("What is workspaceStorage in VS Code?",
        "It holds per-project state: open editors, unsaved-file history and what extensions remember for each project. Tidymint lists it under Per-project state, unticked. Clearing it loses that memory, not your files.")],
  sources=[("VS Code docs: Uninstall Visual Studio Code", "https://code.visualstudio.com/docs/setup/uninstall"),
           ("VS Code docs: User and workspace settings", "https://code.visualstudio.com/docs/configure/settings"),
           ("VS Code docs: Extension Marketplace", "https://code.visualstudio.com/docs/configure/extensions/extension-marketplace"),
           ("VS Code docs: Command Line Interface", "https://code.visualstudio.com/docs/configure/command-line"),
           ("VS Code docs: FAQ (blank window, GPUCache)", "https://code.visualstudio.com/docs/supporting/faq")],
  related=[],
  more=[("Xcode, Docker, node_modules: free up space on Mac", "{HOME}clean-developer-files-mac/", "Build data, simulators, packages and local AI models."),
        ("How to delete local AI models on Mac", "{HOME}delete-local-ai-models-mac/", "Ollama, LM Studio and Hugging Face, one model at a time."),
        ("How to clear cache on Mac", "{HOME}clear-cache-mac/", "What is safe to delete in your caches, and what to leave alone."),
        ("How to clear Outlook cache on Mac", "{HOME}clear-outlook-cache-mac/", "Clear caches and logs, keep your mailbox.")],
  alt="xoa-cache-vscode-mac"),

# 40. xoa-cache-vscode-mac (VI)
dict(
  lang="vi", slug="xoa-cache-vscode-mac", topic="apps", date="2026-12-18", read="6 phút đọc", layout="A",
  title="Xoá cache VS Code trên Mac, giữ cài đặt (2026) | Tidymint",
  desc="Xoá cache VS Code trên Mac: thư mục nào trong Application Support/Code là cache, cách gỡ tiện ích không dùng, và phần nào cần giữ để không mất cài đặt.",
  crumb="Xoá cache VS Code",
  h1="Cách xoá cache VS Code trên Mac",
  dek="VS Code giữ bộ nhớ đệm, nhật ký, trạng thái từng dự án và tiện ích trong hai thư mục. Bài này chỉ cách xoá cache, bớt tiện ích, mà vẫn giữ cài đặt.",
  side="Dọn bộ nhớ đệm và nhật ký VS Code. Cài đặt và tiện ích luôn được khoá.",
  tldr="",
  toc=[("noi-luu", "VS Code lưu dữ liệu ở đâu"),
       ("finder", "Xoá thư mục cache bằng Finder"),
       ("tidymint", "Xoá cache VS Code bằng Tidymint"),
       ("tien-ich", "Gỡ tiện ích không dùng"),
       ("go-sach", "Làm lại từ đầu: gỡ sạch"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Xoá cache VS Code trên Mac",
         ["Thoát VS Code bằng Command-Q.",
          "Trong Finder, nhấn Shift-Command-G, đi tới ~/Library/Application Support/Code.",
          "Chuyển các thư mục cache như Cache, CachedData, logs vào Thùng rác.",
          "Mở lại VS Code."]),
  body='''
<p>VS Code hiện cửa sổ trắng sau khi cập nhật, hoặc thư mục của nó trong Thư viện cứ phình ra. Xoá cache rất nhanh, miễn là bạn biết thư mục nào đang giữ cài đặt.</p>
<p class="answer"><b>Trả lời ngắn:</b> thoát VS Code bằng <kbd>⌘</kbd><kbd>Q</kbd>. Trong Finder, nhấn <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> rồi đi tới <code>~/Library/Application Support/Code</code>. Chuyển các thư mục cache như <code>Cache</code>, <code>CachedData</code>, <code>CachedExtensionVSIXs</code>, <code>logs</code> vào Thùng rác. Để nguyên thư mục <code>User</code>: cài đặt của bạn nằm ở đó.</p>
<div class="tbl"><table class="ways"><tr><th>Cách</th><th>Xoá được gì</th><th>Ghi chú</th></tr>
<tr><td>Finder</td><td>Thư mục cache và nhật ký</td><td>Để yên thư mục User</td></tr>
<tr><td>Dọn theo ứng dụng của Tidymint</td><td>Bộ nhớ đệm, nhật ký; phần còn lại bạn tự chọn</td><td>Cài đặt và tiện ích luôn được khoá</td></tr>
<tr><td>Mục Tiện ích trong VS Code</td><td>Tiện ích không còn dùng</td><td>Thường là thư mục lớn nhất</td></tr>
<tr><td>Gỡ sạch</td><td>Mọi thứ, kể cả cài đặt</td><td>Như lúc chưa cài VS Code</td></tr></table></div>

<h2 id="noi-luu">VS Code lưu dữ liệu ở đâu</h2>
<p>VS Code dùng hai thư mục trên Mac. Dữ liệu người dùng, gồm cả cài đặt, nằm trong <code>~/Library/Application Support/Code</code>. File cài đặt là <code>Code/User/settings.json</code>. Tiện ích mở rộng nằm riêng, trong <code>~/.vscode/extensions</code>.</p>
<p>Trên máy thử của chúng tôi, thư mục Code chiếm 513 MB. Thư mục cache lớn nhất bên trong là <code>CachedExtensionVSIXs</code>, 361 MB. Thư mục tiện ích chiếm 864 MB.</p>

<h2 id="finder">Xoá thư mục cache bằng Finder</h2>
<p>Hợp khi VS Code lỗi sau cập nhật, hoặc bạn muốn lấy lại chỗ mà không cần app nào. Trang Hỏi đáp của VS Code gợi ý xoá <code>GPUCache</code> khi cửa sổ trắng sau cập nhật.</p>
<ol>
<li>Thoát VS Code bằng <kbd>⌘</kbd><kbd>Q</kbd>.</li>
<li>Trong Finder, chọn <b>Đi → Đi tới thư mục</b>, hoặc nhấn <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd>, rồi gõ <code>~/Library/Application Support/Code</code>.</li>
<li>Chọn <code>Cache</code>, <code>CachedData</code>, <code>CachedExtensionVSIXs</code>, <code>CachedProfilesData</code>, <code>Code Cache</code>, <code>GPUCache</code>, <code>logs</code>, rồi kéo vào Thùng rác.</li>
<li>Mở lại VS Code.</li>
</ol>
<p>Đừng đụng vào <code>User</code>: thư mục này giữ cài đặt, còn <code>User/globalStorage</code> giữ những gì tiện ích lưu lại. Tài liệu VS Code không liệt kê từng thư mục cache; luật của Tidymint, dựng trên máy Mac thật, xếp các thư mục này vào nhóm cache.</p>

<h2 id="tidymint">Xoá cache VS Code bằng Tidymint</h2>
<p>Hợp khi bạn muốn thấy từng nhóm kèm dung lượng và nhãn trước khi chuyển gì đi.</p>
<ol>
<li>Thoát VS Code. Trong Tidymint, bấm <b>Dọn theo ứng dụng</b>, rồi <b>Visual Studio Code</b>.</li>
<li><b>Bộ nhớ đệm và nhật ký</b> có nhãn <b>An toàn</b> và được chọn sẵn. <b>Bộ nhớ đệm SDK trợ lý AI</b> và <b>Trạng thái từng dự án</b> để bạn tự chọn. <b>Cài đặt và tiện ích mở rộng</b> luôn <b>Khoá</b>.</li>
<li>Bấm <b>Chuyển vào Thùng rác</b>, rồi xác nhận.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Dọn theo ứng dụng trong Tidymint: Visual Studio Code với bộ nhớ đệm và nhật ký, bộ nhớ đệm SDK trợ lý AI, trạng thái từng dự án và cài đặt tách riêng" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: Visual Studio Code với bộ nhớ đệm và nhật ký, bộ nhớ đệm SDK trợ lý AI, trạng thái từng dự án và cài đặt tách riêng.</figcaption></figure>
<p>Bộ nhớ đệm SDK trợ lý AI do tính năng trợ lý AI có sẵn trong VS Code tải về, khi cần sẽ tải lại. Trạng thái từng dự án gồm tab đang mở, lịch sử file chưa lưu và trạng thái tiện ích của từng dự án; dọn là mất phần ghi nhớ này, không mất file. Nếu VS Code còn mở, Tidymint nhắc bạn tắt trước, và thư mục có database bên trong luôn được bỏ qua. Mọi thứ luôn vào Thùng rác trước, và Hoàn tác trả lại khi chúng còn trong Thùng rác.</p>

<h2 id="tien-ich">Gỡ tiện ích không dùng</h2>
<p>Tiện ích thường chiếm nhiều chỗ hơn cache. Trên máy thử của chúng tôi, chúng chiếm 864 MB, gần gấp đôi các thư mục cache cộng lại. Tidymint luôn khoá phần này, nên gỡ những cái không cần ngay trong VS Code.</p>
<ol>
<li>Mở mục <b>Extensions</b> (Tiện ích): bấm biểu tượng Extensions trên Activity Bar, cột icon bên trái.</li>
<li>Bấm bánh răng <b>Manage</b> cạnh tiện ích, chọn <b>Uninstall</b>.</li>
<li>Bấm <b>Restart Extensions</b> khi VS Code hỏi.</li>
</ol>
<p>Quen Terminal? <code>code --list-extensions</code> liệt kê tiện ích, còn <code>code --uninstall-extension publisher.extension</code> gỡ một tiện ích theo ID.</p>
<div class="ptip"><p><b>Mẹo:</b> trước khi xoá gì để sửa lỗi, mở một bản riêng bằng <code>code --user-data-dir ~/vscode-test</code>. Bản này chạy với cài đặt và tiện ích riêng, nên bạn biết được hồ sơ mới có hết lỗi không.</p></div>

<h2 id="go-sach">Làm lại từ đầu: gỡ sạch</h2>
<p>Muốn xoá hết, tài liệu VS Code hướng dẫn xoá <code>~/Library/Application Support/Code</code>, <code>~/.vscode-shared</code> và <code>~/.vscode</code>. Mac sẽ trở lại như trước khi cài VS Code, mất cả cài đặt và tiện ích. Chạy <code>code --list-extensions</code> trước và lưu danh sách lại, để sau này cài lại cho nhanh. Dọn Xcode, Docker và dữ liệu lập trình khác: xem <a href="{HOME}don-du-lieu-lap-trinh-mac/">cách dọn dữ liệu lập trình trên Mac</a>.</p>
''',
  faq=[("Xoá cache VS Code trên Mac có an toàn không?",
        "Có, với các thư mục như Cache, CachedData, logs, khi VS Code đã thoát. Tidymint gắn nhãn An toàn và ghi VS Code tự tạo lại khi mở. Để yên thư mục User và ~/.vscode: chúng giữ cài đặt và tiện ích của bạn."),
       ("Cache VS Code trên Mac nằm ở đâu?",
        "Phần lớn nằm trong ~/Library/Application Support/Code, ở các thư mục Cache, CachedData, CachedExtensionVSIXs, Code Cache, GPUCache và logs. Một phần nhỏ nằm ở ~/Library/Caches/com.microsoft.VSCode. Tiện ích mở rộng thì nằm riêng trong ~/.vscode/extensions."),
       ("Xoá cache VS Code có mất cài đặt hay tiện ích không?",
        "Không, miễn là bạn để nguyên thư mục User và ~/.vscode. Cài đặt nằm trong Code/User/settings.json, tiện ích trong ~/.vscode/extensions. Tidymint luôn khoá cả hai. Chỉ khi gỡ sạch thì chúng mới mất."),
       ("workspaceStorage trong VS Code là gì?",
        "Là trạng thái từng dự án: tab đang mở, lịch sử file chưa lưu, những gì tiện ích ghi nhớ cho từng dự án. Tidymint xếp nó vào Trạng thái từng dự án, không chọn sẵn. Dọn là mất phần ghi nhớ, không mất file.")],
  sources=[("Tài liệu VS Code: Uninstall Visual Studio Code", "https://code.visualstudio.com/docs/setup/uninstall"),
           ("Tài liệu VS Code: User and workspace settings", "https://code.visualstudio.com/docs/configure/settings"),
           ("Tài liệu VS Code: Extension Marketplace", "https://code.visualstudio.com/docs/configure/extensions/extension-marketplace"),
           ("Tài liệu VS Code: Command Line Interface", "https://code.visualstudio.com/docs/configure/command-line"),
           ("Tài liệu VS Code: FAQ (cửa sổ trắng, GPUCache)", "https://code.visualstudio.com/docs/supporting/faq")],
  related=[],
  more=[("Xcode, Docker, node_modules ngốn ổ Mac: dọn sao", "{HOME}don-du-lieu-lap-trinh-mac/", "Dữ liệu build, máy ảo, gói thư viện, mô hình AI."),
        ("Cách xoá mô hình AI trên Mac", "{HOME}xoa-mo-hinh-ai-tren-mac/", "Ollama, LM Studio, Hugging Face, từng mô hình một."),
        ("Cách xoá bộ nhớ đệm trên MacBook", "{HOME}xoa-bo-nho-dem-macbook/", "Phần nào xoá được, phần nào nên để yên."),
        ("Cách xoá cache Outlook trên Mac", "{HOME}xoa-cache-outlook-mac/", "Dọn bộ nhớ đệm, nhật ký, giữ hộp thư.")],
  alt="clear-vscode-cache-mac"),

# 41. delete-local-ai-models-mac (EN)
dict(
  lang="en", slug="delete-local-ai-models-mac", topic="apps", date="2026-12-18", read="7 min read", layout="A",
  title="How to Delete Local AI Models on Mac (2026) | Tidymint",
  desc="Delete local AI models on Mac: remove Ollama models with ollama rm, clear the Hugging Face cache with hf cache rm, and free LM Studio models and old engines.",
  crumb="Delete local AI models",
  h1="How to Delete Local AI Models on Mac",
  dek="Ollama, LM Studio and Hugging Face each keep models in their own folder, often several GB per model. Here is how to see them and delete the ones you don't use.",
  side="See every local AI model by name and size. Nothing is ticked for you.",
  tldr="",
  toc=[("ollama", "Delete Ollama models"),
       ("huggingface", "Clear the Hugging Face cache"),
       ("lmstudio", "Delete LM Studio models and old engines"),
       ("tidymint", "Delete AI models with Tidymint"),
       ("faq", "FAQ")],
  howto=("Delete an Ollama model on Mac",
         ["Open Terminal.",
          "Run ollama ls to list your models.",
          "Run ollama rm followed by the model name.",
          "Run ollama ls again to check it is gone."]),
  body='''
<p>You tried a few models in Ollama or LM Studio, and now your disk is short by tens of gigabytes. The models are still there, and each tool keeps them somewhere different.</p>
<p class="answer"><b>The short answer:</b> for Ollama, run <code>ollama ls</code>, then <code>ollama rm</code> and the model name. For Hugging Face, run <code>hf cache ls</code>, then <code>hf cache rm</code> and the repo, such as <code>model/bert-base-cased</code>. For LM Studio, quit the app and move the model's folder out of <code>~/.lmstudio/models</code>. Tidymint lists all three by model name.</p>
<div class="tbl"><table class="ways"><tr><th>Tool</th><th>Where models live</th><th>How to delete</th></tr>
<tr><td>Ollama</td><td><code>~/.ollama/models</code></td><td><code>ollama rm</code></td></tr>
<tr><td>Hugging Face</td><td><code>~/.cache/huggingface/hub</code></td><td><code>hf cache rm</code> (permanent)</td></tr>
<tr><td>LM Studio</td><td><code>~/.lmstudio/models</code></td><td>Move the model folder to the Trash</td></tr>
<tr><td>Tidymint</td><td>All three, one row per model</td><td>To the Trash, with Undo</td></tr></table></div>

<h2 id="ollama">Delete Ollama models</h2>
<p>Ollama keeps models in <code>~/.ollama/models</code>, unless you moved them with the <code>OLLAMA_MODELS</code> variable. Models share files, so use Ollama's own command rather than deleting files by hand.</p>
<ol>
<li>Open Terminal.</li>
<li>Run <code>ollama ls</code> to see your models and their sizes.</li>
<li>Run <code>ollama rm gemma4</code>, with your model's name in place of <code>gemma4</code>.</li>
<li>Run <code>ollama ls</code> again to check it's gone.</li>
</ol>
<p>Need it later? <code>ollama pull gemma4</code> downloads it again. Don't delete the whole <code>~/.ollama</code> folder just to remove models: it also holds the key Ollama uses to sign in to ollama.com.</p>

<h2 id="huggingface">Clear the Hugging Face cache</h2>
<p>Hugging Face tools download models to <code>~/.cache/huggingface/hub</code>, unless you set <code>HF_HOME</code> or <code>HF_HUB_CACHE</code>. Its <code>hf</code> command shows and deletes them.</p>
<ol>
<li>Run <code>hf cache ls</code> to see what is stored and how big it is.</li>
<li>Run <code>hf cache rm model/bert-base-cased</code>, with your repo in its place, and confirm.</li>
<li>Run <code>hf cache prune</code> to remove leftovers: old revisions, unfinished downloads and shared files no repo uses.</li>
</ol>
<p><code>hf cache rm</code> deletes for good; it doesn't use the Trash. Large files can be shared between repos, so delete with <code>hf</code> rather than by hand: Hugging Face warns that other tools may delete a shared file another repo still uses.</p>
<div class="ptip"><p><b>Pro tip:</b> add <code>--dry-run</code> to <code>hf cache rm</code> to see what would be deleted and how much space it frees, before anything goes.</p></div>

<h2 id="lmstudio">Delete LM Studio models and old engines</h2>
<p>LM Studio keeps models in <code>~/.lmstudio/models</code>, one folder per publisher, then one per model. You can change that folder in the <b>My Models</b> tab, so check there first.</p>
<ol>
<li>Quit LM Studio.</li>
<li>In Finder, press <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> and go to <code>~/.lmstudio/models</code>.</li>
<li>Open the publisher's folder and drag the model's folder to the Trash.</li>
</ol>
<p>Careful with models you added using <code>lms import</code>: by default it moves the file in, so the copy in LM Studio may be the only one. LM Studio's engines take space too. On our test Mac, two versions of both the llama.cpp and MLX engines sat side by side after updates. <code>lms runtime ls</code> lists them and <code>lms runtime remove</code> uninstalls one.</p>

<h2 id="tidymint">Delete AI models with Tidymint</h2>
<p>Good for you if you'd rather see every model by name and size first. Tidymint finds Ollama, Hugging Face and LM Studio, also when you moved their folders with <code>launchctl setenv</code> or in LM Studio's My Models tab.</p>
<ol>
<li>Quit Ollama and LM Studio. In Tidymint, click <b>Clean by App</b>, then <b>Ollama</b>, <b>Hugging Face</b> or <b>LM Studio</b>.</li>
<li>Tick the models you no longer use. Nothing is ticked for you. In LM Studio, <b>Old engine versions</b> is listed too; the versions in use stay, so your models still run.</li>
<li>Click <b>Move to Trash</b>, then confirm.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Clean by App in Tidymint: each app shows what can be cleaned and what stays locked" width="1600" height="1079" loading="lazy"><figcaption>Clean by App in Tidymint: each app shows what can be cleaned and what stays locked.</figcaption></figure>
<p>Files that several Ollama models share get their own line, and go only when every model using them is ticked. A shared Hugging Face file goes with a model only when no other model uses it. Ollama's sign-in key, your Hugging Face token and the LM Studio engines in use are locked. Tidymint reads the list again just before cleaning; if anything changed, nothing moves. Everything goes to the Trash, and Undo puts it back while it's still there.</p>
''',
  faq=[("Where are Ollama models stored on Mac?",
        "In ~/.ollama/models. If you set the OLLAMA_MODELS variable, they are in that folder instead. For the Ollama app on a Mac, Ollama says to set variables with launchctl setenv, then restart the app."),
       ("Can I delete the .ollama folder?",
        "Not just to remove models. It holds your models and the key Ollama uses to sign in to ollama.com. Remove models with ollama rm. Ollama's uninstall steps delete ~/.ollama only when you remove Ollama completely."),
       ("How do I clear the Hugging Face cache on Mac?",
        "Run hf cache ls to see what is stored, then hf cache rm with the repo name to delete it, and hf cache prune for leftovers. The cache is in ~/.cache/huggingface/hub unless you set HF_HOME or HF_HUB_CACHE."),
       ("Can I get a deleted model back?",
        "Usually yes: ollama pull downloads an Ollama model again, and Hugging Face downloads a model the next time a tool needs it. A model you added with lms import may exist nowhere else. With Tidymint, Undo puts it back from the Trash.")],
  sources=[("Ollama docs: FAQ (where models are stored, environment variables on Mac)", "https://docs.ollama.com/faq"),
           ("Ollama docs: CLI reference", "https://docs.ollama.com/cli"),
           ("Ollama docs: macOS (files and uninstall)", "https://docs.ollama.com/macos"),
           ("Hugging Face docs: Manage the huggingface_hub cache", "https://huggingface.co/docs/huggingface_hub/guides/manage-cache"),
           ("Hugging Face docs: Environment variables", "https://huggingface.co/docs/huggingface_hub/package_reference/environment_variables"),
           ("LM Studio docs: Download a model (change the models folder)", "https://lmstudio.ai/docs/app/basics/download-model"),
           ("LM Studio docs: Import models (folder structure)", "https://lmstudio.ai/docs/app/advanced/import-model"),
           ("LM Studio docs: lms import", "https://lmstudio.ai/docs/cli/local-models/import"),
           ("LM Studio docs: lms runtime", "https://lmstudio.ai/docs/cli/runtime/runtime")],
  related=[],
  more=[("Xcode, Docker, node_modules: free up space on Mac", "{HOME}clean-developer-files-mac/", "Build data, simulators, packages and local AI models."),
        ("How to clear VS Code cache on Mac", "{HOME}clear-vscode-cache-mac/", "Clear caches and logs, keep your settings and extensions."),
        ("How to find large files on Mac", "{HOME}find-large-files-mac/", "See which files and folders take the most space."),
        ("Why your Mac keeps filling up on its own", "{HOME}mac-storage-keeps-filling-up/", "Six things that quietly eat space, and how to stop each one.")],
  alt="xoa-mo-hinh-ai-tren-mac"),

# 41. xoa-mo-hinh-ai-tren-mac (VI)
dict(
  lang="vi", slug="xoa-mo-hinh-ai-tren-mac", topic="apps", date="2026-12-18", read="7 phút đọc", layout="A",
  title="Xoá mô hình AI trên Mac: Ollama, LM Studio (2026) | Tidymint",
  desc="Xoá mô hình AI trên Mac: gỡ model Ollama bằng ollama rm, dọn cache Hugging Face bằng hf cache rm, xoá model LM Studio và bộ máy bản cũ để lấy lại ổ.",
  crumb="Xoá mô hình AI",
  h1="Cách xoá mô hình AI trên Mac",
  dek="Ollama, LM Studio và Hugging Face mỗi bên giữ mô hình ở một thư mục riêng, thường vài GB mỗi mô hình. Bài này chỉ cách xem chúng và xoá cái bạn không dùng.",
  side="Xem từng mô hình AI theo tên và dung lượng. Không chọn sẵn cái nào.",
  tldr="",
  toc=[("ollama", "Xoá mô hình Ollama"),
       ("huggingface", "Dọn cache Hugging Face"),
       ("lmstudio", "Xoá mô hình và bộ máy cũ của LM Studio"),
       ("tidymint", "Xoá mô hình AI bằng Tidymint"),
       ("faq", "Câu hỏi thường gặp")],
  howto=("Xoá mô hình Ollama trên Mac",
         ["Mở Terminal.",
          "Chạy ollama ls để xem danh sách mô hình.",
          "Chạy ollama rm kèm tên mô hình.",
          "Chạy lại ollama ls để chắc mô hình đã mất."]),
  body='''
<p>Bạn thử vài mô hình trong Ollama hay LM Studio, giờ ổ hụt mất mấy chục GB. Các mô hình vẫn nằm đó, và mỗi công cụ cất chúng một nơi.</p>
<p class="answer"><b>Trả lời ngắn:</b> với Ollama, chạy <code>ollama ls</code>, rồi <code>ollama rm</code> kèm tên mô hình. Với Hugging Face, chạy <code>hf cache ls</code>, rồi <code>hf cache rm</code> kèm tên repo, ví dụ <code>model/bert-base-cased</code>. Với LM Studio, thoát app rồi chuyển thư mục mô hình ra khỏi <code>~/.lmstudio/models</code>. Tidymint liệt kê cả ba theo tên mô hình.</p>
<div class="tbl"><table class="ways"><tr><th>Công cụ</th><th>Mô hình nằm ở</th><th>Cách xoá</th></tr>
<tr><td>Ollama</td><td><code>~/.ollama/models</code></td><td><code>ollama rm</code></td></tr>
<tr><td>Hugging Face</td><td><code>~/.cache/huggingface/hub</code></td><td><code>hf cache rm</code> (xoá hẳn)</td></tr>
<tr><td>LM Studio</td><td><code>~/.lmstudio/models</code></td><td>Chuyển thư mục mô hình vào Thùng rác</td></tr>
<tr><td>Tidymint</td><td>Cả ba, mỗi mô hình một dòng</td><td>Vào Thùng rác, hoàn tác được</td></tr></table></div>

<h2 id="ollama">Xoá mô hình Ollama</h2>
<p>Ollama cất mô hình ở <code>~/.ollama/models</code>, trừ khi bạn đã dời đi bằng biến <code>OLLAMA_MODELS</code>. Các mô hình dùng chung file với nhau, nên dùng lệnh của Ollama thay vì xoá file bằng tay.</p>
<ol>
<li>Mở Terminal.</li>
<li>Chạy <code>ollama ls</code> để xem các mô hình và dung lượng.</li>
<li>Chạy <code>ollama rm gemma4</code>, thay <code>gemma4</code> bằng tên mô hình của bạn.</li>
<li>Chạy lại <code>ollama ls</code> để chắc mô hình đã mất.</li>
</ol>
<p>Sau này cần lại? <code>ollama pull gemma4</code> tải về lần nữa. Đừng xoá cả thư mục <code>~/.ollama</code> chỉ để bỏ mô hình: trong đó còn có khoá Ollama dùng để đăng nhập ollama.com.</p>

<h2 id="huggingface">Dọn cache Hugging Face</h2>
<p>Các công cụ Hugging Face tải mô hình về <code>~/.cache/huggingface/hub</code>, trừ khi bạn đặt <code>HF_HOME</code> hay <code>HF_HUB_CACHE</code>. Lệnh <code>hf</code> giúp xem và xoá chúng.</p>
<ol>
<li>Chạy <code>hf cache ls</code> để xem đang lưu gì, chiếm bao nhiêu.</li>
<li>Chạy <code>hf cache rm model/bert-base-cased</code>, thay bằng repo của bạn, rồi xác nhận.</li>
<li>Chạy <code>hf cache prune</code> để dọn phần thừa: bản cũ, bản tải dở, file dùng chung không còn repo nào dùng.</li>
</ol>
<p><code>hf cache rm</code> xoá hẳn, không qua Thùng rác. File lớn có thể dùng chung giữa nhiều repo, nên xoá bằng <code>hf</code> thay vì bằng tay: Hugging Face cảnh báo công cụ khác có thể xoá nhầm file chung mà repo khác còn dùng.</p>
<div class="ptip"><p><b>Mẹo:</b> thêm <code>--dry-run</code> vào <code>hf cache rm</code> để xem sẽ xoá gì, lấy lại bao nhiêu chỗ, trước khi xoá thật.</p></div>

<h2 id="lmstudio">Xoá mô hình và bộ máy cũ của LM Studio</h2>
<p>LM Studio cất mô hình ở <code>~/.lmstudio/models</code>, mỗi nhà phát hành một thư mục, trong đó mỗi mô hình một thư mục. Thư mục này đổi được ở thẻ <b>My Models</b>, nên xem ở đó trước.</p>
<ol>
<li>Thoát LM Studio.</li>
<li>Trong Finder, nhấn <kbd>⇧</kbd><kbd>⌘</kbd><kbd>G</kbd> rồi đi tới <code>~/.lmstudio/models</code>.</li>
<li>Mở thư mục nhà phát hành, kéo thư mục mô hình vào Thùng rác.</li>
</ol>
<p>Cẩn thận với mô hình thêm bằng <code>lms import</code>: lệnh này mặc định chuyển file vào, nên bản trong LM Studio có thể là bản duy nhất. Bộ máy chạy mô hình của LM Studio cũng chiếm chỗ. Trên máy thử của chúng tôi, mỗi bộ máy llama.cpp và MLX có hai bản nằm cạnh nhau sau các lần cập nhật. <code>lms runtime ls</code> liệt kê chúng, <code>lms runtime remove</code> gỡ một bản.</p>

<h2 id="tidymint">Xoá mô hình AI bằng Tidymint</h2>
<p>Hợp khi bạn muốn thấy từng mô hình theo tên và dung lượng trước. Tidymint tìm được Ollama, Hugging Face và LM Studio, kể cả khi bạn đã dời thư mục bằng <code>launchctl setenv</code> hay ở thẻ My Models của LM Studio.</p>
<ol>
<li>Thoát Ollama và LM Studio. Trong Tidymint, bấm <b>Dọn theo ứng dụng</b>, rồi <b>Ollama</b>, <b>Hugging Face</b> hoặc <b>LM Studio</b>.</li>
<li>Tick các mô hình không còn dùng. Không có gì được chọn sẵn. Ở LM Studio còn có <b>Bộ máy bản cũ</b>; bản đang dùng được giữ nguyên nên mô hình vẫn chạy.</li>
<li>Bấm <b>Chuyển vào Thùng rác</b>, rồi xác nhận.</li>
</ol>
<figure class="fig-app wide"><img src="../byapp.jpg" alt="Dọn theo ứng dụng trong Tidymint: mỗi app ghi rõ phần dọn được và phần luôn được khoá" width="1600" height="1079" loading="lazy"><figcaption>Dọn theo ứng dụng trong Tidymint: mỗi app ghi rõ phần dọn được và phần luôn được khoá.</figcaption></figure>
<p>File mà nhiều mô hình Ollama dùng chung có dòng riêng, và chỉ đi khi mọi mô hình dùng nó đều được tick. File chung của Hugging Face chỉ đi theo một mô hình khi không mô hình nào khác dùng. Khoá đăng nhập Ollama, mã đăng nhập Hugging Face và bộ máy LM Studio đang dùng luôn được khoá. Ngay trước khi dọn, Tidymint đọc lại danh sách; có gì thay đổi thì không chuyển gì cả. Mọi thứ luôn vào Thùng rác trước, và Hoàn tác trả lại khi chúng còn trong Thùng rác.</p>
''',
  faq=[("Mô hình Ollama trên Mac nằm ở đâu?",
        "Ở ~/.ollama/models. Nếu bạn đặt biến OLLAMA_MODELS thì mô hình nằm ở thư mục đó. Với app Ollama trên Mac, Ollama hướng dẫn đặt biến bằng launchctl setenv, rồi mở lại app."),
       ("Có xoá được thư mục .ollama không?",
        "Đừng xoá chỉ để bỏ mô hình. Thư mục này giữ mô hình và khoá Ollama dùng để đăng nhập ollama.com. Gỡ mô hình bằng ollama rm. Hướng dẫn của Ollama chỉ xoá ~/.ollama khi bạn gỡ hẳn Ollama khỏi máy."),
       ("Dọn cache Hugging Face trên Mac thế nào?",
        "Chạy hf cache ls để xem đang lưu gì, rồi hf cache rm kèm tên repo để xoá, và hf cache prune để dọn phần thừa. Cache nằm ở ~/.cache/huggingface/hub, trừ khi bạn đặt HF_HOME hay HF_HUB_CACHE."),
       ("Xoá rồi có lấy lại mô hình được không?",
        "Thường là được: ollama pull tải lại mô hình Ollama, Hugging Face tải lại khi công cụ cần tới. Mô hình thêm bằng lms import có thể không còn bản nào khác. Dọn bằng Tidymint thì Hoàn tác trả lại từ Thùng rác.")],
  sources=[("Tài liệu Ollama: FAQ (nơi lưu mô hình, biến môi trường trên Mac)", "https://docs.ollama.com/faq"),
           ("Tài liệu Ollama: các lệnh CLI", "https://docs.ollama.com/cli"),
           ("Tài liệu Ollama: macOS (file và cách gỡ)", "https://docs.ollama.com/macos"),
           ("Tài liệu Hugging Face: Manage the huggingface_hub cache", "https://huggingface.co/docs/huggingface_hub/guides/manage-cache"),
           ("Tài liệu Hugging Face: Environment variables", "https://huggingface.co/docs/huggingface_hub/package_reference/environment_variables"),
           ("Tài liệu LM Studio: Download a model (đổi thư mục mô hình)", "https://lmstudio.ai/docs/app/basics/download-model"),
           ("Tài liệu LM Studio: Import models (cấu trúc thư mục)", "https://lmstudio.ai/docs/app/advanced/import-model"),
           ("Tài liệu LM Studio: lms import", "https://lmstudio.ai/docs/cli/local-models/import"),
           ("Tài liệu LM Studio: lms runtime", "https://lmstudio.ai/docs/cli/runtime/runtime")],
  related=[],
  more=[("Xcode, Docker, node_modules ngốn ổ Mac: dọn sao", "{HOME}don-du-lieu-lap-trinh-mac/", "Dữ liệu build, máy ảo, gói thư viện, mô hình AI."),
        ("Cách xoá cache VS Code trên Mac", "{HOME}xoa-cache-vscode-mac/", "Dọn bộ nhớ đệm, nhật ký, giữ cài đặt và tiện ích."),
        ("Cách tìm file lớn trên Mac", "{HOME}tim-file-lon-tren-mac/", "Xem file và thư mục nào chiếm nhiều chỗ nhất."),
        ("Vì sao Mac tự đầy ổ", "{HOME}mac-tu-day-o/", "Sáu thứ âm thầm chiếm chỗ.")],
  alt="delete-local-ai-models-mac"),
]
