## 📸 Preview
![image alt](https://i.ibb.co.com/7BCFLJ9/Preview.jpg)
##
**Automated Discord Self-Bot Broadcast Engine** *Created by: **Arifin Code***

**GHOST PILOT DISCORD** adalah sistem otomatisasi pengiriman pesan (Self-Bot) berbasis Python yang dirancang untuk mengelola promosi atau *broadcast* ke banyak channel Discord sekaligus.

⚠️ **PERHATIAN PENTING:** Script ini **TIDAK BISA** dijalankan di Windows. Sistem ini dikembangkan dan dioptimalkan secara khusus untuk berjalan di lingkungan **Linux**, termasuk aplikasi terminal gratis seperti **UserLAnd (Ubuntu)** di Android.

## 🛠️ Fitur

* **Ghost Mode (Auto-Clear)**: Bot akan secara otomatis mencari dan menghapus pesan lamamu di channel target sebelum mengirim pesan iklan yang baru. Lapak jualan tetap bersih dan terhindar dari deteksi *spam*.

* **Premium Webhook Logger**: Laporan pengiriman langsung ke server Discord pribadimu menggunakan format **Embed** yang elegan. Status ditandai dengan warna (Hijau = Sukses, Merah = Gagal), lengkap dengan info nama channel dan server.

* **Multi-Token Management**: Mendukung input banyak *token* sekaligus. Jika satu akun limit, kamu bisa dengan mudah beralih ke akun lain.

* **Token Auditor**: Fitur bawaan untuk mengecek status nyawa token (ALIVE/DEAD) tanpa perlu menggunakan aplikasi pihak ketiga.

* **Webhook Tester**: Fitur uji coba (*test connection*) untuk memastikan pengaturan Webhook dan Token sudah terhubung dengan benar sebelum mengeksekusi *broadcast*.

* **Safe-Delay System**: Jeda waktu antar pesan dan antar putaran yang dapat diatur sesuka hati untuk meminimalisir risiko blokir dari Discord.

## 💻 Kebutuhan Sistem & Instalasi (Linux / UserLAnd Ubuntu)

Script ini sangat ringan dan bisa dijalankan menggunakan **UserLAnd (Ubuntu)** gratis dari PlayStore.

Buka terminal Ubuntu UserLAnd kamu, lalu jalankan perintah berikut secara berurutan:

**1. Update & Upgrade Sistem:**
```
sudo apt update && sudo apt upgrade -y 
```
**2. Install Git, Python 3 & PIP:**
```
sudo apt install git python3 python3-pip -y 
```
**3. Clone Repository Ini:**
```
git clone [https://github.com/Arifin3222/ghost-pilot-discord[.git](https://github.com/Arifin3222/ghost-pilot-discord.git)
cd ghost-pilot-discord
```
**4. Install Library Utama:**
```
sudo pip3 install discord.py-self colorama aiohttp --no-cache-dir
```
**5. Jalankan Ghost Pilot:**
```
python3 main.py
```

## 📝 Cara Penggunaan Singkat
* **Masuk ke Menu 1 untuk memasukkan Token akun Discord.**

* **Masuk ke Menu 2 untuk memasukkan ID Channel target.**

* **Masuk ke Menu 3 (Multimedia Puller) untuk menarik file gambar langsung dari galeri/memori HP.**

* **Masuk ke Menu 4 untuk mengatur isi pesan broadcast.**

* **Masuk ke Menu 5 untuk mengatur delay antar pesan dan repeat putaran.**

* **Masuk ke Menu 6 untuk mengaktifkan fitur tambahan seperti Webhook Embed, Ghost Mode, dan Test Webhook.**

* **Pilih Menu 7 (LAUNCH PILOT) untuk memulai eksekusi pengiriman pesan secara otomatis.**

* **Pilih Menu 8 (AUDIT) jika ingin mengecek status/nyawa token sebelum eksekusi.**

* **Pilih Menu 0 untuk keluar / ctrl + c .**

## 🌐Sosial Media 

* **Server Discord :** *[Join Now]( https://discord.gg/f3KsamKDpJ "Join sekarang")*

* **Youtube :** *[Subscribe Now]( https://www.youtube.com/@arifincode "Subscribe sekarang")*

* **Instragram :** *[Follow Me]( https://www.instagram.com/@arifincode01 "Follow sekarang")*

* **Tiktok :** *[Follow Me]( https://www.tiktok.com/@arifincode "Follow sekarang")*

## ⚠️ Disclaimer

**Penggunaan self-bot melanggar Terms of Service (ToS) Discord. Segala risiko pemblokiran akun, banned, atau konsekuensi lainnya ditanggung sepenuhnya oleh pengguna. Script ini dibuat murni untuk tujuan edukasi dan efisiensi testing oleh Arifin Code.**


