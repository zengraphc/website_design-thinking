# TAPAK Cibaduyut

Situs katalog dan promosi untuk toko sepatu kulit di Cibaduyut, Bandung. Gaya editorial-minimalis, foto produk berupa ilustrasi SVG, dan seluruh transaksi diarahkan ke Shopee atau WhatsApp.

> **Penting:** ini bukan e-commerce. Tidak ada checkout, pembayaran, keranjang, atau penyimpanan data pembeli di situs ini.

---

## Menjalankan di komputer

Paling mudah di Windows: klik dua kali **`JALANKAN.bat`**. Server lokal menyala di `http://127.0.0.1:4174/` dan browser terbuka otomatis.

Manual dengan Python:

```powershell
cd "C:\Users\aliir\OneDrive\Dokumen\Default Project\TAPAK-Cibaduyut"
python -m http.server 4174 --bind 127.0.0.1
```

Atau dengan Node.js:

```powershell
npx serve -l 4174 .
```

Buka `http://127.0.0.1:4174/`. Situs juga bisa dibuka langsung dari `index.html`, tetapi server lokal lebih aman untuk pengujian font, tautan, dan perilaku browser.

---

## Yang perlu diganti sebelum publikasi

Semua data toko dan produk ada di **`js/data.js`**. Nilai berikut masih **placeholder** dan wajib diganti dengan data asli:

| Data | Field di `js/data.js` | Nilai sekarang |
| --- | --- | --- |
| Nomor WhatsApp | `STORE.whatsapp` | `6281234567890` |
| Nomor telepon tampil | `STORE.phoneDisplay` | `+62 812-3456-7890` |
| Alamat lengkap | `STORE.address` | `Jl. Cibaduyut Raya No. 124, ...` |
| Alamat singkat | `STORE.shortAddress` | `Jl. Cibaduyut Raya No. 124, Bandung` |
| Link Google Maps | `STORE.mapsUrl` | pencarian umum "Cibaduyut Raya Bandung" |
| Toko Shopee | `STORE.shopeeUrl` | pencarian "sepatu kulit cibaduyut" |
| Label Shopee | `STORE.shopeeLabel` | `shopee.co.id/tapak.cibaduyut` |
| Instagram | `STORE.instagramUrl`, `STORE.instagramLabel` | `instagram.com/` (root, bukan akun toko) |
| TikTok | `STORE.tiktokUrl` | `tiktok.com/` (root, bukan akun toko) |
| Email | `STORE.email` | `halo@tapakcibaduyut.id` |

Nomor WhatsApp harus memakai format internasional tanpa `+`, spasi, atau tanda hubung, misalnya `6281234567890`.

### Klaim yang harus diverifikasi

Beberapa angka di halaman adalah contoh untuk kebutuhan desain, bukan data yang diberikan pemilik toko:

- "Sejak 1998", "28 tahun", dan "3 generasi pengrajin".
- "4,9/5 dari 800+ ulasan pembeli".
- "100% kulit sapi full-grain".
- Harga, stok, ukuran, dan ketersediaan setiap produk.

Ganti atau hapus klaim tersebut bila tidak sesuai dengan toko sebenarnya. Data terstruktur Schema.org di `index.html` juga memuat alamat, telepon, jam buka, dan rentang harga — perbarui bila data berubah.

---

## Promo dan harga

### Early Bird 20%

- Aktif otomatis sampai **31 Desember 2026, 23.59 WIB**.
- Batas waktu diatur di `STORE.promoEndsAt` (`2026-12-31T16:59:59.000Z`).
- Produk yang ikut promo ditandai dengan `promo: { type: 'earlybird', percent: 20, label: 'Early Bird' }`.
- Harga coret, harga akhir, badge, jumlah produk promo, dan catatan "s/d ..." dihitung otomatis oleh `js/app.js`.
- Setelah waktu habis: harga kembali normal, jumlah filter promo diperbarui, label early bird di hero disembunyikan, dan panel promo menampilkan status "telah berakhir". Teks tanggal di panel juga dibuat dari `promoEndsAt`.

### Clearance

Contohnya Cibaduyut Workboot: `promo: { type: 'clearance', percent: 25, label: 'Sisa stok', sizes: [43, 44] }`. Promo ini tidak memakai tanggal dan tetap aktif selama produk masih ditampilkan.

### Promo lain

Bundling 15%, promo pelajar 10%, dan servis gratis 1 tahun adalah konten promosi statis di `index.html`, bukan diskon yang dihitung di katalog. Jika salah satunya dihapus, hapus juga kartunya di bagian `#promo`.

---

## Katalog produk

Setiap produk di `PRODUCTS` memakai field berikut:

```js
{
  id: 'priangan-low',            // unik, dipakai untuk modal
  code: 'TP-001',
  name: 'Priangan Low',
  type: 'Sneaker',
  categories: ['pria', 'wanita', 'santai'],
  price: 529000,                 // harga normal, Rupiah
  promo: null,                   // atau objek earlybird / clearance
  badge: 'Best seller',          // boleh kosong
  color: 'Ivory / Gum',
  colorHex: '#E9DFC9',
  sizes: [39, 40, 41, 42, 43, 44, 45],
  soldOutSizes: [],              // ukuran yang tampil nonaktif
  height: 'Low-top',
  material: 'Kulit sapi full-grain',
  lining: 'Kulit domba',
  sole: 'Karet gum vulkanis',
  care: '...',
  desc: '...',
  keywords: '...',               // untuk pencarian
  img: 'assets/products/priangan-low.svg',
  alt: '...'
}
```

