-- KAN-25: tao CSDL va user rieng cho phan mem Quan ly nha hang (Nhom 10).
-- Chay bang tai khoan root MySQL:
--   & "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source docs/database/tao_csdl_mysql.sql"
-- Bang du lieu do Hibernate tu tao khi backend chay lan dau (ddl-auto=update),
-- du lieu mau (nhan vien, mon an, ban) do DuLieuMau nap khi bang con trong.
-- Mat khau duoi day chi dung cho may dev; may khac co the doi roi dat bien moi truong DB_PASS.

CREATE DATABASE IF NOT EXISTS quanlynhahang
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'nhahang'@'localhost' IDENTIFIED BY 'Nhahang@2026';
GRANT ALL PRIVILEGES ON quanlynhahang.* TO 'nhahang'@'localhost';
FLUSH PRIVILEGES;
