// Chup anh man hinh cho bao cao/slide (KAN-30). Can puppeteer-core + Chrome,
// app dang chay o localhost:5173 va da co du lieu mau.
// Chay: node chup_anh.js   (PUPPETEER_DIR = thu muc node_modules neu puppeteer-core cai o cho khac)
const path = require('path')
const puppeteer = require(process.env.PUPPETEER_DIR ? path.join(process.env.PUPPETEER_DIR, 'puppeteer-core') : 'puppeteer-core')

const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe'
const ANH = path.join(__dirname, 'anh')
const KHUNG = { width: 1366, height: 768, deviceScaleFactor: 1.5 }
const cho = (ms) => new Promise((r) => setTimeout(r, ms))

async function chay(b) {
  const p = await b.newPage()
  await p.setViewport(KHUNG)
  // May chup khong co khoa VNPay: chi bat lua chon VNPay tren giao dien, khong tao giao dich nao.
  await p.setRequestInterception(true)
  p.on('request', (r) => {
    if (r.url().endsWith('/api/vnpay/cau-hinh')) r.respond({ contentType: 'application/json', body: '{"daCauHinh":true}' })
    else r.continue()
  })

  const chup = async (ten) => {
    await p.screenshot({ path: path.join(ANH, ten), type: 'jpeg', quality: 88 })
    console.log('ok', ten)
  }
  const bam = async (goc, mau) => {
    const ok = await p.evaluate((g, s) => {
      const ds = [...document.querySelectorAll(g + ' button, ' + g + ' a')]
      const e = ds.find((x) => new RegExp(s).test(x.textContent.trim()))
      if (e) e.click()
      return Boolean(e)
    }, goc, mau)
    if (!ok) throw new Error('khong thay nut ' + mau)
    await cho(1500)
  }
  const boFocus = () => p.evaluate(() => document.activeElement.blur())
  const trang = async (t) => {
    await bam('.thanh-ben__trong', '^' + t + '$')
    await boFocus()
  }

  await p.goto('http://localhost:5173', { waitUntil: 'networkidle0' })
  await cho(1200)
  await boFocus()
  await chup('01_dang_nhap.jpg')
  const o = await p.$$('form input')
  await o[0].type('quanly')
  await o[1].type('123456')
  await p.click('form button[type=submit]')
  await cho(3500)
  await chup('16_tong_quan.jpg')

  await trang('Sơ đồ bàn')
  await chup('02_so_do_ban.jpg')
  await bam('.luoi-ban', '^Bàn 1(?!0)')
  await chup('03_goi_mon.jpg')
  await bam('.luoi-ban', '^Bàn 5')
  await bam('.bang-goi-mon', '^Thanh toán')
  await chup('06_thanh_toan.jpg')
  await p.select('#thanh-toan-hinh-thuc', 'VNPAY')
  await cho(600)
  await chup('15_vnpay_chon.jpg')
  await bam('[role=dialog]', '^Hủy')

  await trang('Bếp')
  await chup('04_bep.jpg')
  await trang('Báo cáo')
  await cho(1500)
  await chup('05_bao_cao.jpg')
  await trang('Quản lý bàn')
  await chup('07_quan_ly_ban.jpg')
  await trang('Thực đơn')
  await chup('08_thuc_don.jpg')
  await trang('Nhân viên')
  await chup('09_nhan_vien.jpg')

  await trang('Sơ đồ bàn')
  await p.$eval('.nut-chat', (e) => e.click())
  await cho(600)
  for (const c of ['còn bàn trống không', 'giá phở bò', 'doanh thu hôm nay']) {
    // Chrome headless lam mat phim go sau khi dang nhap, nen dat gia tri truc tiep roi bam Gui.
    await p.$eval('.khung-chat [aria-label="Câu hỏi"]', (e, v) => {
      Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(e, v)
      e.dispatchEvent(new Event('input', { bubbles: true }))
    }, c)
    await cho(200)
    await p.$eval('.o-nhap-chat [type=submit]', (e) => e.click())
    await cho(1500)
  }
  await chup('10_chatbot.jpg')

  const g = await b.newPage()
  await g.setViewport(KHUNG)
  await g.goto('https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang/pulls?q=is%3Apr+is%3Amerged', { waitUntil: 'networkidle2' })
  await g.screenshot({ path: path.join(ANH, '11_github_pr.jpg'), type: 'jpeg', quality: 88 })
  console.log('ok 11_github_pr.jpg')
}

puppeteer
  .launch({ executablePath: CHROME, headless: 'new', args: ['--lang=vi', '--hide-scrollbars'] })
  .then((b) => chay(b).finally(() => b.close()))
  .catch((e) => {
    console.error('LOI', e.message)
    process.exitCode = 1
  })
