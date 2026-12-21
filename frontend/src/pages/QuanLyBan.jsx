import { useCallback, useEffect, useState } from 'react'
import { EnvironmentOutlined, ExclamationCircleFilled, ReloadOutlined, TableOutlined } from '@ant-design/icons'
import { goiApi } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import { useToast } from '../components/microkit/toastContext.js'

const BAN_TRONG = { tenBan: '', soGhe: 4, maKV: '' }

// KAN-13: Quan ly them/sua/xoa khu vuc va ban.
export default function QuanLyBan() {
  const toast = useToast()
  const [khuVuc, setKhuVuc] = useState([])
  const [ban, setBan] = useState([])
  const [tenKVMoi, setTenKVMoi] = useState('')
  const [form, setForm] = useState(BAN_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [loc, setLoc] = useState('')
  const [dangTai, setDangTai] = useState(true)
  const [loiTai, setLoiTai] = useState('')
  const [dangThemKV, setDangThemKV] = useState(false)
  const [dangLuuBan, setDangLuuBan] = useState(false)
  const [dangXoa, setDangXoa] = useState('')

  const taiLai = useCallback(async () => {
    const [kv, b] = await Promise.all([goiApi('/khu-vuc'), goiApi('/ban')])
    setKhuVuc(kv)
    setBan(b)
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
      await hanhDong()
      await taiLai()
      toast.thanhCong(thanhCong)
      return true
    } catch (e) {
      toast.baoLoi(e.message)
      return false
    }
  }

  async function themKhuVuc(e) {
    e.preventDefault()
    setDangThemKV(true)
    const ok = await chay(() => goiApi('/khu-vuc', { method: 'POST', body: { tenKV: tenKVMoi } }), 'Đã thêm khu vực')
    setDangThemKV(false)
    if (ok) setTenKVMoi('')
  }

  async function luuBan(e) {
    e.preventDefault()
    const body = { tenBan: form.tenBan, soGhe: Number(form.soGhe), maKV: form.maKV ? Number(form.maKV) : null }
    setDangLuuBan(true)
    const ok = dangSua
      ? await chay(() => goiApi(`/ban/${dangSua}`, { method: 'PUT', body }), 'Đã cập nhật bàn')
      : await chay(() => goiApi('/ban', { method: 'POST', body }), 'Đã thêm bàn')
    setDangLuuBan(false)
    if (ok) {
      setForm(BAN_TRONG)
      setDangSua(null)
    }
  }

  function batDauSua(b) {
    setDangSua(b.maBan)
    setForm({ tenBan: b.tenBan, soGhe: b.soGhe, maKV: String(b.maKV) })
  }

  async function xoaBan(b) {
    if (!window.confirm(`Xóa ${b.tenBan}?`)) return
    setDangXoa(`ban-${b.maBan}`)
    await chay(() => goiApi(`/ban/${b.maBan}`, { method: 'DELETE' }), `Đã xóa ${b.tenBan}`)
    setDangXoa('')
  }

  async function xoaKhuVuc(kv) {
    if (!window.confirm(`Xóa khu vực ${kv.tenKV}?`)) return
    setDangXoa(`kv-${kv.maKV}`)
    await chay(() => goiApi(`/khu-vuc/${kv.maKV}`, { method: 'DELETE' }), `Đã xóa khu vực ${kv.tenKV}`)
    setDangXoa('')
  }

  const banHienThi = loc ? ban.filter((b) => String(b.maKV) === loc) : ban

  if (dangTai) {
    return (
      <div className="luoi-2-cot" aria-hidden="true">
        {[0, 1].map((i) => (
          <div key={i} className="the sk-the">
            <SkeletonBlock width="45%" height={22} />
            <SkeletonBlock width="100%" height={40} />
            {[0, 1, 2, 3].map((j) => (
              <SkeletonBlock key={j} width="100%" height={38} />
            ))}
          </div>
        ))}
      </div>
    )
  }

  if (loiTai && khuVuc.length === 0 && ban.length === 0) {
    return (
      <div className="the the--dinh trang-thai-loi" role="alert">
        <ExclamationCircleFilled aria-hidden="true" style={{ fontSize: 28, color: 'var(--q-red)' }} />
        <h2>Không tải được khu vực và bàn</h2>
        <p className="thong-bao-loi">{loiTai}</p>
        <button type="button" className="nut nut-phu" onClick={thuLai}>
          <ReloadOutlined aria-hidden="true" /> Thử lại
        </button>
      </div>
    )
  }

  return (
    <div className="luoi-2-cot">
      <section className="the" aria-labelledby="kv-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="kv-tieu-de">Khu vực</h2>
            <p className="mo-ta">{khuVuc.length} khu vực</p>
          </div>
          <span className="chi-so__icon" aria-hidden="true"><EnvironmentOutlined /></span>
        </div>
        <form className="hang-cong-cu" onSubmit={themKhuVuc}>
          <label htmlFor="ten-kv-moi">
            Tên khu vực mới
            <input
              id="ten-kv-moi"
              placeholder="VD: Tầng 2"
              maxLength={100}
              value={tenKVMoi}
              onChange={(e) => setTenKVMoi(e.target.value)}
              required
            />
          </label>
          <CompleteButton type="submit" variant="chinh" loading={dangThemKV} loadingText="Đang thêm...">
            Thêm
          </CompleteButton>
        </form>
        {khuVuc.length === 0 ? (
          <div className="trang-rong trang-rong--nho">
            <EnvironmentOutlined aria-hidden="true" />
            <span>Chưa có khu vực nào.</span>
          </div>
        ) : (
          <div className="bang-cuon">
            <table>
              <thead>
                <tr>
                  <th>Khu vực</th>
                  <th className="so">Số bàn</th>
                  <th><span className="an-doc">Thao tác</span></th>
                </tr>
              </thead>
              <tbody>
                {khuVuc.map((kv) => (
                  <tr key={kv.maKV}>
                    <td>{kv.tenKV}</td>
                    <td className="so">{ban.filter((b) => b.maKV === kv.maKV).length}</td>
                    <td className="so">
                      <button
                        type="button"
                        className="nut nut-do nut-nho"
                        onClick={() => xoaKhuVuc(kv)}
                        disabled={dangXoa === `kv-${kv.maKV}`}
                        aria-label={`Xóa khu vực ${kv.tenKV}`}
                      >
                        {dangXoa === `kv-${kv.maKV}` ? 'Đang xóa...' : 'Xóa'}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="the" aria-labelledby="ban-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="ban-tieu-de">{dangSua ? 'Sửa bàn' : 'Thêm bàn'}</h2>
            <p className="mo-ta">{dangSua ? `Đang sửa bàn #${dangSua}` : 'Tạo bàn mới cho khu vực'}</p>
          </div>
          <span className="chi-so__icon" aria-hidden="true"><TableOutlined /></span>
        </div>

        <form className="hang-cong-cu" onSubmit={luuBan}>
          <label htmlFor="ban-ten">
            Tên bàn
            <input
              id="ban-ten"
              placeholder="VD: Bàn 13"
              maxLength={50}
              value={form.tenBan}
              onChange={(e) => setForm({ ...form, tenBan: e.target.value })}
              required
            />
          </label>
          <label htmlFor="ban-ghe" className="o-ngan">
            Số ghế
            <input
              id="ban-ghe"
              type="number"
              min="1"
              max="20"
              value={form.soGhe}
              onChange={(e) => setForm({ ...form, soGhe: e.target.value })}
              required
            />
          </label>
          <label htmlFor="ban-kv">
            Khu vực
            <select
              id="ban-kv"
              value={form.maKV}
              onChange={(e) => setForm({ ...form, maKV: e.target.value })}
              required
            >
              <option value="">-- Chọn --</option>
              {khuVuc.map((kv) => (
                <option key={kv.maKV} value={kv.maKV}>
                  {kv.tenKV}
                </option>
              ))}
            </select>
          </label>
          <CompleteButton
            type="submit"
            variant="chinh"
            loading={dangLuuBan}
            loadingText={dangSua ? 'Đang lưu...' : 'Đang thêm...'}
          >
            {dangSua ? 'Lưu' : 'Thêm bàn'}
          </CompleteButton>
          {dangSua && (
            <button
              type="button"
              className="nut nut-phu"
              onClick={() => {
                setDangSua(null)
                setForm(BAN_TRONG)
              }}
              disabled={dangLuuBan}
            >
              Hủy
            </button>
          )}
        </form>

        <div className="the-dau" style={{ marginTop: 24 }}>
          <h3>Danh sách bàn ({banHienThi.length})</h3>
          <div className="the-dau__phu">
            <label htmlFor="loc-kv" className="an-doc">Lọc theo khu vực</label>
            <select
              id="loc-kv"
              className="o-vua"
              value={loc}
              onChange={(e) => setLoc(e.target.value)}
              aria-label="Lọc theo khu vực"
            >
              <option value="">Tất cả khu vực</option>
              {khuVuc.map((kv) => (
                <option key={kv.maKV} value={kv.maKV}>
                  {kv.tenKV}
                </option>
              ))}
            </select>
          </div>
        </div>

        {banHienThi.length === 0 ? (
          <div className="trang-rong trang-rong--nho">
            <TableOutlined aria-hidden="true" />
            <span>{loc ? 'Không có bàn nào trong khu vực này.' : 'Chưa có bàn nào.'}</span>
          </div>
        ) : (
          <div className="bang-cuon">
            <table>
              <thead>
                <tr>
                  <th>Bàn</th>
                  <th>Khu vực</th>
                  <th className="so">Số ghế</th>
                  <th>Trạng thái</th>
                  <th><span className="an-doc">Thao tác</span></th>
                </tr>
              </thead>
              <tbody>
                {banHienThi.map((b) => (
                  <tr key={b.maBan}>
                    <td>{b.tenBan}</td>
                    <td>{b.tenKV}</td>
                    <td className="so">{b.soGhe}</td>
                    <td>
                      <span className={b.trangThai === 'TRONG' ? 'nhan nhan-xanh' : 'nhan nhan-cyan'}>
                        {b.trangThai === 'TRONG' ? 'Trống' : 'Có khách'}
                      </span>
                    </td>
                    <td className="so">
                      <span className="nhom-nut">
                        <button
                          type="button"
                          className="nut nut-phu nut-nho"
                          onClick={() => batDauSua(b)}
                          aria-label={`Sửa ${b.tenBan}`}
                        >
                          Sửa
                        </button>
                        <button
                          type="button"
                          className="nut nut-do nut-nho"
                          onClick={() => xoaBan(b)}
                          disabled={dangXoa === `ban-${b.maBan}`}
                          aria-label={`Xóa ${b.tenBan}`}
                        >
                          {dangXoa === `ban-${b.maBan}` ? 'Đang xóa...' : 'Xóa'}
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
