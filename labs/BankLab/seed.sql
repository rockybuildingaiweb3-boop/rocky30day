-- Synthetic exercise only. Run once in a new, empty learning database.
BEGIN;
CREATE TABLE lab_book (
  transfer_id VARCHAR(8) PRIMARY KEY,
  booked_day DATE NOT NULL,
  amount_cents BIGINT NOT NULL CHECK (amount_cents > 0),
  status VARCHAR(12) NOT NULL CHECK (status IN ('posted','rejected'))
);
CREATE TABLE lab_report (
  report_line INTEGER PRIMARY KEY,
  transfer_id VARCHAR(8) NOT NULL,
  amount_cents BIGINT NOT NULL CHECK (amount_cents > 0)
);
INSERT INTO lab_book VALUES
 ('T01','2026-01-01',2500,'posted'),
 ('T02','2026-01-01',1800,'posted'),
 ('T03','2026-01-02',4000,'posted'),
 ('T04','2026-01-02',3500,'posted'),
 ('T05','2026-01-02',999,'rejected'),
 ('T06','2026-01-03',1200,'posted');
INSERT INTO lab_report VALUES
 (1,'T01',2500),(2,'T02',1800),(3,'T02',1800),
 (4,'T03',3900),(5,'T06',1200),(6,'T07',500);
COMMIT;
