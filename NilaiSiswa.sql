-- Hapus database jika sudah ada
DROP DATABASE IF EXISTS NilaiSiswa;

-- Buat database baru
CREATE DATABASE NilaiSiswa;

-- Gunakan database ini
USE NilaiSiswa;

-- Buat tabel NilaiSiswa
CREATE TABLE NilaiSiswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(50) NOT NULL,
    nilai INT NOT NULL CHECK (nilai BETWEEN 0 AND 100),
    CONSTRAINT chk_nama CHECK (nama REGEXP '^[A-Za-z ]+$')
);

-- Isi data awal
INSERT INTO NilaiSiswa (nama, nilai) VALUES
('Wanwan', 85),
('Lesley', 40),
('Natalia', 78),
('Miya', 92),
('Alice', 88),
('Tigreal', 65),
('Balmond', 60),
('Saber', 100),
('Alucard', 82),
('Akai', 70),
('Franco', 90),
('Bane', 50),
('Bruno', 60),
('Clint', 86),
('Zilong', 98);

-- Cek data
SELECT * FROM NilaiSiswa;
