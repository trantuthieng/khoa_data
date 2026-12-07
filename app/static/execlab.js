/* Mô hình tương tác cho khóa AI for Executives – Bản chất & Năng lực ứng dụng AI.
 * Component Vue <exec-lab :spec="..." :caption="...">:
 *   mode = 'modelpicker' : Hộp thử cấu hình AI (Dòng mô hình · Temperature · Guardrail) (Buổi 1)
 *   mode = 'datademo'    : Minh họa AI phân tích dữ liệu định lượng (Python) vs định tính (Khảo sát) (Buổi 3)
 *   mode = 'simulator'   : Minh họa AI tạo mô hình mô phỏng kịch bản có thanh trượt (Buổi 3)
 *   mode = 'miniapp'     : Demo 2-trong-1 năng lực Vibe Coding (Công cụ tính báo giá & Mini App MVP) (Buổi 6)
 */
(function () {
  if (!document.getElementById('execlab-css')) {
    const st = document.createElement('style');
    st.id = 'execlab-css';
    st.textContent = `
      .exl { border: 1px solid var(--line); border-radius: 18px; background: var(--panel); padding: 24px; margin: 20px 0; box-shadow: none; }
      .exl-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; }
      .exl-title { font-family: var(--font-display, inherit); font-weight: 600; font-size: 20px; letter-spacing: -0.224px; line-height: 1.24; margin: 0; }
      .exl-sub { font-size: 14px; color: var(--muted); letter-spacing: -0.224px; margin: 4px 0 0; }
      .exl-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(156px, 1fr)); gap: 12px; margin: 12px 0; }
      .exl-kpi { border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; background: var(--bg); }
      .exl-kpi span { font-size: 13px; color: var(--muted); letter-spacing: -0.12px; display: block; }
      .exl-kpi b { font-family: var(--font-display, inherit); font-size: 22px; font-weight: 600; letter-spacing: -0.28px; display: block; margin: 4px 0; line-height: 1.15; }
      .exl-kpi small { font-size: 12.5px; color: var(--muted); }
      .exl-kpi.ok b { color: var(--ok); }
      .exl-kpi.bad b { color: var(--bad); }
      .exl-kpi.brand b { color: var(--brand); }
      .exl-checks { display: flex; flex-direction: column; gap: 8px; margin: 14px 0; }
      .exl-chk { display: flex; gap: 10px; align-items: flex-start; padding: 11px 14px; border: 1px solid var(--line); border-radius: 11px; cursor: pointer; background: var(--bg); font-size: 14.5px; }
      .exl-chk.on { border-color: var(--brand); background: var(--brand-soft); }
      .exl-two { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 14px; margin: 14px 0; }
      .exl-box { border: 1px solid var(--line); border-radius: 14px; padding: 16px; background: var(--bg); }
      .exl-bar-row { display: flex; align-items: center; gap: 10px; margin: 8px 0; font-size: 14px; }
      .exl-bar-track { flex: 1; height: 10px; background: var(--line); border-radius: 9999px; overflow: hidden; }
      .exl-bar-fill { height: 100%; background: var(--brand); border-radius: 9999px; transition: width .25s ease; }
      .exl-bar-fill.ok { background: var(--ok); }
      .exl-bar-fill.warn { background: var(--accent); }
      .exl-bar-fill.bad { background: var(--bad); }
      .exl-note { margin-top: 14px; padding: 12px 16px; border-radius: 11px; background: var(--bg); font-size: 14.5px; border-left: 3px solid var(--brand); }
      .exl-note.warn { background: var(--warn-soft); border-left-color: var(--accent); }
      .exl-note.ok { background: var(--ok-soft); border-left-color: var(--ok); }
      .exl-ctrl { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 12px 0; }
      .exl-ctrl label { display: block; font-size: 13px; color: var(--muted); margin-bottom: 4px; }
      .exl-ctrl input[type="number"], .exl-ctrl input[type="text"], .exl-ctrl select { width: 100%; padding: 8px 12px; border: 1px solid var(--line); border-radius: 11px; background: var(--panel); }
      .exl-ctrl input[type="range"] { width: 100%; accent-color: var(--brand); }
      .exl-chart { display: flex; align-items: flex-end; gap: 10px; height: 118px; padding: 10px 6px 0; border-bottom: 1px solid var(--line); margin: 8px 0 4px; }
      .exl-col { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 4px; height: 100%; justify-content: flex-end; }
      .exl-col-bar { width: 100%; max-width: 40px; background: var(--brand); border-radius: 6px 6px 0 0; transition: height .25s; }
      .exl-col-bar.anom { background: var(--bad); }
      .exl-col-val { font-size: 11.5px; color: var(--muted); font-weight: 600; }
      .exl-col-lb { font-size: 12px; color: var(--muted); }
      .exl-pill { display: inline-block; padding: 3px 10px; border-radius: 9999px; font-size: 12px; font-weight: 600; }
      .exl-pill.ok { background: var(--ok-soft); color: var(--ok); }
      .exl-pill.warn { background: var(--warn-soft); color: var(--accent); }
      .exl-pill.bad { background: var(--bad-soft); color: var(--bad); }
      .exl-tabs { display: flex; gap: 6px; flex-wrap: wrap; }
      .exl-tabs .btn.sm { border-radius: 9999px; }
      .exl-cap { font-size: 13px; color: var(--muted); margin-top: 10px; text-align: center; }
      .exl-quote { font-style: italic; font-size: 13.5px; color: var(--muted); margin-top: 4px; }
    `;
    document.head.appendChild(st);
  }

  function fmtMoney(n) {
    return Math.round(n).toLocaleString('vi-VN') + ' đ';
  }
  function fmtTrieu(n) {
    return n.toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 2 }) + ' triệu';
  }

  const TASKS = [
    {
      id: 'extract',
      label: 'Trích xuất bảng báo giá PDF',
      bestModel: 'fast',
      bestTemp: 'low',
      input: 'Báo giá bảo trì 5 hạng mục kèm ghi chú loại trừ cuối trang.',
      goodOut: 'Xuất bảng 6 cột chuẩn xác từng dòng, tách riêng 3 điều kiện loại trừ ở chân trang và khuyến nghị kiểm lại phép nhân bằng Excel/Python.',
      badModelNote: 'Dùng mô hình suy luận sâu cho tác vụ tách bảng đơn giản vẫn ra đúng nhưng chậm và tốn chi phí gấp nhiều lần.',
      badTempOut: 'Temperature cao (0,8) khiến AI tự diễn giải lại tên hạng mục và đôi lúc tự gộp 2 dòng gần nhau thành 1 dòng — lệch cấu trúc bảng.',
      noGuardOut: 'Không có luật Fallback: khi 1 dòng trong ảnh scan bị mờ đơn giá, AI tự điền một con số ước lượng nghe hợp lý thay vì báo "Mờ/Chưa xác minh".',
    },
    {
      id: 'contract',
      label: 'Đối chiếu 2 phiên bản hợp đồng dài',
      bestModel: 'reason',
      bestTemp: 'low',
      input: 'So sánh bản hợp đồng mẫu (Bản gốc) và bản đối tác chỉnh sửa rải rác ở 5 điều khoản.',
      goodOut: 'Mô hình Suy luận sâu lập luận từng điều, bắt trọn cả các dòng bị XÓA (lãi chậm trả, hoàn trả mặt bằng) và gắn số Điều nguồn.',
      badModelNote: 'Mô hình phản xạ nhanh đôi lúc nhận ra các con số đổi rõ (15 → 45 ngày) nhưng bỏ sót tác động cộng dồn giữa thời điểm nộp cọc và điều khoản hủy sớm.',
      badTempOut: 'Temperature cao (0,8) dễ khiến AI suy đoán thêm ý đồ đối tác hoặc viết nhận xét bay bổng thay vì bám câu chữ điều khoản.',
      noGuardOut: 'Không có luật cấm suy diễn: AI có thể tự đưa ra lời khuyên pháp lý chung chung thay vì đối chiếu đúng văn bản gốc.',
    },
    {
      id: 'copy',
      label: 'Viết 3 phiên bản thông báo & thư chào thuê',
      bestModel: 'fast',
      bestTemp: 'high',
      input: '5 gạch đầu dòng ghi chú kỹ thuật cần chuyển thành bản trang trọng, tin nhắn Zalo ngắn và bản tiếng Anh.',
      goodOut: 'Temperature cao vừa phải (0,7–0,8) tạo giọng văn tự nhiên, linh hoạt giữa 3 phong cách nhưng vẫn giữ nguyên mọi mốc giờ đã cung cấp.',
      badModelNote: 'Mô hình suy luận sâu tốn thời gian chờ hơn mức cần thiết cho tác vụ biên tập văn phong thuần túy.',
      badTempOut: 'Temperature quá thấp (0,0–0,1) khiến 3 phiên bản lặp từ, khô cứng và ít sự khác biệt sắc thái giữa thư trang trọng và tin nhắn thân thiện.',
      noGuardOut: 'Không có ràng buộc "không tự thêm cam kết": AI có thể tự chèn câu "tòa nhà sẽ giảm phí dịch vụ tháng này để đền bù" dù ghi chú không hề có!',
    },
    {
      id: 'triage',
      label: 'Phân loại hàng trăm email tự động',
      bestModel: 'fast',
      bestTemp: 'low',
      input: 'Email khách gửi vào hộp thư chung cần gắn đúng 1 trong 4 bộ phận và xuất JSON.',
      goodOut: 'Fast Model + Temperature thấp + Few-shot: phản hồi dưới 1 giây, đúng chuẩn JSON 100% để đổ thẳng vào bảng theo dõi tự động.',
      badModelNote: 'Dùng mô hình suy luận nặng cho hàng trăm email ngắn làm tăng độ trễ và chi phí API không cần thiết.',
      badTempOut: 'Temperature cao (0,8) khiến AI thỉnh thoảng tự đặt thêm tên phòng ban mới ngoài danh sách 4 nhãn cố định, làm lỗi luồng tự động.',
      noGuardOut: 'Không có chốt Fallback: khi gặp email ngoài 4 nhóm, AI ép đại vào 1 bộ phận sai thay vì gắn nhãn "Cần người xem lại".',
    },
  ];

  const ExecLab = {
    name: 'ExecLab',
    props: { spec: Object, caption: String },
    data() {
      return {
        // 1. Model Picker (Buổi 1)
        taskId: 'contract',
        modelChoice: 'reason',
        tempChoice: 'low',
        useGuard: true,

        // 2. Data Demo (Buổi 3)
        dataTab: 'quant',
        zoneSel: 'all',

        // 3. Simulator (Buổi 3)
        area: 1000,
        price: 350000,
        occNow: 75,
        discount: 10,
        occNew: 90,
        fitoutCost: 0,

        // 4. Vibe Coding Mini App (Buổi 6)
        vibeTab: 'calc',
        // Calculator tab
        cArea: 150,
        cRent: 340000,
        cService: 65000,
        cDiscount: 5,
        cDepositMonths: 3,
        cFreeDays: 15,
        copyMsg: '',
        // MVP List tab
        appQ: '',
        appStatus: '',
        contracts: [
          { ma: 'HD-101', khach: 'Công ty Công nghệ Alpha', phong: 'Tầng 5 – 501', dt: 120, tien: 41.0, hetHan: '20/12/2026', tt: 'Sắp hết hạn' },
          { ma: 'HD-102', khach: 'Tư vấn Thiết kế Beta', phong: 'Tầng 3 – 302', dt: 85, tien: 28.9, hetHan: '30/06/2027', tt: 'Đang hiệu lực' },
          { ma: 'HD-103', khach: 'Thương mại Gamma', phong: 'Tầng 8 – 801', dt: 150, tien: 51.0, hetHan: '15/03/2027', tt: 'Chờ gia hạn' },
          { ma: 'HD-104', khach: 'Giải pháp Số Delta', phong: 'Tầng 6 – 604', dt: 95, tien: 32.3, hetHan: '28/12/2026', tt: 'Sắp hết hạn' },
        ],
        form: { ma: 'HD-105', khach: '', phong: '', dt: 100, tien: 34, hetHan: '31/12/2027', tt: 'Đang hiệu lực' },
        showAdd: false,
        appMsg: '',
      };
    },
    computed: {
      mode() { return (this.spec && this.spec.mode) || 'modelpicker'; },

      // --- 1. Model Picker ---
      tasks() { return TASKS; },
      curTask() { return TASKS.find(t => t.id === this.taskId) || TASKS[0]; },
      pickerStatus() {
        const t = this.curTask;
        const okModel = this.modelChoice === t.bestModel;
        const okTemp = this.tempChoice === t.bestTemp;
        if (okModel && okTemp && this.useGuard) {
          return { cls: 'ok', badge: 'Cấu hình tối ưu', text: t.goodOut };
        }
        const issues = [];
        if (!okTemp) issues.push(t.badTempOut);
        if (!this.useGuard) issues.push(t.noGuardOut);
        if (!okModel) issues.push(t.badModelNote);
        return { cls: 'warn', badge: 'Có điểm cần chỉnh', text: issues.join(' ') };
      },

      // --- 2. Data Demo ---
      zones() {
        return [
          { id: 'A', name: 'Khu A (Hạng B+)', occ: 96, rev: 795, margin: 64.5, debt: 15, trend: [740, 755, 770, 775, 785, 795], anomIdx: -1,
            note: 'Python Sandbox: Khu A có biên lợi nhuận gộp cao nhất (tháng 11: 64,5%; cộng dồn 6 tháng: 64,1%), doanh thu tăng đều 6 tháng và công nợ thấp.' },
          { id: 'B', name: 'Khu B (Hạng B)', occ: 86, rev: 560, margin: 57.5, debt: 36, trend: [510, 528, 536, 545, 470, 560], anomIdx: 4,
            note: 'Cảnh báo bất thường từ Python: Tháng 10 (cột đỏ) diện tích thuê tăng lên 1.530 m² nhưng doanh thu sụt về 470 triệu (đơn giá bình quân rơi từ ~360 xuống ~307 nghìn đ/m²). Biên lợi nhuận tháng 11 là 57,5% nhưng cộng dồn 6 tháng chỉ 55,8% vì bị tháng 10 kéo xuống. AI đề nghị kiểm tra chứng từ gốc thay vì tự đoán.' },
          { id: 'C', name: 'Khu C (Hạng C)', occ: 75, rev: 342, margin: 36.8, debt: 82, trend: [315, 324, 320, 334, 336, 342], anomIdx: -1,
            note: 'Python Sandbox: Khu C có biên lợi nhuận thấp nhất (tháng 11: 36,8%; cộng dồn 6 tháng: 35,8%) và công nợ tăng liên tục 6 tháng (54 → 82 triệu) dù tỷ lệ lấp đầy nhích nhẹ.' },
        ];
      },
      curZone() {
        if (this.zoneSel === 'all') {
          return {
            name: 'Tổng hợp 3 phân khúc (Tệp mẫu 6 tháng)',
            revLabel: '1.697 triệu',
            occ: 86.7,
            margin: 56.6,
            debt: 133,
            trend: [1565, 1607, 1626, 1654, 1591, 1697],
            anomIdx: 4,
            note: 'Python phát hiện tổng T10 tụt xuống 1.591 triệu do điểm bất thường ở Khu B (bấm vào Khu B để xem chi tiết). Nhờ chạy mã thật, AI không bị đánh lừa bởi tỷ lệ hồi phục T11.',
          };
        }
        const z = this.zones.find(x => x.id === this.zoneSel);
        return { name: z.name, revLabel: z.rev + ' triệu', occ: z.occ, margin: z.margin, debt: z.debt, trend: z.trend, anomIdx: z.anomIdx, note: z.note };
      },
      trendMax() { return Math.max(...this.curZone.trend, 1); },
      qualThemes() {
        return [
          { name: 'Điều hòa & Thông khí', count: 4, pct: 27, score: '2,8 / 5', cls: 'warn', quote: '“Buổi chiều hành lang phía Tây nóng; điều hòa phòng họp nhỏ hay chảy nước nhẹ.”' },
          { name: 'Thang máy giờ cao điểm', count: 3, pct: 20, score: '2,3 / 5', cls: 'bad', quote: '“Giờ tan tầm 17h30 và 8h15 sáng chờ thang máy khá lâu; thang số 2 đóng cửa gấp.”' },
          { name: 'Bãi đỗ xe & Hầm B2', count: 3, pct: 20, score: '3,0 / 5', cls: 'warn', quote: '“Hầm xe máy buổi sáng chật, thiếu chỗ ô tô khách họp và sóng điện thoại yếu.”' },
          { name: 'Lễ tân, Kỹ thuật & An ninh', count: 5, pct: 33, score: '4,6 / 5', cls: 'ok', quote: '“Lễ tân thân thiện, kỹ thuật xử lý nhanh trong 15 phút, an ninh thẻ từ yên tâm.”' },
        ];
      },

      // --- 3. Simulator ---
      revNow() { return (Number(this.area) || 0) * (Number(this.price) || 0) * (Number(this.occNow) || 0) / 100; },
      priceNew() { return (Number(this.price) || 0) * (1 - (Number(this.discount) || 0) / 100); },
      revNew() { return (Number(this.area) || 0) * this.priceNew * (Number(this.occNew) || 0) / 100; },
      revDiff() { return this.revNew - this.revNow; },
      breakEvenOcc() {
        const factor = 1 - (Number(this.discount) || 0) / 100;
        if (factor <= 0) return 999;
        return (Number(this.occNow) || 0) / factor;
      },
      paybackMonths() {
        const cost = (Number(this.fitoutCost) || 0) * 1e6;
        if (cost <= 0 || this.revDiff <= 0) return null;
        return cost / this.revDiff;
      },

      // --- 4. Vibe Coding Calculator + MVP ---
      calcRentAfter() { return (Number(this.cRent) || 0) * (1 - (Number(this.cDiscount) || 0) / 100); },
      calcMonthBeforeVat() { return (Number(this.cArea) || 0) * (this.calcRentAfter + (Number(this.cService) || 0)); },
      calcMonthWithVat() { return this.calcMonthBeforeVat * 1.1; },
      calcDeposit() { return this.calcMonthWithVat * (Number(this.cDepositMonths) || 0); },
      calcEffRent24() {
        const freeMonths = (Number(this.cFreeDays) || 0) / 30;
        const paidMonths = Math.max(1, 24 - freeMonths);
        return this.calcRentAfter * (paidMonths / 24);
      },
      filteredContracts() {
        const q = this.appQ.trim().toLowerCase();
        return this.contracts.filter(c =>
          (!this.appStatus || c.tt === this.appStatus) &&
          (!q || c.khach.toLowerCase().includes(q) || c.ma.toLowerCase().includes(q) || c.phong.toLowerCase().includes(q))
        );
      },
    },
    methods: {
      fmtMoney,
      fmtTrieu,
      applyBest() {
        this.modelChoice = this.curTask.bestModel;
        this.tempChoice = this.curTask.bestTemp;
        this.useGuard = true;
      },
      copyQuote() {
        const text = `BÁO GIÁ NHANH (${this.cArea} m²): Tiền thuê sau ưu đãi ${this.cDiscount}% + phí DV (gồm VAT): ${fmtMoney(this.calcMonthWithVat)}/tháng | Đặt cọc ${this.cDepositMonths} tháng: ${fmtMoney(this.calcDeposit)} | Miễn fit-out: ${this.cFreeDays} ngày.`;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).catch(() => {});
        }
        this.copyMsg = 'Đã tạo bản tóm tắt báo giá sẵn sàng dán vào Zalo / Email: ' + text;
      },
      pillCls(tt) {
        if (tt === 'Đang hiệu lực') return 'ok';
        if (tt === 'Sắp hết hạn') return 'warn';
        return 'bad';
      },
      addContract() {
        if (!this.form.ma.trim() || !this.form.khach.trim()) return;
        this.contracts.unshift({
          ma: this.form.ma.trim().toUpperCase(),
          khach: this.form.khach.trim(),
          phong: this.form.phong.trim() || 'Tầng 7 – 702',
          dt: Number(this.form.dt) || 0,
          tien: Number(this.form.tien) || 0,
          hetHan: this.form.hetHan.trim() || '31/12/2027',
          tt: this.form.tt,
        });
        const nextNo = 101 + this.contracts.length;
        this.form = { ma: 'HD-' + nextNo, khach: '', phong: '', dt: 100, tien: 34, hetHan: '31/12/2027', tt: 'Đang hiệu lực' };
        this.showAdd = false;
        this.appMsg = 'Đã thêm dòng thử nghiệm vào bản mẫu Mini App (lưu trong phiên xem).';
      },
    },
    template: `
    <div class="exl">
      <!-- 1. MODEL & CONFIG PICKER (Buổi 1) -->
      <template v-if="mode === 'modelpicker'">
        <div class="exl-head">
          <div>
            <p class="exl-title">🎛️ Phòng thử cấu hình AI – Chọn mô hình, Temperature &amp; Luật chống bịa</p>
            <p class="exl-sub">Chọn 1 nhiệm vụ mẫu rồi thay đổi cấu hình để thấy vì sao cùng là AI nhưng kết quả khác hẳn nhau.</p>
          </div>
          <button type="button" class="btn sm" @click="applyBest">Áp dụng cấu hình tối ưu</button>
        </div>
        <div class="exl-tabs" style="margin-bottom:12px">
          <button v-for="t in tasks" :key="t.id" type="button" class="btn sm" :class="{on: taskId===t.id}" @click="taskId=t.id">{{ t.label }}</button>
        </div>
        <div class="exl-box" style="margin-bottom:12px">
          <b>Đầu vào mẫu:</b> {{ curTask.input }}
        </div>
        <div class="exl-ctrl">
          <div>
            <label>1. Chọn dòng mô hình AI</label>
            <select v-model="modelChoice">
              <option value="fast">Mô hình Phản xạ nhanh (Fast LLM)</option>
              <option value="reason">Mô hình Suy luận sâu (Reasoning Model)</option>
            </select>
          </div>
          <div>
            <label>2. Mức Temperature (Ổn định vs Sáng tạo)</label>
            <select v-model="tempChoice">
              <option value="low">Thấp (0,0 – 0,1 · Ổn định, bám sát)</option>
              <option value="high">Cao (0,7 – 0,8 · Linh hoạt, sáng tạo)</option>
            </select>
          </div>
          <div>
            <label>3. Ràng buộc Fallback (Cấm suy diễn)</label>
            <label class="exl-chk" :class="{on: useGuard}" style="margin:0;padding:8px 12px">
              <input type="checkbox" v-model="useGuard">
              <span>{{ useGuard ? 'Bật: thiếu thì báo Chưa rõ' : 'Tắt: để AI tự đoán' }}</span>
            </label>
          </div>
        </div>
        <div class="exl-note" :class="pickerStatus.cls">
          <span class="exl-pill" :class="pickerStatus.cls === 'ok' ? 'ok' : 'warn'" style="margin-right:8px">{{ pickerStatus.badge }}</span>
          {{ pickerStatus.text }}
        </div>
      </template>

      <!-- 2. DATA ANALYSIS DEMO: QUANT vs QUAL (Buổi 3) -->
      <template v-else-if="mode === 'datademo'">
        <div class="exl-head">
          <div>
            <p class="exl-title">📊 Minh họa 2 năng lực phân tích dữ liệu của AI</p>
            <p class="exl-sub">Chuyển giữa 2 tab để xem AI chạy Python trên bảng số liệu vs AI gom chủ đề từ bình luận tự do.</p>
          </div>
          <div class="exl-tabs">
            <button type="button" class="btn sm" :class="{on: dataTab==='quant'}" @click="dataTab='quant'">1. Định lượng (Python Sandbox)</button>
            <button type="button" class="btn sm" :class="{on: dataTab==='qual'}" @click="dataTab='qual'">2. Định tính (Khảo sát tự do)</button>
          </div>
        </div>

        <template v-if="dataTab === 'quant'">
          <div class="exl-tabs" style="margin-bottom:10px">
            <button type="button" class="btn sm" :class="{on: zoneSel==='all'}" @click="zoneSel='all'">Tất cả</button>
            <button v-for="z in zones" :key="z.id" type="button" class="btn sm" :class="{on: zoneSel===z.id}" @click="zoneSel=z.id">{{ z.name }}</button>
          </div>
          <div class="exl-grid">
            <div class="exl-kpi brand"><span>Doanh thu T11</span><b>{{ curZone.revLabel }}</b><small>Tính bằng Python</small></div>
            <div class="exl-kpi" :class="curZone.occ < 80 ? 'bad' : 'ok'"><span>Tỷ lệ lấp đầy</span><b>{{ curZone.occ }}%</b><small>Tháng gần nhất</small></div>
            <div class="exl-kpi" :class="curZone.margin < 45 ? 'bad' : 'ok'"><span>Biên lợi nhuận gộp T11</span><b>{{ curZone.margin }}%</b><small>(DT − CP) / DT · tháng 11</small></div>
            <div class="exl-kpi bad"><span>Công nợ quá hạn</span><b>{{ curZone.debt }} triệu</b><small>Cần theo dõi</small></div>
          </div>
          <div class="exl-box">
            <b style="font-size:14px">Xu hướng doanh thu 6 tháng – {{ curZone.name }} (triệu đ · cột đỏ = điểm bất thường Python phát hiện)</b>
            <div class="exl-chart">
              <div class="exl-col" v-for="(v, idx) in curZone.trend" :key="idx">
                <span class="exl-col-val">{{ v }}</span>
                <div class="exl-col-bar" :class="{anom: idx === curZone.anomIdx}" :style="{height: Math.max(16, Math.round(v / trendMax * 82)) + 'px'}"></div>
                <span class="exl-col-lb">T{{ idx + 6 }}</span>
              </div>
            </div>
          </div>
          <div class="exl-note"><b>💡 Nhận định kèm kiểm chứng:</b> {{ curZone.note }}</div>
        </template>

        <template v-else>
          <p style="font-size:14px;color:var(--muted);margin-top:0">Từ 15 bình luận viết tự do trong tệp <code>mau_khao_sat_khach_thue.csv</code>, AI tự gom thành 4 nhóm chủ đề, đếm tỷ lệ % và trích câu tiêu biểu:</p>
          <div class="exl-box">
            <div v-for="th in qualThemes" :key="th.name" style="margin-bottom:12px">
              <div class="exl-bar-row" style="margin:4px 0">
                <span style="min-width:190px;font-weight:600">{{ th.name }}</span>
                <div class="exl-bar-track"><div class="exl-bar-fill" :class="th.cls" :style="{width: th.pct * 2.5 + '%'}"></div></div>
                <span style="min-width:125px;text-align:right;font-size:13px"><b>{{ th.count }}</b> ({{ th.pct }}%) · ★ {{ th.score }}</span>
              </div>
              <div class="exl-quote">{{ th.quote }}</div>
            </div>
          </div>
          <div class="exl-note ok"><b>💡 Giá trị nổi bật của AI:</b> Công việc đọc hàng trăm góp ý rời rạc và phân loại chủ đề vốn không thể làm bằng công thức Excel thông thường — AI xử lý trong chưa đầy 30 giây.</div>
        </template>
      </template>

      <!-- 3. SCENARIO SIMULATOR (Buổi 3) -->
      <template v-else-if="mode === 'simulator'">
        <div class="exl-head">
          <div>
            <p class="exl-title">⚖️ Mô hình mô phỏng kịch bản do AI dựng (Scenario Simulator)</p>
            <p class="exl-sub">Thay vì nhận lời khuyên chung chung bằng chữ, lãnh đạo kéo thanh trượt để kiểm tra ngay điểm hòa vốn và thời gian hoàn vốn.</p>
          </div>
          <button type="button" class="btn sm" @click="area=1000;price=350000;occNow=75;discount=10;occNew=90;fitoutCost=0">Đặt lại mặc định</button>
        </div>
        <div class="exl-ctrl">
          <div><label>Diện tích xét kịch bản (m²)</label><input type="number" v-model.number="area" min="100" step="50"></div>
          <div><label>Đơn giá niêm yết (đ/m²/tháng)</label><input type="number" v-model.number="price" min="50000" step="10000"></div>
          <div><label>Chi phí nâng cấp / cải tạo (triệu đ, tùy chọn)</label><input type="number" v-model.number="fitoutCost" min="0" step="50"></div>
        </div>
        <div class="exl-ctrl">
          <div><label>Công suất hiện tại: <b>{{ occNow }}%</b></label><input type="range" v-model.number="occNow" min="30" max="100"></div>
          <div><label>Mức điều chỉnh giảm giá: <b>{{ discount }}%</b> ({{ fmtMoney(priceNew) }}/m²)</label><input type="range" v-model.number="discount" min="0" max="35"></div>
          <div><label>Công suất kỳ vọng: <b>{{ occNew }}%</b></label><input type="range" v-model.number="occNew" min="30" max="100"></div>
        </div>
        <div class="exl-grid">
          <div class="exl-kpi"><span>Doanh thu hiện tại / tháng</span><b>{{ fmtMoney(revNow) }}</b><small>{{ Math.round(area * occNow / 100) }} m²</small></div>
          <div class="exl-kpi brand"><span>Doanh thu kịch bản / tháng</span><b>{{ fmtMoney(revNew) }}</b><small>{{ Math.round(area * occNew / 100) }} m²</small></div>
          <div class="exl-kpi" :class="revDiff >= 0 ? 'ok' : 'bad'"><span>Chênh lệch / tháng</span><b>{{ (revDiff >= 0 ? '+' : '') + fmtMoney(revDiff) }}</b><small>{{ revDiff >= 0 ? 'Tăng doanh thu' : 'Giảm doanh thu' }}</small></div>
          <div class="exl-kpi"><span>Điểm hòa vốn công suất</span><b>{{ breakEvenOcc > 100 ? '> 100%' : breakEvenOcc.toFixed(2) + '%' }}</b><small>Mức tối thiểu để không hụt thu</small></div>
        </div>
        <div class="exl-note" :class="revDiff >= 0 ? 'ok' : 'warn'">
          <b>Kết quả mô phỏng:</b> Khi giảm giá <b>{{ discount }}%</b>, cần đạt tối thiểu <b>{{ breakEvenOcc.toFixed(2) }}%</b> công suất mới hòa vốn doanh thu.
          <span v-if="paybackMonths !== null"> Với mức đầu tư nâng cấp <b>{{ fitoutCost }} triệu đ</b>, thời gian hoàn vốn ước tính là <b>{{ paybackMonths.toFixed(1) }} tháng</b>.</span>
          <span v-else-if="fitoutCost > 0"> Chênh lệch doanh thu đang ≤ 0 nên kịch bản này không hoàn vốn được khoản đầu tư {{ fitoutCost }} triệu đ.</span>
          <i> (Lưu ý giả định: chưa tính thuế, hoa hồng môi giới và chi phí vận hành biến đổi.)</i>
        </div>
      </template>

      <!-- 4. VIBE CODING 2-IN-1 DEMO (Buổi 6) -->
      <template v-else-if="mode === 'miniapp'">
        <div class="exl-head">
          <div>
            <p class="exl-title">💻 Demo năng lực Vibe Coding – AI tạo công cụ từ mô tả bằng lời</p>
            <p class="exl-sub">Hai dạng sản phẩm phổ biến AI có thể viết mã trong vài phút (chạy hoàn toàn bằng quy tắc thuần, 0đ phí AI API lúc vận hành).</p>
          </div>
          <div class="exl-tabs">
            <button type="button" class="btn sm" :class="{on: vibeTab==='calc'}" @click="vibeTab='calc'">1. Công cụ tính báo giá nhanh</button>
            <button type="button" class="btn sm" :class="{on: vibeTab==='mvp'}" @click="vibeTab='mvp'">2. Bản mẫu Mini App theo dõi</button>
          </div>
        </div>

        <template v-if="vibeTab === 'calc'">
          <div class="exl-ctrl">
            <div><label>Diện tích thuê (m²)</label><input type="number" v-model.number="cArea" min="10" step="10"></div>
            <div><label>Đơn giá niêm yết (đ/m²)</label><input type="number" v-model.number="cRent" min="50000" step="10000"></div>
            <div><label>Phí dịch vụ (đ/m²)</label><input type="number" v-model.number="cService" min="0" step="5000"></div>
            <div><label>Ưu đãi giảm giá (%)</label><input type="number" v-model.number="cDiscount" min="0" max="40"></div>
            <div><label>Số tháng đặt cọc</label><input type="number" v-model.number="cDepositMonths" min="1" max="6"></div>
            <div><label>Miễn tiền thuê fit-out (ngày)</label><input type="number" v-model.number="cFreeDays" min="0" max="90" step="5"></div>
          </div>
          <div class="exl-grid">
            <div class="exl-kpi brand"><span>Tổng chi phí / tháng (có VAT)</span><b>{{ fmtMoney(calcMonthWithVat) }}</b><small>Trước VAT: {{ fmtMoney(calcMonthBeforeVat) }}</small></div>
            <div class="exl-kpi ok"><span>Tiền đặt cọc ban đầu</span><b>{{ fmtMoney(calcDeposit) }}</b><small>{{ cDepositMonths }} tháng gồm phí DV &amp; VAT</small></div>
            <div class="exl-kpi"><span>Giá thuê thực tế quy đổi (24T)</span><b>{{ fmtMoney(calcEffRent24) }}/m²</b><small>Đã tính {{ cFreeDays }} ngày miễn tiền thuê</small></div>
          </div>
          <button type="button" class="btn primary sm" @click="copyQuote">Sao chép tóm tắt báo giá gửi khách</button>
          <div v-if="copyMsg" class="exl-note ok">{{ copyMsg }}</div>
        </template>

        <template v-else>
          <div class="exl-ctrl" style="grid-template-columns: 2fr 1fr auto; align-items: end">
            <div><input type="text" v-model="appQ" placeholder="Tìm theo mã, đối tác hoặc tầng/phòng..."></div>
            <div>
              <select v-model="appStatus">
                <option value="">Tất cả trạng thái</option>
                <option>Đang hiệu lực</option>
                <option>Sắp hết hạn</option>
                <option>Chờ gia hạn</option>
              </select>
            </div>
            <div><button type="button" class="btn primary sm" @click="showAdd = !showAdd">{{ showAdd ? 'Đóng mẫu nhập' : '+ Thêm thử nghiệm' }}</button></div>
          </div>
          <form v-if="showAdd" @submit.prevent="addContract" class="exl-box" style="margin-bottom:12px">
            <div class="exl-ctrl">
              <div><label>Mã theo dõi</label><input type="text" v-model="form.ma" required></div>
              <div><label>Đối tác / Khách thuê</label><input type="text" v-model="form.khach" placeholder="VD: Công ty Mẫu Epsilon" required></div>
              <div><label>Vị trí</label><input type="text" v-model="form.phong" placeholder="VD: Tầng 7 – 702" required></div>
              <div><label>Diện tích (m²)</label><input type="number" v-model.number="form.dt" min="10" required></div>
              <div><label>Giá trị / tháng (triệu)</label><input type="number" v-model.number="form.tien" step="0.1" min="1" required></div>
              <div><label>Trạng thái</label><select v-model="form.tt"><option>Đang hiệu lực</option><option>Sắp hết hạn</option><option>Chờ gia hạn</option></select></div>
            </div>
            <button type="submit" class="btn primary sm">Lưu vào danh sách thử nghiệm</button>
          </form>
          <div class="tablewrap">
            <table>
              <thead><tr><th>Mã</th><th>Đối tác</th><th>Vị trí</th><th>Diện tích</th><th>Giá trị/tháng</th><th>Hạn</th><th>Trạng thái</th></tr></thead>
              <tbody>
                <tr v-for="c in filteredContracts" :key="c.ma">
                  <td><b>{{ c.ma }}</b></td><td>{{ c.khach }}</td><td>{{ c.phong }}</td><td>{{ c.dt }} m²</td>
                  <td>{{ fmtTrieu(c.tien) }}</td><td>{{ c.hetHan }}</td>
                  <td><span class="exl-pill" :class="pillCls(c.tt)">{{ c.tt }}</span></td>
                </tr>
                <tr v-if="!filteredContracts.length"><td colspan="7" class="muted" style="text-align:center">Không tìm thấy dòng phù hợp.</td></tr>
              </tbody>
            </table>
          </div>
          <div v-if="appMsg" class="exl-note ok">{{ appMsg }}</div>
          <div class="exl-note">Bản mẫu MVP này minh họa cách AI dựng giao diện tương tác từ mô tả tiếng Việt; khi cần lưu dữ liệu thật, chỉ cần nối thêm Google Apps Script + Sheets (hoặc Power Apps) kèm phân quyền nội bộ.</div>
        </template>
      </template>
      <div v-if="caption" class="exl-cap">{{ caption }}</div>
    </div>`,
  };

  window.ExecLab = ExecLab;
})();
