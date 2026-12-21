import { useCallback, useEffect, useState } from 'react'
import {
  CheckSquareOutlined, ClockCircleOutlined, ExclamationCircleFilled, FireOutlined, ReloadOutlined, WarningOutlined,
} from '@ant-design/icons'
import { goiApi } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import { useToast } from '../components/microkit/toastContext.js'

const PHUT_CANH_BAO = 15

function TheMon({ m, dangXuLy, onChuyen }) {
  const tre = m.phutCho >= PHUT_CANH_BAO
  const laCho = m.trangThaiBep === 'CHO_LAM'
  return (
    <article className={`the-mon${tre ? ' tre' : ''}`}>
      <div className="the-mon-dau">
        <strong>
          {m.soLuong} × {m.tenMon}
        </strong>
        <span className="nhan nhan-trung">{m.tenBan}</span>
      </div>
      {m.ghiChu && (
        <div className="ghi-chu">
          <WarningOutlined aria-hidden="true" /> {m.ghiChu}
        </div>
      )}
      <div className="the-mon-cuoi">
        <span className="mo-ta the-mon__gio">
          <ClockCircleOutlined aria-hidden="true" />
          Gọi lúc {new Date(m.thoiGianGoi).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })} · chờ{' '}
          {m.phutCho} phút
        </span>
        <span className="nhom-nut">
          {tre && <span className="nhan nhan-do">Trễ</span>}
          {laCho ? (
            <CompleteButton
              variant="chinh"
              className="nut-nho"
              loading={dangXuLy === m.id}
              loadingText="Đang nhận..."
              disabled={Boolean(dangXuLy) && dangXuLy !== m.id}
              onClick={() => onChuyen(m, 'DANG_LAM')}
              aria-label={`Bắt đầu làm ${m.soLuong} × ${m.tenMon} cho ${m.tenBan}`}
            >
              Bắt đầu làm
            </CompleteButton>
          ) : (
            <CompleteButton
              variant="xanh"
              className="nut-nho"
              loading={dangXuLy === m.id}
              loadingText="Đang lưu..."
              disabled={Boolean(dangXuLy) && dangXuLy !== m.id}
              onClick={() => onChuyen(m, 'DA_XONG')}
              aria-label={`Hoàn tất ${m.soLuong} × ${m.tenMon} cho ${m.tenBan}`}
            >
              Xong
            </CompleteButton>
          )}
        </span>
      </div>
    </article>
  )
}

// KAN-15: bep thay mon cho lam theo thu tu goi, bam Bat dau / Xong. Tu lam moi moi 5 giay.
export default function ManHinhBep() {
  const toast = useToast()
  const [mon, setMon] = useState([])
  const [loi, setLoi] = useState('')
  const [capNhatLuc, setCapNhatLuc] = useState(null)
  const [dangTai, setDangTai] = useState(true)
  const [dangXuLy, setDangXuLy] = useState(null)

  const tai = useCallback(
    () =>
      goiApi('/bep/mon-cho')
        .then((ds) => {
          setMon(ds)
          setCapNhatLuc(new Date())
          setLoi('')
        })
        .catch((e) => setLoi(e.message)),
    [],
  )

  useEffect(() => {
    let huy = false
    tai().finally(() => {
      if (!huy) setDangTai(false)
    })
    const t = setInterval(() => {
      if (!document.hidden) tai()
    }, 5000)
    return () => {
      huy = true
      clearInterval(t)
    }
  }, [tai])

  async function chuyen(m, trangThai) {
    setDangXuLy(m.id)
    try {
      await goiApi(`/bep/mon/${m.id}/trang-thai`, { method: 'PUT', body: { trangThai } })
      await tai()
      toast.thanhCong(
        trangThai === 'DANG_LAM'
          ? `${m.soLuong} × ${m.tenMon}: bắt đầu làm`
          : `${m.soLuong} × ${m.tenMon}: đã xong`,
      )
    } catch (e) {
      toast.baoLoi(e.message)
    } finally {
      setDangXuLy(null)
    }
  }

  const cho = mon.filter((m) => m.trangThaiBep === 'CHO_LAM')
  const dangLam = mon.filter((m) => m.trangThaiBep === 'DANG_LAM')
  const soTre = mon.filter((m) => m.phutCho >= PHUT_CANH_BAO).length

  return (
    <div className="man-hinh-bep">
      <div className="bep-tong-quan">
        <div className="bep-tong-quan__tin">
          <span className="nhan nhan-cyan">{cho.length} chờ làm</span>
          <span className="nhan nhan-trung">{dangLam.length} đang làm</span>
          {soTre > 0 && <span className="nhan nhan-do">{soTre} món trễ</span>}
          <span className="mo-ta">
            {capNhatLuc
              ? `Cập nhật ${capNhatLuc.toLocaleTimeString('vi-VN')} · tự làm mới mỗi 5 giây`
              : 'Đang tải danh sách món...'}
          </span>
        </div>
        <button type="button" className="nut nut-phu nut-nho" onClick={() => tai()}>
          <ReloadOutlined aria-hidden="true" /> Làm mới
        </button>
      </div>

      {loi && (
        <div className="thong-bao-loi" role="alert" style={{ alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap' }}>
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8 }}>
            <ExclamationCircleFilled aria-hidden="true" /> {loi}
          </span>
          <button type="button" className="nut nut-phu nut-nho" onClick={() => tai()}>
            <ReloadOutlined aria-hidden="true" /> Thử lại
          </button>
        </div>
      )}

      {dangTai && mon.length === 0 ? (
        <div className="luoi-bep" aria-hidden="true">
          {[0, 1].map((i) => (
            <div key={i} className="the sk-the">
              <SkeletonBlock width="45%" height={22} />
              <SkeletonBlock width="100%" height={92} />
              <SkeletonBlock width="100%" height={92} />
            </div>
          ))}
        </div>
      ) : (
        <div className="luoi-bep">
          <section className="the" aria-labelledby="bep-cho-tieu-de">
            <div className="the-dau">
              <h2 id="bep-cho-tieu-de">
                Chờ làm <span className="chi-so__tong">({cho.length})</span>
              </h2>
              <span className="nhan nhan-cyan">{cho.length} món</span>
            </div>
            {cho.length === 0 ? (
              <div className="trang-rong trang-rong--nho">
                <CheckSquareOutlined aria-hidden="true" />
                <span>Không có món chờ.</span>
              </div>
            ) : (
              <div className="ds-mon-bep">
                {cho.map((m) => (
                  <TheMon key={m.id} m={m} dangXuLy={dangXuLy} onChuyen={chuyen} />
                ))}
              </div>
            )}
          </section>

          <section className="the" aria-labelledby="bep-lam-tieu-de">
            <div className="the-dau">
              <h2 id="bep-lam-tieu-de">
                Đang làm <span className="chi-so__tong">({dangLam.length})</span>
              </h2>
              <span className="nhan nhan-trung">{dangLam.length} món</span>
            </div>
            {dangLam.length === 0 ? (
              <div className="trang-rong trang-rong--nho">
                <FireOutlined aria-hidden="true" />
                <span>Chưa có món đang làm.</span>
              </div>
            ) : (
              <div className="ds-mon-bep">
                {dangLam.map((m) => (
                  <TheMon key={m.id} m={m} dangXuLy={dangXuLy} onChuyen={chuyen} />
                ))}
              </div>
            )}
          </section>
        </div>
      )}
    </div>
  )
}
