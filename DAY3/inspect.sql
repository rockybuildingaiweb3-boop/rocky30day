-- Read only. Run after importing labs/BankLab/seed.sql once in an empty practice database.
-- 1. How many rows, and how many different transfer IDs?
SELECT 'book' AS source_name, COUNT(*) AS row_count,
       COUNT(DISTINCT transfer_id) AS distinct_ids FROM lab_book
UNION ALL
SELECT 'report', COUNT(*), COUNT(DISTINCT transfer_id) FROM lab_report
ORDER BY source_name;

-- 2. Follow one transfer through both systems without joining them.
SELECT transfer_id, booked_day, amount_cents, status FROM lab_book
WHERE transfer_id = 'T02';
SELECT report_line, transfer_id, amount_cents FROM lab_report
WHERE transfer_id = 'T02' ORDER BY report_line;

-- 3. What evidence is available for T05? Replace BOTH literals with T03 and retry.
SELECT transfer_id, amount_cents, status FROM lab_book WHERE transfer_id = 'T05';
SELECT report_line, transfer_id, amount_cents FROM lab_report
WHERE transfer_id = 'T05' ORDER BY report_line;
