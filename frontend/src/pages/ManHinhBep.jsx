import { useCallback, useEffect, useState } from 'react'
import { goiApi } from '../api'

const PHUT_CANH_BAO = 15

// KAN-15: bep thay mon cho lam theo thu tu goi, bam Bat dau / Xong. Tu lam moi moi 5 giay.
export default function ManHinhBep() {
  const [mon, setMon] = useState([])
  const [loi, setLoi] = useState('')
  const [capNhatLuc, setCapNhatLuc] = useState(null)

  const tai = useCallback(
    () =>
      goiApi('/bep/mon-cho')
        .then((ds) => {
          setMon(ds)
          setCapNhatLuc(new Date())
          setLoi('')
        })
        .catch((e) => setLoi(e.message)),
    []
  )

  useEffect(() => {
    tai()
    const t = setInterval(tai, 5000)
    return () => clearInterval(t)
  }, [tai])

  async function chuyen(m, trangThai) {
    try {
      await goiApi(`/bep/mon/${m.id}/trang-thai`, { method: 'PUT', body: { trangThai } })
      await tai()
    } catch (e) {
      setLoi(e.message)
    }
  }

  const cho = mon.filter((m) => m.trangThaiBep === 'CHO_LAM')
  const dangLam = mon.filter((m) => m.trangThaiBep === 'DANG_LAM')

  function TheMon({ m }) {
    return (
      <div className={`the-mon ${m.phutCho >= PHUT_CANH_BAO ? 'tre' : ''}`}>
        <div className="the-mon-dau">
          <strong>
            {m.soLuong} × {m.tenMon}
          </strong>
          <span className="nhan nhan-vang">{m.tenBan}</span>
        </div>
        {m.ghiChu && <div className="ghi-chu">⚠ {m.ghiChu}</div>}
        <div className="the-mon-cuoi">
          <span className="mo-ta">
            Gọi lúc {new Date(m.thoiGianGoi).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })} · chờ{' '}
            {m.phutCho} phút
          </span>
          {m.trangThaiBep === 'CHO_LAM' ? (
            <button className="nut nut-chinh nut-nho" onClick={() => chuyen(m, 'DANG_LAM')}>
              Bắt đầu làm
            </button>
          ) : (
            <button className="nut nut-xanh nut-nho" onClick={() => chuyen(m, 'DA_XONG')}>
              Xong
            </button>
          )}
        </div>
      </div>
    )
  }

  return (
    <div>
      <div className="hang-cong-cu" style={{ justifyContent: 'space-between' }}>
        <h2 style={{ margin: 0 }}>Màn hình bếp</h2>
        <span className="mo-ta">
          {capNhatLuc && `Cập nhật ${capNhatLuc.toLocaleTimeString('vi-VN')} · tự làm mới mỗi 5 giây`}
        </span>
      </div>
      {loi && <p className="thong-bao-loi">{loi}</p>}
      <div className="luoi-bep">
        <section className="the">
          <h3>Chờ làm ({cho.length})</h3>
          {cho.map((m) => (
            <TheMon key={m.id} m={m} />
          ))}
          {cho.length === 0 && <p className="mo-ta">Không có món chờ.</p>}
        </section>
        <section className="the">
          <h3>Đang làm ({dangLam.length})</h3>
          {dangLam.map((m) => (
            <TheMon key={m.id} m={m} />
          ))}
          {dangLam.length === 0 && <p className="mo-ta">Chưa có món đang làm.</p>}
        </section>
      </div>
    </div>
  )
}
