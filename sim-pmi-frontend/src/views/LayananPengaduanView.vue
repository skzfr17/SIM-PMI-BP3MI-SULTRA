<script setup>

</script>


<template>
  <div class="halaman-pengaduan">
    <!-- HEADER HALAMAN -->
    <section class="pengaduan-header">
      <div class="container">
        <p class="header-label">LAYANAN PENGADUAN</p>
        <h1>Pengaduan Pekerja Migran Indonesia</h1>
        <p>
          Halaman ini menyediakan informasi mengenai layanan pengaduan
bagi masyarakat terkait permasalahan Pekerja Migran Indonesia
di wilayah Sulawesi Tenggara
        </p>
      </div>
    </section>

    <!-- KONTEN FORMULIR -->

<!-- KONTEN INFORMASI LAYANAN -->
<section class="pengaduan-content">
  <div class="container">
    <div class="pengaduan-card">
      <div class="info-pengaduan-icon">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          width="42"
          height="42"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="1.7"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8A8.5 8.5 0 0 1 8.7 3.9a8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8z" />
        </svg>
      </div>

      <div class="info-pengaduan-content">
        <h2>Layanan Pengaduan PMI</h2>
        <p>
          BP3MI Sulawesi Tenggara menyediakan layanan pengaduan
          bagi masyarakat yang ingin menyampaikan permasalahan
          terkait Pekerja Migran Indonesia (PMI).
        </p>
        <p>
          Pengaduan dapat berkaitan dengan proses penempatan,
          permasalahan selama bekerja di luar negeri, perlindungan,
          maupun pemulangan Pekerja Migran Indonesia.
        </p>

        <div class="info-pengaduan-note">
          Informasi mengenai akses layanan pengaduan resmi
          akan ditambahkan pada halaman ini.
        </div>
      </div>
    </div>
  </div>
</section>

  </div>
</template>

<style scoped>
.halaman-pengaduan {
  background: #f8f7f3;
  min-height: 100vh;
}

.pengaduan-header {
  background: #17365d;
  padding: 65px 20px;
  color: #fff;
}

.container {
  width: 100%;
  max-width: 1100px;
  margin: 0 auto;
}

.header-label {
  color: #d6b878;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 12px;
}

.pengaduan-header h1 {
  font-size: 32px;
  margin: 0 0 14px;
  font-weight: 700;
}

.pengaduan-header p:last-child {
  max-width: 650px;
  color: #e2e8f0;
  font-size: 15px;
  line-height: 1.7;
  margin: 0;
}

.pengaduan-content {
  padding: 45px 20px 70px;
}

.pengaduan-card {
  background: #fff;
  padding: 35px;
  border-radius: 12px;
  border: 1px solid #eeeae1;
  box-shadow: 0 5px 25px rgba(23, 54, 93, 0.06);
}

.form-heading {
  padding-bottom: 22px;
  border-bottom: 1px solid #e8edf2;
  margin-bottom: 25px;
}

.form-heading h2 {
  color: #17365d;
  font-size: 21px;
  margin: 0 0 8px;
}

.form-heading p {
  color: #718096;
  font-size: 13px;
  line-height: 1.6;
  margin: 0;
}

@media (max-width: 600px) {
  .pengaduan-header {
    padding: 45px 20px;
  }

  .pengaduan-header h1 {
    font-size: 25px;
  }

  .pengaduan-card {
    padding: 22px 18px;
  }
}


/* FORM SECTION */
.form-section {
  padding: 25px 0;
  border-bottom: 1px solid #e8edf2;
}

.section-heading {
  display: flex;
  align-items: flex-start;
  gap: 13px;
  margin-bottom: 24px;
}

.section-heading > span {
  background: #f3eee3;
  color: #8b7653;
  padding: 7px 10px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 700;
}

.section-heading h3 {
  color: #17365d;
  font-size: 16px;
  margin: 0 0 5px;
}

.section-heading p {
  color: #718096;
  font-size: 12px;
  margin: 0;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  color: #344054;
  font-size: 13px;
  font-weight: 600;
}

.form-group label span {
  color: #c0392b;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  box-sizing: border-box;
  padding: 11px 12px;
  border: 1px solid #dce2e9;
  border-radius: 7px;
  font-size: 13px;
  font-family: inherit;
  color: #263445;
  outline: none;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #17365d;
  box-shadow: 0 0 0 3px rgba(23, 54, 93, 0.08);
}

.form-group textarea {
  resize: vertical;
}

.form-full {
  grid-column: 1 / -1;
}

@media (max-width: 600px) {
  .form-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .form-full {
    grid-column: 1;
  }
}

/* TOMBOL FORMULIR */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  padding-top: 25px;
}

.btn-reset,
.btn-kirim {
  padding: 11px 20px;
  border-radius: 7px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s ease;
}

.btn-reset {
  background: #fff;
  color: #526174;
  border: 1px solid #dce2e9;
}

.btn-reset:hover {
  background: #f3f4f6;
}

.btn-kirim {
  background: #17365d;
  color: #fff;
  border: 1px solid #17365d;
}

.btn-kirim:hover {
  background: #244b78;
}

@media (max-width: 600px) {
  .form-actions {
    flex-direction: column-reverse;
  }

  .btn-reset,
  .btn-kirim {
    width: 100%;
  }
}

.pesan-sukses,
.pesan-error {
  padding: 13px 16px;
  margin-bottom: 20px;
  border-radius: 7px;
  font-size: 13px;
  line-height: 1.6;
}

.pesan-sukses {
  color: #17633a;
  background: #eaf6ee;
  border: 1px solid #c8e8d1;
}

.pesan-error {
  color: #a12b2b;
  background: #fdf0f0;
  border: 1px solid #f2cccc;
}


/* INFORMASI LAYANAN PENGADUAN */
.pengaduan-card {
  display: flex;
  align-items: flex-start;
  gap: 24px;
  padding: 35px;
}

.info-pengaduan-icon {
  flex-shrink: 0;
  width: 76px;
  height: 76px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  background: #f3eee3;
  color: #17365d;
}

.info-pengaduan-content {
  flex: 1;
}

.info-pengaduan-content h2 {
  color: #17365d;
  font-size: 22px;
  margin: 0 0 15px;
}

.info-pengaduan-content p {
  color: #596779;
  font-size: 14px;
  line-height: 1.8;
  margin: 0 0 12px;
}

.info-pengaduan-note {
  margin-top: 22px;
  padding: 15px 18px;
  background: #f8f7f3;
  border-left: 4px solid #d6a638;
  border-radius: 5px;
  color: #6b5a37;
  font-size: 13px;
  line-height: 1.7;
}

@media (max-width: 600px) {
  .pengaduan-card {
    flex-direction: column;
    padding: 24px 20px;
    gap: 18px;
  }

  .info-pengaduan-icon {
    width: 62px;
    height: 62px;
  }

  .info-pengaduan-content h2 {
    font-size: 19px;
  }
}


</style>