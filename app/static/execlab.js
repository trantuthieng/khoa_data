/* Mô hình tương tác cho khóa AI for Executives – Quản trị cho thuê văn phòng.
 * Component Vue <exec-lab :spec="..." :caption="...">:
 *   mode = 'bidlevel'  : So sánh báo giá 2 nhà thầu gói cải tạo Tầng 5 (Buổi 2)
 *   mode = 'dashboard' : Office Management Dashboard 4 tòa nhà An Phát Office (Buổi 3)
 *   mode = 'simulator' : Mô phỏng phương án giảm giá thuê & hoàn vốn cải tạo (Buổi 3)
 *   mode = 'miniapp'   : Office Manager Mini App tương tác (Buổi 6)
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
      .exl-kpi b { font-family: var(--font-display, inherit); font-size: 24px; font-weight: 600; letter-spacing: -0.28px; display: block; margin: 4px 0; line-height: 1.15; }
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
      .exl-col-val { font-size: 11.5px; color: var(--muted); font-weight: 600; }
      .exl-col-lb { font-size: 12px; color: var(--muted); }
      .exl-pill { display: inline-block; padding: 3px 10px; border-radius: 9999px; font-size: 12px; font-weight: 600; }
      .exl-pill.ok { background: var(--ok-soft); color: var(--ok); }
      .exl-pill.warn { background: var(--warn-soft); color: var(--accent); }
      .exl-pill.bad { background: var(--bad-soft); color: var(--bad); }
      .exl-tabs { display: flex; gap: 6px; flex-wrap: wrap; }
      .exl-tabs .btn.sm { border-radius: 9999px; }
      .exl-cap { font-size: 13px; color: var(--muted); margin-top: 10px; text-align: center; }
    `;
    document.head.appendChild(st);
  }

  function fmtMoney(n) {
    return Math.round(n).toLocaleString('vi-VN') + ' đ';
  }
  function fmtTrieu(n) {
    return n.toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 2 }) + ' triệu';
  }

  const ExecLab = {
    name: 'ExecLab',
    props: { spec: Object, caption: String },
    data() {
      return {
        // Bid Leveling (Buổi 2)
        chkMath: false,
        chkVat: false,
        chkOmit: false,
        chkHsmt: false,
        // Dashboard (Buổi 3)
        bld: 'all',
        // Simulator (Buổi 3)
        area: 1000,
        price: 350000,
        occNow: 75,
        discount: 10,
        occNew: 90,
        fitoutCost: 0,
        // Mini App (Buổi 6)
        appTab: 'list',
        appQ: '',
        appStatus: '',
        contracts: [
          { ma: 'HD001', khach: 'ABC Technology', phong: 'A-501', dt: 120, tien: 42, hetHan: '20/12/2026', tt: 'Sắp hết hạn' },
          { ma: 'HD002', khach: 'Minh Anh Group', phong: 'B-302', dt: 85, tien: 29.75, hetHan: '30/06/2027', tt: 'Đang thuê' },
          { ma: 'HD003', khach: 'Nova Solutions', phong: 'A-801', dt: 150, tien: 52.5, hetHan: '15/03/2027', tt: 'Quá hạn TT' },
          { ma: 'HD004', khach: 'Global Trading', phong: 'C-201', dt: 60, tien: 21, hetHan: '30/12/2026', tt: 'Sắp hết hạn' },
        ],
        form: { ma: 'HD005', khach: '', phong: '', dt: 100, tien: 35, hetHan: '31/12/2027', tt: 'Đang thuê' },
        appMsg: '',
      };
    },
    computed: {
      mode() { return (this.spec && this.spec.mode) || 'dashboard'; },
      // --- Bid Leveling computed ---
      mqTotal() {
        let base = 555.8;
        if (this.chkMath) base -= 10.0; // sửa lỗi dòng 4: 260 x 420k = 109,2tr thay vì 119,2tr
        let total = this.chkVat ? base * 1.1 : base;
        if (this.chkOmit) total += 15.0; // vận chuyển phế thải tạm tính
        return total;
      },
      htTotal() {
        let total = 462.0; // đã gồm VAT 10%
        if (this.chkOmit) {
          // thiếu trần thạch cao 78tr + VAT = 85,8tr; thiếu hồ sơ nghiệm thu PCCC 35tr + VAT = 38,5tr
          total += this.chkVat ? (85.8 + 38.5) : (78.0 + 35.0);
        }
        return total;
      },
      // --- Dashboard computed ---
      buildings() {
        return [
          { id: 'A', name: 'Tòa nhà A', occ: 95, rev: 850, debt: 25, exp: 2, trend: [780, 790, 810, 820, 830, 850],
            insight: 'Tòa nhà A đạt tỷ lệ lấp đầy cao nhất (95%), công nợ thấp (25 triệu). Có thể cân nhắc giữ hoặc điều chỉnh nhẹ giá thuê khi tái ký.' },
          { id: 'B', name: 'Tòa nhà B', occ: 82, rev: 590, debt: 45, exp: 3, trend: [520, 535, 545, 550, 558, 590],
            insight: 'Tòa nhà B tăng trưởng ổn định (+5,7% so với T10), nhưng còn 360 m² trống và 45 triệu công nợ cần kế toán theo sát.' },
          { id: 'C', name: 'Tòa nhà C', occ: 74, rev: 360, debt: 85, exp: 5, trend: [310, 320, 325, 335, 344, 360],
            insight: 'Điểm nóng cần ưu tiên: Tòa nhà C lấp đầy thấp nhất (74%), chiếm 46% tổng công nợ quá hạn (85/185 tr) và 5 hợp đồng sắp hết hạn. Cần phân tích gói cải tạo Tầng 5 và chính sách giá trước khi giảm giá đại trà.' },
          { id: 'D', name: 'Tòa nhà D', occ: 90, rev: 680, debt: 30, exp: 2, trend: [570, 595, 615, 630, 560, 680],
            insight: 'Tòa nhà D phục hồi mạnh trong tháng 11 (90% lấp đầy, doanh thu 680 triệu). Duy trì chất lượng dịch vụ để giữ tỷ lệ gia hạn.' },
        ];
      },
      curBld() {
        if (this.bld === 'all') {
          return {
            name: 'Toàn hệ thống An Phát Office (4 tòa nhà)',
            revLabel: '2,48 tỷ',
            revSub: '+8,2% so với tháng trước',
            occ: 86.4,
            occSub: '+2,1 điểm phần trăm',
            debt: 185,
            exp: 12,
            trend: [2180, 2240, 2295, 2335, 2292, 2480],
            insight: 'Tòa nhà C có tỷ lệ lấp đầy thấp hơn rõ rệt (74%) và công nợ quá hạn cao nhất (85 triệu). Nên bấm chọn từng tòa nhà bên dưới để đối chiếu trước khi quyết định giảm giá thuê.',
          };
        }
        const b = this.buildings.find(x => x.id === this.bld);
        return {
          name: b.name + ' – Tháng 11/2026',
          revLabel: b.rev + ' triệu',
          revSub: 'Doanh thu thuê + phí dịch vụ',
          occ: b.occ,
          occSub: 'Tỷ lệ lấp đầy hiện tại',
          debt: b.debt,
          exp: b.exp,
          trend: b.trend,
          insight: b.insight,
        };
      },
      trendMax() { return Math.max(...this.curBld.trend, 1); },
      // --- Simulator computed ---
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
      // --- Mini App computed ---
      filteredContracts() {
        const q = this.appQ.trim().toLowerCase();
        return this.contracts.filter(c =>
          (!this.appStatus || c.tt === this.appStatus) &&
          (!q || c.khach.toLowerCase().includes(q) || c.ma.toLowerCase().includes(q) || c.phong.toLowerCase().includes(q))
        );
      },
      appExpCount() { return this.contracts.filter(c => c.tt === 'Sắp hết hạn').length; },
      appLateCount() { return this.contracts.filter(c => c.tt === 'Quá hạn TT').length; },
      appTotalRev() { return this.contracts.reduce((s, c) => s + Number(c.tien || 0), 0); },
    },
    methods: {
      fmtMoney,
      fmtTrieu,
      pillCls(tt) {
        if (tt === 'Đang thuê') return 'ok';
        if (tt === 'Sắp hết hạn') return 'warn';
        return 'bad';
      },
      addContract() {
        if (!this.form.ma.trim() || !this.form.khach.trim()) return;
        this.contracts.unshift({
          ma: this.form.ma.trim().toUpperCase(),
          khach: this.form.khach.trim(),
          phong: this.form.phong.trim() || 'C-502',
          dt: Number(this.form.dt) || 0,
          tien: Number(this.form.tien) || 0,
          hetHan: this.form.hetHan.trim() || '31/12/2027',
          tt: this.form.tt,
        });
        const nextNo = String(this.contracts.length + 1).padStart(3, '0');
        this.form = { ma: 'HD' + nextNo, khach: '', phong: '', dt: 100, tien: 35, hetHan: '31/12/2027', tt: 'Đang thuê' };
        this.appMsg = 'Đã thêm hợp đồng vào phiên thử nghiệm.';
        this.appTab = 'list';
      },
    },
    template: `
    <div class="exl">
      <!-- 1. BID LEVELING (Buổi 2) -->
      <template v-if="mode === 'bidlevel'">
        <div class="exl-head">
          <div>
            <p class="exl-title">⚖️ Mô phỏng So sánh chéo Báo giá (Bid Leveling) – Gói cải tạo Tầng 5 Tòa C</p>
            <p class="exl-sub">Bật lần lượt từng lớp kiểm soát AI + Excel để xem chi phí thật thay đổi thế nào so với con số ghi trên giấy.</p>
          </div>
          <button type="button" class="btn sm" @click="chkMath = chkVat = chkOmit = chkHsmt = !(chkMath && chkVat && chkOmit && chkHsmt)">
            {{ chkMath && chkVat && chkOmit && chkHsmt ? 'Đặt lại ban đầu' : 'Bật cả 4 lớp kiểm soát' }}
          </button>
        </div>
        <div class="exl-checks">
          <label class="exl-chk" :class="{on: chkMath}"><input type="checkbox" v-model="chkMath"><span><b>Lớp 1 – Kiểm tra số học trên Excel:</b> Phát hiện Minh Quân nhân sai dòng #4 (260 m² × 420.000 = 109,2 tr, ghi nhầm 119,2 tr → trừ 10 tr).</span></label>
          <label class="exl-chk" :class="{on: chkVat}"><input type="checkbox" v-model="chkVat"><span><b>Lớp 2 – Quy đổi cùng mặt bằng thuế VAT 10%:</b> Minh Quân báo giá chưa VAT (+54,58 tr sau sửa lỗi), trong khi Hưng Thịnh đã gồm VAT.</span></label>
          <label class="exl-chk" :class="{on: chkOmit}"><input type="checkbox" v-model="chkOmit"><span><b>Lớp 3 – Bù hạng mục bỏ sót & ngoại lệ phát sinh:</b> Minh Quân chưa gồm vận chuyển phế thải (+15 tr); Hưng Thịnh bỏ sót Trần thạch cao 300 m² & Hồ sơ nghiệm thu PCCC (+113 tr trước VAT / +124,3 tr sau VAT).</span></label>
          <label class="exl-chk" :class="{on: chkHsmt}"><input type="checkbox" v-model="chkHsmt"><span><b>Lớp 4 – Đối chiếu điều kiện tiên quyết HSMT:</b> Kiểm tra Tiến độ (≤ 30 ngày), Bảo hành (≥ 12 tháng), Bảo lãnh 5% và quy cách hãng vật tư.</span></label>
        </div>
        <div class="exl-two">
          <div class="exl-box">
            <div style="display:flex;justify-content:space-between;align-items:center">
              <b>Nhà thầu A – Minh Quân</b>
              <span class="exl-pill ok" v-if="chkHsmt">Đạt tiêu chí HSMT</span>
              <span class="exl-pill warn" v-else>Báo giá gốc: 555,8 tr (chưa VAT)</span>
            </div>
            <div style="font-size:24px;font-weight:700;margin:8px 0;color:var(--brand)">{{ fmtTrieu(mqTotal) }}</div>
            <div style="font-size:13px;color:var(--muted)">
              • Đủ 8/8 hạng mục HSMT · Ghi rõ hãng Vĩnh Tường, Philips, Cadivi, Tyco.<br>
              • Tiến độ 28 ngày · Bảo hành 12 tháng · Có bảo lãnh 5%.<br>
              <span v-if="chkOmit">• <b>Cần đàm phán chốt trọn gói:</b> vận chuyển phế thải + phụ phí làm ngoài giờ (HSMT cấm khoan cắt ban ngày).</span>
            </div>
          </div>
          <div class="exl-box">
            <div style="display:flex;justify-content:space-between;align-items:center">
              <b>Nhà thầu B – Hưng Thịnh</b>
              <span class="exl-pill bad" v-if="chkHsmt">Không đạt HSMT</span>
              <span class="exl-pill ok" v-else>Báo giá gốc: 462,0 tr (đã VAT)</span>
            </div>
            <div style="font-size:24px;font-weight:700;margin:8px 0" :style="{color: chkOmit ? 'var(--bad)' : 'var(--ok)'}">{{ fmtTrieu(htTotal) }}</div>
            <div style="font-size:13px;color:var(--muted)">
              • Chỉ có 7/8 hạng mục · Đơn giá miệng gió điều hòa cao hơn Minh Quân +31,4%.<br>
              <span v-if="chkOmit">• <b>Bẫy phát sinh lớn:</b> thiếu Trần thạch cao 300 m² & Hồ sơ nghiệm thu PCCC → chi phí thực nhảy vọt lên {{ fmtTrieu(htTotal) }}!</span>
              <span v-if="chkHsmt"><br>• <b>Trượt HSMT:</b> tiến độ 35/30 ngày, bảo hành 6/12 tháng, đòi tạm ứng 50%, không bảo lãnh, thiếu hãng vật tư.</span>
            </div>
          </div>
        </div>
        <div class="exl-note" :class="chkOmit && chkHsmt ? 'ok' : 'warn'">
          <template v-if="chkMath && chkVat && chkOmit && chkHsmt">
            <b>Kết luận sau Bid Leveling:</b> Hưng Thịnh chỉ "rẻ ảo" trên giấy do bỏ sót trần thạch cao và nghiệm thu PCCC (thực tế ~586,3 tr và trượt 4 điều kiện HSMT). Phương án an toàn là chọn <b>Minh Quân</b> đàm phán trước: trừ 10 tr lỗi nhân dòng và yêu cầu chốt trọn gói phế thải + làm ngoài giờ quanh mốc 590–600 triệu sau VAT.
          </template>
          <template v-else>
            <b>Cảnh báo:</b> Nếu chỉ nhìn con số tổng cuối trang (462 tr vs 555,8 tr), Giám đốc rất dễ chọn nhầm nhà thầu rẻ bề nổi. Hãy bật đủ 4 lớp kiểm soát ở trên để thấy chi phí quy đổi thực tế.
          </template>
        </div>
      </template>

      <!-- 2. DASHBOARD (Buổi 3) -->
      <template v-else-if="mode === 'dashboard'">
        <div class="exl-head">
          <div>
            <p class="exl-title">📊 Office Management Dashboard – {{ curBld.name }}</p>
            <p class="exl-sub">Chọn từng tòa nhà để xem biến động doanh thu 6 tháng, công nợ quá hạn và nhận định gợi ý của AI.</p>
          </div>
          <div class="exl-tabs">
            <button type="button" class="btn sm" :class="{on: bld==='all'}" @click="bld='all'">Tất cả</button>
            <button v-for="b in buildings" :key="b.id" type="button" class="btn sm" :class="{on: bld===b.id}" @click="bld=b.id">{{ b.name }}</button>
          </div>
        </div>
        <div class="exl-grid">
          <div class="exl-kpi brand"><span>Tổng doanh thu T11</span><b>{{ curBld.revLabel }}</b><small>{{ curBld.revSub }}</small></div>
          <div class="exl-kpi" :class="curBld.occ < 80 ? 'bad' : 'ok'"><span>Tỷ lệ lấp đầy</span><b>{{ curBld.occ }}%</b><small>{{ curBld.occSub }}</small></div>
          <div class="exl-kpi bad"><span>Công nợ quá hạn</span><b>{{ curBld.debt }} triệu</b><small>Cần kiểm soát</small></div>
          <div class="exl-kpi"><span>HĐ sắp hết hạn</span><b>{{ curBld.exp }}</b><small>Trong vòng 30 ngày</small></div>
        </div>
        <div class="exl-two">
          <div class="exl-box">
            <b style="font-size:14px">Doanh thu 6 tháng (triệu đ)</b>
            <div class="exl-chart">
              <div class="exl-col" v-for="(v, idx) in curBld.trend" :key="idx">
                <span class="exl-col-val">{{ v }}</span>
                <div class="exl-col-bar" :style="{height: Math.max(16, Math.round(v / trendMax * 82)) + 'px'}"></div>
                <span class="exl-col-lb">T{{ idx + 6 }}</span>
              </div>
            </div>
          </div>
          <div class="exl-box">
            <b style="font-size:14px">Tỷ lệ lấp đầy theo tòa nhà (T11/2026)</b>
            <div class="exl-bar-row" v-for="b in buildings" :key="b.id" @click="bld = bld === b.id ? 'all' : b.id" style="cursor:pointer">
              <span style="width:76px;font-weight:600">{{ b.name }}</span>
              <div class="exl-bar-track"><div class="exl-bar-fill" :class="b.occ < 80 ? 'bad' : (b.occ < 88 ? 'warn' : 'ok')" :style="{width: b.occ + '%'}"></div></div>
              <span style="width:40px;text-align:right;font-weight:700">{{ b.occ }}%</span>
            </div>
          </div>
        </div>
        <div class="exl-note"><b>💡 Nhận định của AI:</b> {{ curBld.insight }}</div>
      </template>

      <!-- 3. SIMULATOR (Buổi 3) -->
      <template v-else-if="mode === 'simulator'">
        <div class="exl-head">
          <div>
            <p class="exl-title">🎛️ Mô phỏng Phương án Giảm giá thuê & Hoàn vốn cải tạo</p>
            <p class="exl-sub">Điều chỉnh thông số để kiểm tra ngay điểm hòa vốn doanh thu và tác động tài chính trước khi ra quyết định.</p>
          </div>
          <button type="button" class="btn sm" @click="area=1000;price=350000;occNow=75;discount=10;occNew=90;fitoutCost=0">Đặt lại mặc định</button>
        </div>
        <div class="exl-ctrl">
          <div><label>Tổng diện tích (m²)</label><input type="number" v-model.number="area" min="100" step="50"></div>
          <div><label>Đơn giá thuê hiện tại (đ/m²/tháng)</label><input type="number" v-model.number="price" min="50000" step="10000"></div>
          <div><label>Chi phí cải tạo / fit-out (triệu đ, tùy chọn)</label><input type="number" v-model.number="fitoutCost" min="0" step="50"></div>
        </div>
        <div class="exl-ctrl">
          <div><label>Tỷ lệ lấp đầy hiện tại: <b>{{ occNow }}%</b></label><input type="range" v-model.number="occNow" min="30" max="100"></div>
          <div><label>Mức giảm giá dự kiến: <b>{{ discount }}%</b> ({{ fmtMoney(priceNew) }}/m²)</label><input type="range" v-model.number="discount" min="0" max="35"></div>
          <div><label>Tỷ lệ lấp đầy kỳ vọng: <b>{{ occNew }}%</b></label><input type="range" v-model.number="occNew" min="30" max="100"></div>
        </div>
        <div class="exl-grid">
          <div class="exl-kpi"><span>Doanh thu hiện tại / tháng</span><b>{{ fmtMoney(revNow) }}</b><small>{{ Math.round(area * occNow / 100) }} m² đang thuê</small></div>
          <div class="exl-kpi brand"><span>Doanh thu sau giảm giá / tháng</span><b>{{ fmtMoney(revNew) }}</b><small>{{ Math.round(area * occNew / 100) }} m² kỳ vọng</small></div>
          <div class="exl-kpi" :class="revDiff >= 0 ? 'ok' : 'bad'"><span>Chênh lệch doanh thu / tháng</span><b>{{ (revDiff >= 0 ? '+' : '') + fmtMoney(revDiff) }}</b><small>{{ revDiff >= 0 ? 'Có lợi về doanh thu' : 'Giảm doanh thu' }}</small></div>
          <div class="exl-kpi"><span>Điểm hòa vốn lấp đầy</span><b>{{ breakEvenOcc > 100 ? '> 100%' : breakEvenOcc.toFixed(2) + '%' }}</b><small>Tối thiểu để không hụt thu</small></div>
        </div>
        <div class="exl-note" :class="revDiff >= 0 ? 'ok' : 'warn'">
          <b>Phân tích nhanh:</b> Với mức giảm <b>{{ discount }}%</b>, bạn phải kéo tỷ lệ lấp đầy lên ít nhất <b>{{ breakEvenOcc.toFixed(2) }}%</b> mới giữ nguyên doanh thu.
          <span v-if="paybackMonths !== null"> Nếu đầu tư thêm <b>{{ fitoutCost }} triệu đ</b> cải tạo, thời gian hoàn vốn ước tính theo doanh thu tăng thêm là <b>{{ paybackMonths.toFixed(1) }} tháng</b>.</span>
          <span v-else-if="fitoutCost > 0"> Chênh lệch doanh thu đang ≤ 0 nên không thể hoàn vốn gói cải tạo {{ fitoutCost }} triệu đ ở kịch bản này.</span>
          <i> (Lưu ý: chưa trừ chi phí vận hành biến đổi, thuế và miễn tiền thuê fit-out.)</i>
        </div>
      </template>

      <!-- 4. MINI APP (Buổi 6) -->
      <template v-else-if="mode === 'miniapp'">
        <div class="exl-head">
          <div>
            <p class="exl-title">🏢 Office Manager – Mô hình tương tác ứng dụng cuối khóa</p>
            <p class="exl-sub">Thử tìm kiếm, lọc trạng thái và thêm hợp đồng mới để hình dung sản phẩm học viên dựng trên Google Apps Script.</p>
          </div>
          <div class="exl-tabs">
            <button type="button" class="btn sm" :class="{on: appTab==='list'}" @click="appTab='list'">Hợp đồng ({{ contracts.length }})</button>
            <button type="button" class="btn sm" :class="{on: appTab==='overview'}" @click="appTab='overview'">Tổng quan</button>
            <button type="button" class="btn sm primary" :class="{on: appTab==='add'}" @click="appTab='add'">+ Thêm mới</button>
          </div>
        </div>
        <div v-if="appTab === 'overview'" class="exl-grid">
          <div class="exl-kpi brand"><span>Tổng hợp đồng</span><b>{{ contracts.length }}</b><small>Đang quản lý</small></div>
          <div class="exl-kpi"><span>Sắp hết hạn</span><b>{{ appExpCount }}</b><small>Cần liên hệ gia hạn</small></div>
          <div class="exl-kpi bad"><span>Quá hạn thanh toán</span><b>{{ appLateCount }}</b><small>Cần kế toán xử lý</small></div>
          <div class="exl-kpi ok"><span>Tổng tiền thuê / tháng</span><b>{{ fmtTrieu(appTotalRev) }}</b><small>Theo danh sách hiện tại</small></div>
        </div>
        <template v-else-if="appTab === 'list'">
          <div class="exl-ctrl" style="grid-template-columns: 2fr 1fr">
            <div><input type="text" v-model="appQ" placeholder="Tìm theo tên khách thuê, mã HĐ hoặc phòng..."></div>
            <div>
              <select v-model="appStatus">
                <option value="">Tất cả trạng thái</option>
                <option>Đang thuê</option>
                <option>Sắp hết hạn</option>
                <option>Quá hạn TT</option>
              </select>
            </div>
          </div>
          <div class="tablewrap">
            <table>
              <thead><tr><th>Mã HĐ</th><th>Khách thuê</th><th>Phòng</th><th>Diện tích</th><th>Tiền thuê/tháng</th><th>Hết hạn</th><th>Trạng thái</th></tr></thead>
              <tbody>
                <tr v-for="c in filteredContracts" :key="c.ma">
                  <td><b>{{ c.ma }}</b></td><td>{{ c.khach }}</td><td>{{ c.phong }}</td><td>{{ c.dt }} m²</td>
                  <td>{{ fmtTrieu(c.tien) }}</td><td>{{ c.hetHan }}</td>
                  <td><span class="exl-pill" :class="pillCls(c.tt)">{{ c.tt }}</span></td>
                </tr>
                <tr v-if="!filteredContracts.length"><td colspan="7" class="muted" style="text-align:center">Không tìm thấy hợp đồng phù hợp.</td></tr>
              </tbody>
            </table>
          </div>
          <p v-if="appMsg" class="muted" style="font-size:13px;margin:8px 0 0">{{ appMsg }}</p>
        </template>
        <form v-else @submit.prevent="addContract" class="exl-box">
          <div class="exl-ctrl">
            <div><label>Mã hợp đồng</label><input type="text" v-model="form.ma" required></div>
            <div><label>Tên khách thuê</label><input type="text" v-model="form.khach" placeholder="VD: Công ty TNHH Sao Việt" required></div>
            <div><label>Phòng</label><input type="text" v-model="form.phong" placeholder="VD: C-501" required></div>
            <div><label>Diện tích (m²)</label><input type="number" v-model.number="form.dt" min="10" required></div>
            <div><label>Tiền thuê (triệu đ/tháng)</label><input type="number" v-model.number="form.tien" step="0.1" min="1" required></div>
            <div><label>Ngày hết hạn</label><input type="text" v-model="form.hetHan" placeholder="31/12/2027" required></div>
            <div>
              <label>Trạng thái</label>
              <select v-model="form.tt"><option>Đang thuê</option><option>Sắp hết hạn</option><option>Quá hạn TT</option></select>
            </div>
          </div>
          <button type="submit" class="btn primary sm">Lưu hợp đồng thử nghiệm</button>
        </form>
        <div class="exl-note">Phiên bản minh họa chạy ngay trên trình duyệt với dữ liệu giả lập (chỉ lưu trong phiên xem). Trong Buổi 6, học viên sẽ nối giao diện này với Google Sheets thông qua Google Apps Script để lưu dữ liệu thật.</div>
      </template>
      <div v-if="caption" class="exl-cap">{{ caption }}</div>
    </div>`,
  };

  window.ExecLab = ExecLab;
})();
