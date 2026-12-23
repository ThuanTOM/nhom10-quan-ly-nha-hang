import { useCallback, useEffect, useState } from 'react'
import { ExclamationCircleFilled, ReadOutlined, ReloadOutlined, SearchOutlined } from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import GlidePillTabs from '../components/microkit/GlidePillTabs.jsx'
import { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import SquishToggleSwitch from '../components/microkit/SquishToggleSwitch.jsx'
import { useToast } from '../components/microkit/toastContext.js'

const MON_TRONG = { tenMon: '', donGia: '', conBan: true }
const BO_LOC = ['tat-ca', 'dang-ban', 'ngung-ban']

// KAN-18: Quan ly them/sua/ngung ban mon an.
export default function ThucDon() {
  const toast = useToast()
  const [ds, setDs] = useState([])
  const [form, setForm] = useState(MON_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [timKiem, setTimKiem] = useState('')
  const [boLoc, setBoLoc] = useState('tat-ca')
  const [dangTai, setDangTai] = useState(true)
  const [loiTai, setLoiTai] = useState('')
  const [dangLuu, setDangLuu] = useState(false)
  const [dangTrangThai, setDangTrangThai] = useState(null)
  const [dangXoa, setDangXoa] = useState(null)

  const taiLai = useCallback(async () => {
    const duLieu = await goiApi('/mon-an/tat-ca')
    setDs(duLieu)
    setLoiTai('')
  }, [])

  useEffect(() => {
    let huy = false
    taiLai()
      .catch((e) => {
        if (!huy) setLoiTai(e.message)
      })
      .finally(() => {
        if (!huy) setDangTai(false)
      })
    return () => {
      huy = true
    }
  }, [taiLai])

  async function thuLai() {
    setDangTai(true)
    try {
      await taiLai()
    } catch (e) {
      setLoiTai(e.message)
    } finally {
      setDangTai(false)
    }
  }

  async function chay(hanhDong, thanhCong) {
    try {
      const kq = await hanhDong()
      await taiLai()
      toast.thanhCong(typeof thanhCong === 'function' ? thanhCong(kq) : thanhCong)
      return true
    } catch (e) {
      toast.baoLoi(e.message)
      return false
    }
  }

  async function luu(e) {
    e.preventDefault()
    const body = { tenMon: form.tenMon, donGia: form.donGia === '' ? null : Number(form.donGia), conBan: form.conBan }
    setDangLuu(true)
    const ok = dangSua
      ? await chay(() => goiApi(`/mon-an/${dangSua}`, { method: 'PUT', body }), 'Đã cập nhật món')
      : await chay(() => goiApi('/mon-an', { method: 'POST', body }), 'Đã thêm món')
    setDangLuu(false)
    if (ok) huySua()
  }

  function batDauSua(m) {
    setDangSua(m.maMon)
    setForm({ tenMon: m.tenMon, donGia: String(m.donGia), conBan: m.conBan })
  }

  function huySua() {
    setDangSua(null)
    setForm(MON_TRONG)
  }

  async function doiTrangThai(m) {
    setDangTrangThai(m.maMon)
    await chay(
      () => goiApi(`/mon-an/${m.maMon}`, { method: 'PUT', body: { ...m, conBan: !m.conBan } }),
      m.conBan ? `${m.tenMon}: ngừng bán` : `${m.tenMon}: bán lại`,
    )
    setDangTrangThai(null)
  }

  async function xoa(m) {
    if (!window.confirm(`Xóa món ${m.tenMon}?`)) return
    setDangXoa(m.maMon)
    await chay(() => goiApi(`/mon-an/${m.maMon}`, { method: 'DELETE' }), (kq) => kq.thongBao)
    setDangXoa(null)
  }

  const soDangBan = ds.filter((m) => m.conBan).length
  const soNgungBan = ds.length - soDangBan
  const tuyChonLoc = BO_LOC.map((k) => ({
    key: k,
    label: k === 'tat-ca' ? 'Tất cả' : k === 'dang-ban' ? 'Đang bán' : 'Ngừng bán',
    count: k === 'tat-ca' ? ds.length : k === 'dang-ban' ? soDangBan : soNgungBan,
  }))

  const tu = timKiem.trim().toLowerCase()
  const hienThi = ds.filter((m) => {
    if (boLoc === 'dang-ban' && !m.conBan) return false
    if (boLoc === 'ngung-ban' && m.conBan) return false
    return !tu || m.tenMon.toLowerCase().includes(tu)
  })

  if (dangTai) {
    return (
      <div className="the sk-the" aria-hidden="true">
        <SkeletonBlock width="35%" height={24} />
        <SkeletonBlock width="100%" height={44} />
        {[0, 1, 2, 3].map((i) => (
          <SkeletonBlock key={i} width="100%" height={40} />
        ))}
      </div>
    )
  }

  if (loiTai && ds.length === 0) {
    return (
      <div className="the the--dinh trang-thai-loi" role="alert">
        <ExclamationCircleFilled aria-hidden="true" style={{ fontSize: 28, color: 'var(--q-red)' }} />
        <h2>Không tải được thực đơn</h2>
        <p className="thong-bao-loi">{loiTai}</p>
        <button type="button" className="nut nut-phu" onClick={thuLai}>
          <ReloadOutlined aria-hidden="true" /> Thử lại
        </button>
      </div>
    )
  }

  return (
    <div className="thuc-don">
      <section className="the" aria-labelledby="mon-form-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="mon-form-tieu-de">{dangSua ? 'Sửa món' : 'Thêm món'}</h2>
            <p className="mo-ta">{dangSua ? `Đang sửa món #${dangSua}` : 'Khai báo món mới cho thực đơn'}</p>
          </div>
          <span className="chi-so__icon" aria-hidden="true"><ReadOutlined /></span>
        </div>
        <form className="hang-cong-cu" onSubmit={luu}>
          <label htmlFor="mon-ten">
            Tên món
            <input
              id="mon-ten"
              placeholder="VD: Phở bò"
              value={form.tenMon}
              maxLength={100}
              onChange={(e) => setForm({ ...form, tenMon: e.target.value })}
              required
            />
          </label>
          <label htmlFor="mon-gia" className="o-vua">
            Đơn giá (đồng)
            <input
              id="mon-gia"
              type="number"
              min="1000"
              step="1000"
              placeholder="50000"
              value={form.donGia}
              onChange={(e) => setForm({ ...form, donGia: e.target.value })}
              required
            />
          </label>
          <div className="truong-toggle">
            <span className="truong-toggle__nhan" id="mon-con-ban-nhan">Trạng thái bán</span>
            <div className="truong-toggle__than">
              <SquishToggleSwitch
                id="mon-con-ban"
                checked={form.conBan}
                onChange={(v) => setForm({ ...form, conBan: v })}
                ariaLabel="Đang bán"
              />
              <span className="mo-ta" style={{ marginLeft: 8 }}>
                {form.conBan ? 'Đang bán' : 'Ngừng bán'}
              </span>
            </div>
          </div>
          <CompleteButton
            type="submit"
            variant="chinh"
            loading={dangLuu}
            loadingText={dangSua ? 'Đang lưu...' : 'Đang thêm...'}
          >
            {dangSua ? 'Lưu' : 'Thêm món'}
          </CompleteButton>
          {dangSua && (
            <button type="button" className="nut nut-phu" onClick={huySua} disabled={dangLuu}>
              Hủy
            </button>
          )}
        </form>
      </section>

      <section className="the" aria-labelledby="mon-ds-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="mon-ds-tieu-de">Danh sách món</h2>
            <p className="mo-ta">
              {soDangBan} món đang bán / {ds.length} món
            </p>
          </div>
        </div>

        <div className="thuc-don__loc">
          <GlidePillTabs
            options={tuyChonLoc}
            value={boLoc}
            onChange={setBoLoc}
            ariaLabel="Lọc trạng thái món"
            idPrefix="loc-mon"
            panelId="mon-ds-tieu-de"
          />
          <label htmlFor="mon-tim" className="thuc-don__tim">
            <span className="an-doc">Tìm món</span>
            <span className="o-nhap__hop">
              <SearchOutlined
                aria-hidden="true"
                style={{ position: 'absolute', left: 12, color: 'var(--q-text-2)', pointerEvents: 'none' }}
              />
              <input
                id="mon-tim"
                style={{ paddingLeft: 36 }}
                placeholder="Tìm theo tên món…"
                value={timKiem}
                onChange={(e) => setTimKiem(e.target.value)}
              />
            </span>
          </label>
        </div>

        {hienThi.length === 0 ? (
          <div className="trang-rong">
            <ReadOutlined aria-hidden="true" />
            <strong>Không có món phù hợp</strong>
            <span>Thử đổi bộ lọc hoặc từ khóa tìm kiếm.</span>
          </div>
        ) : (
          <div className="bang-cuon">
            <table>
              <thead>
                <tr>
                  <th>Món</th>
                  <th className="so">Đơn giá</th>
                  <th>Trạng thái</th>
                  <th><span className="an-doc">Thao tác</span></th>
                </tr>
              </thead>
              <tbody>
                {hienThi.map((m) => (
                  <tr key={m.maMon}>
                    <td>{m.tenMon}</td>
                    <td className="so">{dinhDangTien(m.donGia)}</td>
                    <td>
                      <div className="o-trang-thai">
                        <SquishToggleSwitch
                          id={`mon-ban-${m.maMon}`}
                          checked={m.conBan}
                          onChange={() => doiTrangThai(m)}
                          ariaLabel={`${m.conBan ? 'Ngừng bán' : 'Bán lại'} ${m.tenMon}`}
                          disabled={dangTrangThai === m.maMon}
                        />
                        <span className={m.conBan ? 'nhan nhan-xanh' : 'nhan nhan-trung'}>
                          {m.conBan ? 'Đang bán' : 'Ngừng bán'}
                        </span>
                      </div>
                    </td>
                    <td className="so">
                      <span className="nhom-nut">
                        <button
                          type="button"
                          className="nut nut-phu nut-nho"
                          onClick={() => batDauSua(m)}
                          aria-label={`Sửa ${m.tenMon}`}
                        >
                          Sửa
                        </button>
                        <button
                          type="button"
                          className="nut nut-do nut-nho"
                          onClick={() => xoa(m)}
                          disabled={dangXoa === m.maMon}
                          aria-label={`Xóa ${m.tenMon}`}
                        >
                          {dangXoa === m.maMon ? 'Đang xóa...' : 'Xóa'}
                        </button>
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}