Kategori tersedia di `CATEGORIES`: `pria`, `wanita`, `formal`, `santai`, `boots`, dan `promo`. Untuk menambah kategori, tambahkan objek di `CATEGORIES` dan masukkan id-nya ke `categories` produk terkait.

Untuk menghapus produk, hapus objeknya dari `PRODUCTS`. Tidak ada file lain yang perlu diubah. Untuk produk baru, salin satu objek, ganti `id`, `code`, dan isi lainnya, lalu tambahkan gambarnya.

---

## Mengganti ilustrasi dengan foto asli

Saat ini semua gambar produk adalah ilustrasi SVG bergaya studio:

```text
assets/products/
├─ priangan-low.svg
├─ lodaya-derby.svg
├─ cikapundung-loafer.svg
├─ tangkuban-boot.svg
├─ sariater-slipon.svg
├─ braga-oxford.svg
├─ dago-maryjane.svg
└─ cibaduyut-workboot.svg
```

Langkah mengganti dengan foto:

1. Siapkan foto dengan rasio **4:5** (disarankan 900 × 1100 px atau lebih besar), latar terang dan konsisten.
2. Simpan sebagai `.jpg`, `.webp`, atau `.png` di `assets/products/`.
3. Ubah `img` dan `alt` produk di `js/data.js`, misalnya `assets/products/priangan-low.jpg`.
4. Pastikan `width` dan `height` di `js/app.js` (template kartu) serta `index.html` (gambar hero dan modal) sesuai bila rasio foto berbeda.

Ilustrasi SVG dibuat dengan **`tools/make_art.py`**. Jalankan ulang bila ingin mengubah warna atau bentuk:

```powershell
python tools/make_art.py
```

---

## Tampilan dan tema

- Warna, font, jarak, dan komponen dasar: `css/base.css`.
- Kartu produk, filter, dan modal: `css/catalog.css`.
- Bagian label harga, promo, cara beli, toko, dan kontak: `css/sections.css`.
- Breakpoint dan menu mobile: `css/responsive.css`.

Token warna utama ada di bagian `:root` pada `css/base.css`:

```css
--paper: #f2ede1;
--ink: #18231c;
--accent: #b8472c;
--green: #1f3a2d;
```

Font Fraunces dan Manrope disimpan lokal di `assets/fonts/`, jadi situs tidak bergantung pada Google Fonts saat dibuka.

---

## Struktur proyek

```text
TAPAK-Cibaduyut/
├─ index.html              # struktur halaman, copy, SEO, modal
├─ JALANKAN.bat            # server lokal + buka browser
├─ README.md
├─ css/
│  ├─ base.css
│  ├─ catalog.css
│  ├─ sections.css
│  └─ responsive.css
├─ js/
│  ├─ data.js              # data toko, kategori, produk, promo
│  └─ app.js               # katalog, filter, modal, countdown, jam buka
├─ assets/
│  ├─ fonts/
│  ├─ products/
│  ├─ favicon.svg
│  └─ og-cover.png         # gambar pratinjau media sosial 1200 × 630
└─ tools/
   ├─ make_art.py          # generator ilustrasi produk
   ├─ make_og.py           # generator og-cover.png
   ├─ qa.py                # tangkapan layar + smoke test Playwright
   └─ qa_extra.py          # uji promo kedaluwarsa dan menu mobile
```

---

## Deploy

Situs ini statis, jadi bisa diunggah apa adanya ke Netlify, Vercel, Cloudflare Pages, GitHub Pages, atau hosting biasa.

- Upload seluruh isi folder `TAPAK-Cibaduyut/`, bukan folder induknya.
- Tidak ada build step atau environment variable.
- Setelah mendapat domain, ganti `og:image` dan `twitter:image` menjadi URL absolut (misalnya `https://domain.com/assets/og-cover.png`) agar pratinjau WhatsApp/Facebook tampil benar.
- Tambahkan `<link rel="canonical" href="https://domain.com/">` di `index.html`.
- Perbarui juga URL di data terstruktur Schema.org bila perlu.

---

## Pengujian

Dengan server lokal menyala dan Playwright terpasang:

```powershell
python tools/qa.py
python tools/qa_extra.py
```

`qa.py` mengambil tangkapan layar desktop/mobile, membuka modal, mencoba filter dan pencarian, serta memeriksa error JavaScript. `qa_extra.py` menguji promo yang sudah kedaluwarsa, kunci scroll menu mobile, dan harga katalog.

Catatan pengujian:

- Status buka/tutup memakai jam perangkat pengunjung dan zona waktu `Asia/Jakarta`.
- Hari libur nasional belum dihitung otomatis; jam libur hanya teks statis.
- Countdown bergantung pada jam perangkat. Jika jam pengguna salah, hitungan juga ikut salah.
- Uji di Chrome, Edge, Safari, dan Firefox versi terbaru sebelum rilis.

---

## Batasan yang disengaja

- Tanpa keranjang, checkout, pembayaran, dan database.
- Tanpa formulir kontak; semua komunikasi lewat WhatsApp atau Shopee.
- Tanpa analytics atau cookie pelacak.
- Stok tidak real-time; pembeli diarahkan untuk konfirmasi via chat.
- Ilustrasi produk adalah placeholder sampai foto asli tersedia.
